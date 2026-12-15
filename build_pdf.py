#!/usr/bin/env python3
"""Assemble the extended SIH manuscript and render a print-ready PDF."""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent
BOOK_DIR = ROOT / "livre"
ASSETS_DIR = ROOT / "assets"
TITLE = "Concevoir, piloter et sécuriser le système d'information hospitalier"
CHAPTER_FILE = re.compile(r"p\d+-(\d+)-([a-z0-9-]+)\.md$")
SECTION_FILE = re.compile(r"x\d+-([a-z0-9-]+)\.md$")
PART_FILE = re.compile(r"p(\d+)-00-partie\.md$")
CHAPTER_REF = re.compile(r"\{\{ch:([^}]+)\}\}")
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)


def source_files() -> list[Path]:
    files = sorted(BOOK_DIR.glob("*.md"))
    if not files:
        raise SystemExit(f"No Markdown files found in {BOOK_DIR}")

    chapters = {
        int(match.group(1))
        for path in files
        if (match := CHAPTER_FILE.fullmatch(path.name))
        and int(match.group(1)) > 0
    }
    expected = set(range(1, 52))
    if chapters != expected:
        missing = sorted(expected - chapters)
        extra = sorted(chapters - expected)
        raise SystemExit(f"Chapter coverage mismatch; missing={missing}, extra={extra}")
    return files


def prepare_documents(files: list[Path], temp_dir: Path) -> list[Path]:
    targets: dict[str, tuple[str, str]] = {}
    headings: dict[Path, tuple[str, bool, str]] = {}

    for path in files:
        content = path.read_text(encoding="utf-8")
        match = HEADING.search(content)
        if not match:
            raise SystemExit(f"No Markdown heading found in {path.name}")

        chapter = CHAPTER_FILE.fullmatch(path.name)
        section = SECTION_FILE.fullmatch(path.name)
        part = PART_FILE.fullmatch(path.name)
        lexicon = path.name == "y0-lexique.md"
        if chapter and int(chapter.group(1)) > 0:
            number = int(chapter.group(1))
            slug = chapter.group(2)
            title = f"Chapitre {number:02d} — {match.group(2)}"
            anchor = f"ref-{slug}"
            headings[path] = (slug, True, anchor)
            targets[slug] = (title, anchor)
        elif section:
            slug = section.group(1)
            title = match.group(2)
            anchor = f"ref-{slug}"
            headings[path] = (slug, False, anchor)
            targets[slug] = (title, anchor)
        elif lexicon:
            slug = "lexique"
            title = match.group(2)
            anchor = f"ref-{slug}"
            headings[path] = (slug, False, anchor)
            targets[slug] = (title, anchor)
        elif part:
            slug = f"partie-{part.group(1)}"
            headings[path] = (slug, False, slug)

    prepared: list[Path] = []
    for path in files:
        content = path.read_text(encoding="utf-8")

        def link_reference(match: re.Match[str]) -> str:
            slug = match.group(1)
            if slug not in targets:
                raise ValueError(f"{path.name}: unresolved chapter reference {slug!r}")
            title, anchor = targets[slug]
            return f"[{title}](#{anchor})"

        try:
            content = CHAPTER_REF.sub(link_reference, content)
        except ValueError as error:
            raise SystemExit(str(error)) from error

        if path in headings:
            slug, is_chapter, anchor = headings[path]
            match = HEADING.search(content)
            assert match is not None
            if is_chapter:
                chapter_match = CHAPTER_FILE.fullmatch(path.name)
                assert chapter_match is not None
                heading_title = (
                    f"Chapitre {int(chapter_match.group(1)):02d} — {match.group(2)}"
                )
            else:
                heading_title = match.group(2)
            replacement = f"{match.group(1)} {heading_title} {{#{anchor}}}"
            content = content[: match.start()] + replacement + content[match.end() :]

        output = temp_dir / path.name
        output.write_text(content, encoding="utf-8")
        prepared.append(output)

    return prepared


def build_pdf(output: Path) -> None:
    pandoc = shutil.which("pandoc")
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    if not pandoc:
        raise SystemExit(
            "Pandoc is required. Install it with your system package manager."
        )
    if not chrome:
        raise SystemExit("Google Chrome or Chromium is required to render the PDF.")

    files = source_files()
    output = output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="sih-pdf-") as temp_name:
        temp_dir = Path(temp_name)
        documents = prepare_documents(files, temp_dir)
        html_path = temp_dir / "manuscript.html"

        command = [
            pandoc,
            "--from=markdown+header_attributes",
            "--to=html5",
            "--standalone",
            "--toc",
            "--toc-depth=2",
            f"--metadata=title={TITLE}",
            "--metadata=toc-title=Sommaire",
            "--metadata=lang=fr-FR",
            f"--css={ASSETS_DIR / 'book.css'}",
            f"--include-before-body={ASSETS_DIR / 'cover.html'}",
            "--output",
            str(html_path),
            *map(str, documents),
        ]
        subprocess.run(command, check=True)

        profile = temp_dir / "chrome-profile"
        chrome_command = [
            chrome,
            "--headless",
            "--disable-gpu",
            "--disable-dev-shm-usage",
            "--no-sandbox",
            "--allow-file-access-from-files",
            "--no-pdf-header-footer",
            f"--user-data-dir={profile}",
            f"--print-to-pdf={output}",
            html_path.as_uri(),
        ]
        subprocess.run(chrome_command, check=True)

    if not output.is_file() or output.stat().st_size < 100_000:
        raise SystemExit(f"PDF output is missing or unexpectedly small: {output}")
    print(f"Created {output} ({output.stat().st_size:,} bytes)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=ROOT / "SIH_manuscrit_travail.pdf",
        help="PDF output path (default: SIH_manuscrit_travail.pdf)",
    )
    args = parser.parse_args()
    build_pdf(args.output)


if __name__ == "__main__":
    main()
