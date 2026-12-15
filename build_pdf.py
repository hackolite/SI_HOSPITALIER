#!/usr/bin/env python3
"""Compose the SIH book and resolve its printed contents in two passes."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import tempfile
from dataclasses import dataclass
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
TITLE = "Concevoir, piloter et sécuriser le système d’information hospitalier"
REFERENCE = re.compile(r"\{\{ch:([^}]+)\}\}")


def typography(text: str) -> str:
    """Keep French punctuation and units attached without changing code."""
    chunks = re.split(r"(```.*?```|`[^`\n]*`)", text, flags=re.DOTALL)
    for i in range(0, len(chunks), 2):
        prose = chunks[i].replace("« ", "«\u00a0")
        prose = re.sub(r" (?=[:?!;%»])", "\u00a0", prose)
        chunks[i] = re.sub(r"(?<=\d) (?=\d{3}\b|[kM]?€)", "\u00a0", prose)
    return "".join(chunks)


@dataclass(frozen=True)
class Section:
    slug: str
    kind: str
    label: str
    title: str
    body: str
    contents_page: int

    @property
    def anchor(self) -> str:
        return f"ref-{self.slug}"


def read_book() -> list[Section]:
    sections = []
    chapters = []
    contents_page = 1
    for path in sorted((ROOT / "livre").glob("*.md")):
        heading, body = path.read_text(encoding="utf-8").split("\n", 1)
        title = typography(heading.lstrip("# ").replace("'", "’"))
        if part := re.fullmatch(r"p(\d+)-00-partie", path.stem):
            number = int(part[1])
            contents_page = (number - 1) // 3 + 1
            kind, slug = "part", f"partie-{number}"
            label, title = title.split(" — ", 1)
        elif chapter := re.fullmatch(r"p\d+-(\d+)-([\w-]+)", path.stem):
            number = int(chapter[1])
            chapters.append(number)
            kind, slug, label = "chapter", chapter[2], f"Chapitre {number:02d}"
        elif appendix := re.fullmatch(r"x([1-8])-([\w-]+)", path.stem):
            letter = "ABCDEFGH"[int(appendix[1]) - 1]
            kind, slug, label = "appendix", appendix[2], f"Annexe {letter}"
        else:
            kind, slug = "special", path.stem.split("-", 1)[1]
            label = "Ouverture" if path.stem.startswith("f") else "Repères"
        sections.append(Section(slug, kind, label, title, body, contents_page))

    if chapters != list(range(1, 52)):
        raise SystemExit("Numérotation des chapitres incorrecte : " + str(chapters))
    if len({s.slug for s in sections}) != len(sections):
        raise SystemExit("Identifiant de section en double.")
    return sections


def manuscript(sections: list[Section]) -> str:
    targets = {s.slug: s for s in sections}
    parts = [s for s in sections if s.kind == "part"]

    def link(match: re.Match[str]) -> str:
        target = targets.get(match[1])
        if target is None:
            raise SystemExit(f"Renvoi inconnu : {match[0]}")
        label = target.label if target.kind != "special" else target.title
        return f"[{label[:1].lower() + label[1:]}](#{target.anchor})"

    documents = []
    for section in sections:
        level = "#" if section.kind == "part" else "##"
        back = f"[{section.label}](#sommaire-{section.contents_page}){{.label}}"
        body = REFERENCE.sub(link, typography(section.body))
        body = re.sub(
            r"^> \*\*(NOTE|ATTENTION|ASTUCE)\*\* — ",
            lambda m: f"> [{m[1]}]{{.{m[1].lower()}}} ",
            body,
            flags=re.MULTILINE,
        )
        if section.kind == "part":
            steps = " ".join(
                f"[{p.label.split()[-1]}](#{p.anchor})"
                + ("{.current}" if p == section else "")
                for p in parts
            )
            body += f"\n\n::: progress\n\n{steps}\n\n:::\n"
        documents.append(
            f"::: {{#{section.anchor} .unit .{section.kind}}}\n\n"
            f"{level} {back} {section.title}\n\n{body}\n\n:::"
        )

    result = subprocess.run(
        [
            "pandoc",
            "--from=markdown+autolink_bare_uris",
            "--to=html5",
            "--wrap=none",
            "--fail-if-warnings",
        ],
        input="\n\n".join(documents),
        text=True,
        capture_output=True,
    )
    if result.returncode:
        raise SystemExit(result.stderr)
    return result.stdout


def contents(sections: list[Section], pages: dict[str, int]) -> str:
    rows = []
    for sheet in (1, 2, 3):
        rows.append(
            f'<nav id="sommaire-{sheet}"><h1>Sommaire'
            f"<small>0{sheet} / 03</small></h1>"
        )
        for section in sections:
            if section.contents_page != sheet:
                continue
            number = section.label.split()[-1] if section.kind != "special" else ""
            if section.label == "Annexe A":
                rows.append('<div class="group">Annexes</div>')
            rows.append(
                f'<a class="{section.kind}" href="#{section.anchor}">'
                f"<b>{number}</b><span>{escape(section.title)}</span>"
                f"<strong>{pages.get(section.anchor, '')}</strong></a>"
            )
        rows.append("</nav>")
    return "".join(rows)


def running_heads(sections: list[Section]) -> str:
    rules = []
    part = ""
    for section in sections:
        if section.kind == "part":
            part = section.label
            continue
        label = section.label
        if section.kind == "chapter":
            label = f"{part}   /   {label}"
        title = json.dumps(section.title, ensure_ascii=False)
        rules.append(
            f"#{section.anchor} {{ page: {section.anchor}; }}"
            f"@page {section.anchor} {{"
            f' @top-left {{ content: "{label}"; }}'
            f" @top-right {{ content: {title}; }} }}"
        )
    return "\n".join(rules)


def destinations(pdf: Path, sections: list[Section]) -> dict[str, int]:
    result = subprocess.check_output(["pdfinfo", "-dests", pdf], text=True)
    pages = {
        name: int(page)
        for page, name in re.findall(r'^\s*(\d+) .*?"(ref-[^"]+)"', result, re.M)
    }
    missing = {s.anchor for s in sections} - pages.keys()
    if missing:
        raise SystemExit(f"Destinations absentes du PDF : {sorted(missing)}")
    return pages


def build_pdf(output: Path) -> None:
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    if not chrome or not shutil.which("pandoc") or not shutil.which("pdfinfo"):
        raise SystemExit("Installer Pandoc, Chrome ou Chromium et pdfinfo (Poppler).")

    sections = read_book()
    book = manuscript(sections)
    css = (ASSETS / "book.css").read_text(encoding="utf-8")
    cover = (ASSETS / "cover.html").read_text(encoding="utf-8")
    header = (
        '<!doctype html><html lang="fr"><meta charset="utf-8">'
        f"<title>{TITLE}</title><style>{css}\n{running_heads(sections)}</style>"
        f"<body>{cover}"
    )

    output = output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as directory:
        temp = Path(directory)
        html = temp / "livre.html"
        pdf = temp / "livre.pdf"
        command = [
            chrome,
            "--headless",
            "--disable-dev-shm-usage",
            "--no-pdf-header-footer",
            "--generate-pdf-document-outline",
            f"--user-data-dir={temp / 'profile'}",
            f"--print-to-pdf={pdf}",
            html.as_uri(),
        ]
        if hasattr(os, "geteuid") and os.geteuid() == 0:
            command.insert(1, "--no-sandbox")

        pages: dict[str, int] = {}
        for _ in range(2):
            html.write_text(
                header + contents(sections, pages) + book + "</body></html>",
                encoding="utf-8",
            )
            pdf.unlink(missing_ok=True)
            subprocess.run(command, check=True)
            actual = destinations(pdf, sections)
            if pages and actual != pages:
                raise SystemExit("Pagination instable : vérifier le sommaire.")
            pages = actual
        pdf.replace(output)
    print(f"PDF : {output} ({output.stat().st_size:,} octets)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "-o", "--output", type=Path, default=ROOT / "SIH_manuscrit_travail.pdf"
    )
    build_pdf(parser.parse_args().output)
