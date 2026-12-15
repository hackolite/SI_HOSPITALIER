## Identité, admissions et mouvements

Avant toute prescription, tout résultat ou toute facture, le système d'information doit répondre à deux questions d'apparence banale : de qui parle-t-on, et où se trouve cette personne ? L'identité du patient et la trace de ses venues forment le socle du dossier, des plateaux techniques, du codage et des échanges ; une erreur à ce niveau se propage par les interfaces jusqu'à attribuer un résultat à la mauvaise personne. Ce chapitre présente l'identité nationale de santé (INS) et le référentiel national d'identitovigilance (RNIV), l'organisation de l'identitovigilance, le traitement des doublons et des collisions, les situations difficiles, la gestion administrative du malade, les mouvements et les lits, et les indicateurs de pilotage.

### Identité, identifiant, dossier : trois notions distinctes

L'identité est l'ensemble des traits qui permettent de reconnaître une personne (nom de naissance, prénoms, date et lieu de naissance, sexe), complétés par des traits d'usage comme le nom utilisé au quotidien. L'identifiant est un code qui désigne cette personne sans ambiguïté dans un domaine : identifiant permanent du patient (IPP) de l'établissement, matricule INS, identifiant technique d'une application de laboratoire. Le dossier est l'ensemble des informations rattachées à un identifiant. L'identité peut changer, l'identifiant doit rester stable, le dossier s'enrichit à chaque venue. La venue (séjour, consultation, passage aux urgences) porte son propre numéro rattaché à l'IPP, et les mouvements décrivent, à l'intérieur d'une venue, les changements d'unité, de lit ou de statut.

| Niveau | Exemple | Stabilité attendue | Erreur typique |
|---|---|---|---|
| Identité | Traits d'état civil | Évolue, mais tracée | Faute de frappe, inversion |
| Identifiant local | IPP | Permanente | Doublon (deux IPP) |
| Identifiant national | Matricule INS | Permanente | INS non qualifiée utilisée |
| Venue | Numéro de séjour | Durée de la venue | Acte sur la mauvaise venue |
| Mouvement | Transfert d'unité | Horodatée | Saisie tardive ou rétroactive |

Plusieurs domaines d'identification coexistent. La gestion administrative attribue l'IPP, mais le laboratoire, l'imagerie ou la pharmacie gèrent souvent leur propre identifiant interne, rapproché de l'IPP par l'interface. À l'échelle d'un GHT, chaque établissement possède son IPP, et la convergence impose soit un identifiant commun, soit un serveur de rapprochement (*master patient index*) qui maintient les correspondances. Les profils IHE PIX et PDQ, présentés au {{ch:interoperabilite}}, outillent ces correspondances ; ils ne décident pas à la place des humains si deux identités désignent la même personne.

> **NOTE** — L'identité du patient ne doit pas être confondue avec celle des professionnels qui accèdent au SI. La première relève de l'identitovigilance, la seconde de la gestion des identités et des accès traitée au {{ch:iam}}. Les deux se rejoignent dans la traçabilité : qui a fait quoi, sur quel dossier.

### L'INS et le référentiel national d'identitovigilance

#### Composition de l'INS

Depuis le 1er janvier 2021, les données de santé échangées et partagées doivent être référencées avec l'INS. Celle-ci comprend un matricule (le NIR ou, pour une personne en attente d'immatriculation, un numéro identifiant d'attente, NIA), un identifiant d'objet (OID) qui précise l'autorité d'affectation, et des traits de référence : nom de naissance, prénoms de naissance, date de naissance, sexe et code du lieu de naissance. L'établissement les obtient en interrogeant le téléservice INSi de l'Assurance maladie depuis son logiciel de gestion administrative, authentifié par carte de professionnel ou certificat d'établissement, soit en recherche (à partir de la carte Vitale ou des traits), soit en vérification d'une INS déjà enregistrée.

#### Les statuts de confiance

Le RNIV, rendu opposable et décliné en plusieurs volets, repose sur une idée simple : une identité numérique ne vaut que par la confiance qu'on peut lui accorder. Cette confiance résulte de deux contrôles indépendants, le contrôle d'un justificatif d'identité à haut niveau de confiance et la récupération de l'INS par le téléservice, dont le croisement donne quatre statuts.

| Statut | Justificatif contrôlé | INS récupérée | Usage du matricule INS |
|---|---|---|---|
| Identité provisoire | Non | Non | Interdit |
| Identité récupérée | Non | Oui | Interdit pour l'échange |
| Identité validée | Oui | Non | Sans objet |
| Identité qualifiée | Oui | Oui | Autorisé |

Seule l'identité qualifiée autorise à référencer documents et échanges avec le matricule INS (DMP, messagerie sécurisée de santé, interfaces avec les partenaires). Des attributs signalent les situations particulières : identité homonyme, douteuse ou fictive (anonymat prévu par les textes, par exemple). Libellés, justificatifs acceptés et règles de saisie (majuscules, diacritiques, traits d'union) évoluent : ils sont à vérifier dans la version en vigueur du référentiel et à paramétrer dans le logiciel plutôt que laissés à l'appréciation de chaque agent.

> **ATTENTION** — La carte Vitale n'est pas un justificatif d'identité. Elle permet de retrouver une INS, pas de prouver que la personne au guichet est celle qu'elle désigne : une identité obtenue par la seule lecture de la carte reste « récupérée ».

#### Ce que l'INS ne règle pas

L'INS réduit les doublons entre structures, mais ne supprime pas les problèmes locaux. Sans validation de l'identité ni récupération de l'INS, l'identité reste provisoire. Le statut administratif de la personne ne suffit pas à déterminer ce niveau de confiance. Les identifiants internes des applications doivent toujours être rapprochés de l'IPP, et un matricule qui change (NIA remplacé par un NIR) ne doit pas créer un nouveau patient. Surtout, l'INS ne dit rien de l'identification physique au moment du soin : l'équipe doit encore vérifier la concordance entre la personne et le dossier, selon la procédure adaptée à la situation. Un établissement de santé mentale qui suit certains patients depuis trente ans hérite enfin d'un stock d'identités anciennes, qu'il qualifie au fil des venues.

### Organiser l'identitovigilance

L'identitovigilance désigne l'organisation et les moyens qui fiabilisent l'identification des personnes à toutes les étapes de la prise en charge. L'identification primaire crée ou retrouve l'identité numérique au premier contact ; l'identification secondaire vérifie, avant chaque acte, que la personne correspond au dossier, à la prescription ou à l'étiquette. La première relève surtout de l'accueil, la seconde de tous les professionnels qui approchent le patient.

#### Instances et cellule

Le RNIV demande une organisation à deux niveaux : une instance stratégique, qui définit la politique, valide les procédures et suit les indicateurs, et une structure opérationnelle, souvent appelée cellule d'identitovigilance (CIV), qui traite les anomalies au quotidien. La CIV réunit typiquement un référent médical, un cadre du bureau des admissions, un représentant de la DSI et de la qualité et, selon l'activité, des référents du laboratoire, de l'imagerie, de la pharmacie ou du DIM. Elle se réunit à une fréquence adaptée au volume et dispose seule des droits applicatifs de fusion et de correction des traits. Dans un GHT, une coordination de groupement harmonise les règles, surtout lorsqu'un serveur d'identités est partagé ; la place de ces instances dans la gouvernance est discutée au {{ch:gouvernance-moa-moe}}.

| Activité | Accueil | CIV | DSI | Services de soins |
|---|---|---|---|---|
| Créer ou retrouver une identité | R | I | — | C |
| Contrôler le justificatif, qualifier | R | C | — | C |
| Signaler une anomalie | R | I | R | R |
| Décider une fusion ou défusion | C | A/R | C | C |
| Propager et vérifier la correction | — | A | R | C |
| Rédiger les procédures, former | C | R | C | C |

#### Les gestes et les réglages du quotidien

À l'accueil, la règle cardinale est de toujours rechercher avant de créer, par plusieurs critères, et de ne jamais créer une identité parce qu'une recherche sur le nom d'usage n'a rien donné. Dans les unités, le bracelet et la question ouverte (« Pouvez-vous me dire votre nom et votre date de naissance ? ») plutôt que fermée protègent contre les erreurs d'attribution ; l'étiquetage des prélèvements au lit du patient supprime une source classique d'inversion. Le paramétrage compte autant que la formation : recherche phonétique tolérante, affichage des homonymes à la création, champs distincts pour nom de naissance et nom utilisé, verrouillage des traits d'une identité qualifiée. La recette de toute application comporte des scénarios d'identitovigilance : homonymes, identité provisoire, fusion et correction de traits.

### Doublons et collisions : détecter, fusionner, défusionner

#### Deux erreurs asymétriques

Un doublon associe une même personne à deux identifiants ; une collision associe deux personnes à un même dossier. Le doublon fragmente l'information : une allergie notée lors d'un premier séjour reste invisible lors du second, des examens sont refaits. La collision mélange les informations de deux personnes : un traitement ou un groupe sanguin s'affiche dans le mauvais dossier, et chacun peut voir les données de l'autre. Elle est donc à la fois un risque clinique majeur et une violation de confidentialité. D'où la règle qui structure la suite : dans le doute, on tolère un doublon plutôt que de risquer une collision.

#### Détecter

Les doublons arrivent à la CIV par le signalement d'un soignant, le rejet d'une interface pour « patient inconnu », deux IPP recevant le même matricule INS (signal presque certain) ou des requêtes de détection périodiques. Celles-ci appliquent la logique du rapprochement d'enregistrements (*record linkage*) : normaliser les traits, comparer les paires avec des mesures tolérantes aux fautes, pondérer, puis classer en trois zones (distinctes, à examiner, très probablement identiques). Comparer toutes les paires d'une base de 300 000 identités représente 45 milliards de comparaisons ; le blocage ne compare que les identités partageant une clé (début du nom, année de naissance). Les algorithmes phonétiques conçus pour l'anglais sont mal adaptés aux noms français et ultramarins ; une distance d'édition sur des traits normalisés suffit pour un premier outil.

La charge se dimensionne simplement : 40 000 identités créées par an avec 1 % de doublons donnent huit dossiers par semaine, chacun demandant de 15 à 45 minutes. Ce calcul, à recaler localement, justifie le temps dédié de la CIV.

#### Fusionner et défusionner

Fusionner consiste à choisir un identifiant survivant (souvent l'identité qualifiée), à lui rattacher venues et documents de l'identifiant absorbé, conservé comme alias pour router les messages qui le citent encore. Avant toute fusion, la CIV vérifie l'ensemble des traits, l'absence de venues simultanées (deux hospitalisations aux mêmes dates signalent deux personnes), la cohérence du sexe, du groupe sanguin et des antécédents. Certaines applications abonnées ignorent silencieusement le message de fusion ou exigent une opération manuelle : une fusion n'est terminée qu'après vérification dans chaque application aval, y compris pour les documents déjà envoyés à l'extérieur.

La défusion répare une fusion erronée, c'est-à-dire une collision créée par l'établissement lui-même. Chaque venue, document, résultat et prescription doit être réattribué, souvent à la main et avec un regard clinique, car les profils d'interopérabilité usuels n'offrent pas d'annulation simple de fusion. Les professionnels qui ont pu agir sur une information erronée sont informés, l'événement est déclaré, et le DPO évalue s'il constitue une violation de données au sens du RGPD.

#### Un outil simple de détection

L'exemple suivant, en bibliothèque standard, illustre normalisation, comparaison tolérante et blocage. Il ne remplace pas l'outil de l'éditeur ; il sert à comprendre son fonctionnement, à auditer une base ou à préparer une reprise de données.

```python
import unicodedata
from dataclasses import dataclass
from datetime import date
from difflib import SequenceMatcher


@dataclass(frozen=True)
class Identite:
    ipp: str
    nom_naissance: str
    prenom: str
    naissance: date
    sexe: str


def normaliser(texte: str) -> str:
    """Majuscules sans diacritiques ; tirets et apostrophes deviennent espaces."""
    decompose = unicodedata.normalize("NFKD", texte)
    sans_accents = "".join(c for c in decompose if not unicodedata.combining(c))
    for separateur in "-'":
        sans_accents = sans_accents.replace(separateur, " ")
    return " ".join(sans_accents.upper().split())


def similarite(a: str, b: str) -> float:
    return SequenceMatcher(None, normaliser(a), normaliser(b)).ratio()


def score_date(d1: date, d2: date) -> float:
    """1 si égales, 0,7 si jour et mois inversés ou un seul champ diffère."""
    if d1 == d2:
        return 1.0
    if (d1.day, d1.month, d1.year) == (d2.month, d2.day, d2.year):
        return 0.7
    champs = [(d1.day, d2.day), (d1.month, d2.month), (d1.year, d2.year)]
    return 0.7 if sum(x != y for x, y in champs) == 1 else 0.0
```

Le second bloc pondère les traits et ne compare que les identités qui partagent au moins une clé de blocage.

```python
from collections import defaultdict
from itertools import combinations

POIDS = {"nom": 0.35, "prenom": 0.25, "date": 0.30, "sexe": 0.10}


def score(a: Identite, b: Identite) -> float:
    s = (
        POIDS["nom"] * similarite(a.nom_naissance, b.nom_naissance)
        + POIDS["prenom"] * similarite(a.prenom, b.prenom)
        + POIDS["date"] * score_date(a.naissance, b.naissance)
        + POIDS["sexe"] * (a.sexe == b.sexe)
    )
    return round(s, 3)


def cles_de_blocage(ident: Identite) -> list[str]:
    """Une seule clé commune suffit pour comparer deux identités."""
    nom = normaliser(ident.nom_naissance).replace(" ", "")
    return [f"N:{nom[:3]}", f"A:{ident.naissance.year}"]


def doublons_potentiels(
    identites: list[Identite], seuil: float = 0.80
) -> list[tuple[float, str, str]]:
    blocs: dict[str, list[Identite]] = defaultdict(list)
    for ident in identites:
        for cle in cles_de_blocage(ident):
            blocs[cle].append(ident)
    paires: set[tuple[float, str, str]] = set()
    for membres in blocs.values():
        for a, b in combinations(membres, 2):
            if (s := score(a, b)) >= seuil:
                paires.add((s, *sorted((a.ipp, b.ipp))))
    return sorted(paires, reverse=True)
```

Le jeu d'essai, fictif, mêle un doublon par accents et inversion jour-mois, un doublon par abréviation, une homonyme partielle et des jumeaux.

```python
base = [
    Identite("100231", "BELLEMARE", "Marie-Josée", date(1975, 4, 3), "F"),
    Identite("188410", "Bellemare", "Marie Josee", date(1975, 3, 4), "F"),
    Identite("100877", "BELLEMARE", "Marie", date(1952, 11, 20), "F"),
    Identite("145002", "NOEL-SAINTE-ROSE", "Jean", date(1988, 6, 14), "M"),
    Identite("190115", "NOEL STE ROSE", "Jean", date(1988, 6, 14), "M"),
    Identite("162330", "ALEXIS", "Léa", date(2019, 1, 9), "F"),
    Identite("162331", "ALEXIS", "Léo", date(2019, 1, 9), "M"),
]
for s, ipp_a, ipp_b in doublons_potentiels(base):
    print(f"{s:.3f}  {ipp_a} <-> {ipp_b}  -> revue par la CIV")
```

```text
0.964  145002 <-> 190115  -> revue par la CIV
0.910  100231 <-> 188410  -> revue par la CIV
0.817  162330 <-> 162331  -> revue par la CIV
```

Les deux premières paires sont de vrais doublons ; la troisième est un faux positif typique, des jumeaux nés le même jour aux prénoms proches. L'homonyme née en 1952 n'est pas proposée. Poids et seuil sont arbitraires : ils s'ajustent sur un échantillon de paires déjà tranchées par la CIV, en mesurant rappel et précision. Un outil réel ajouterait nom utilisé, lieu de naissance, matricule INS et historique des traits.

> **ATTENTION** — Un score, si élevé soit-il, ne déclenche jamais de fusion automatique. Il alimente une file de travail de la CIV ; la décision reste humaine, documentée et tracée, car une collision coûte bien plus qu'un doublon toléré quelques jours.

### Situations particulières : provisoires, inconnus, homonymes

#### Identités provisoires et patients non identifiés

Aux urgences, une personne inconsciente ou confuse arrive souvent sans justificatif, et la prise en charge ne doit jamais attendre l'identification. Une identité provisoire est créée selon une convention locale documentée (nom de code, sexe constaté, âge estimé), un bracelet est posé et tous les actes y sont rattachés jusqu'au rapprochement par la CIV. Des noms de code distinctifs évitent les confusions au téléphone que favorisent les séries « INCONNU 1 », « INCONNU 2 ». En situation sanitaire exceptionnelle, des kits (dossiers et bracelets prénumérotés, identités créables en série, articulation avec le système national de suivi des victimes SI-VIC) sont testés lors des exercices du plan blanc (voir {{ch:plateaux-techniques-urgences}}).

#### Homonymes, naissances multiples, changements d'état civil

L'homonymie est fréquente dans les bassins où quelques patronymes dominent, ce qui est le cas de nombreux territoires insulaires ; l'attribut « homonyme » déclenche une alerte et une vérification supplémentaire à chaque acte. Les naissances multiples produisent l'inverse d'un doublon, des traits presque identiques pour des personnes distinctes. Les changements d'état civil se traitent par mise à jour tracée de l'identité existante, jamais par création ; l'historique des traits antérieurs, qui peut révéler un changement de la mention du sexe, est réservé à la CIV.

#### Les situations propres à la santé mentale

La psychiatrie met l'identitovigilance à l'épreuve. Une personne amenée par les secours, sans document, peut être hors d'état de décliner son identité, ou en déclarer une autre avec une parfaite sincérité : l'identité est alors provisoire et douteuse. Les personnes sans domicile sont enregistrées avec leur adresse de domiciliation, souvent sans téléphone fiable, les équipes mobiles psychiatrie-précarité devenant le canal de contact. Les mesures de protection juridique (tutelle, curatelle, habilitation familiale) et les coordonnées du mandataire doivent être enregistrées de façon structurée. Le logiciel distingue quatre rôles souvent confondus dans une rubrique « contact » : personne à prévenir, personne de confiance, représentant légal ou mandataire, et tiers demandeur en cas de soins à la demande d'un tiers. Les demandes de non-divulgation de présence s'imposent au standard et aux outils de recherche. Enfin, en soins sans consentement, l'identité figure dans les décisions d'admission et les saisines du juge : une erreur fragilise la procédure elle-même (voir {{ch:dossier-patient-medicament}}).

**Scénario fictif — Mangot-Vulcin.** Un homme est conduit de nuit par les secours, sans papiers, et une mesure de soins sur décision du représentant de l'État est engagée. L'accueil saisit en identité provisoire le nom qu'il déclare, avec une date de naissance approximative. Le lendemain, une infirmière du centre médico-psychologique reconnaît un patient suivi depuis des années sous une orthographe voisine. Le bureau des admissions ne fusionne pas : il saisit la CIV, qui compare les traits, vérifie l'absence de venues simultanées et contacte le mandataire de curatelle mentionné dans l'ancien dossier. Le justificatif transmis par le mandataire permet de qualifier l'identité ; la fusion est décidée, propagée et vérifiée dans le dossier et la pharmacie, et les actes établis sous l'identité provisoire sont rectifiés. Le retour d'expérience ajoute un champ structuré « mesure de protection » et rend la recherche phonétique obligatoire avant création.

### Gestion administrative du malade et planification

La gestion administrative du malade (GAM) couvre pré-admission, admission, vérification des droits auprès de l'Assurance maladie et des complémentaires, personnes à contacter, venues et éléments de facturation ; elle est le premier maillon de la chaîne décrite au {{ch:activite-facturation-supports}}. Ses téléservices la rendent dépendante de la connectivité externe : sur un territoire relié par câbles sous-marins, une coupure prolongée impose une saisie différée puis une reprise des contrôles. Sa qualité se juge sur des détails : des champs obligatoires mal conçus produisent des valeurs fictives (téléphone « 0000000000 »), et les commentaires libres accueillent parfois des informations cliniques visibles de tous les agents.

La planification relie une demande à un créneau, une ressource et un lieu, et gère annulations, reports et changements de modalité. Les rappels automatisés exigent un numéro fiable et un contenu sobre : en santé mentale, un SMS mentionnant « votre rendez-vous au CMP de psychiatrie » sur un téléphone partagé constituerait une divulgation. Un canal téléphonique et un accueil physique restent nécessaires pour les personnes éloignées du numérique.

### Mouvements et lits

Une admission, une mutation ou une sortie change la localisation du patient et les équipes responsables, et alimente pharmacie, laboratoire, restauration, gestion des lits et facturation. Le SI distingue l'heure de l'événement réel de celle de sa saisie : un mouvement saisi en fin de poste laisse un patient « encore » en médecine pour la pharmacie alors qu'il dort en chirurgie. Unité médicale responsable et unité d'hébergement, lorsqu'un patient est hébergé hors de son service, sont gérées séparément, car elles conditionnent responsabilité clinique et codage.

| Événement métier | Message HL7 v2 usuel | Conséquence aval |
|---|---|---|
| Pré-admission | ADT A05 | Préparation, réservation de lit |
| Admission | ADT A01 | Ouverture des droits applicatifs |
| Mutation ou transfert | ADT A02 | Changement d'unité destinataire |
| Sortie | ADT A03 | Clôture, facturation, lit libéré |
| Absence provisoire, retour | ADT A21, A22 | Suspension temporaire |
| Annulation (admission, sortie) | ADT A11, A13 | Retour à l'état antérieur |
| Fusion d'identités | ADT A40 | Rattachement à l'IPP survivant |

Ces codes sont des repères ; le profil national de gestion administrative du CI-SIS précise les événements, et chaque contrat d'interface fixe ceux qu'une application émet ou consomme. Une application qui ignore les annulations laisse « sorti » un patient toujours hospitalisé.

Un lit n'est pas seulement libre ou occupé : il peut être réservé, à nettoyer, bloqué (travaux, isolement septique) ou fermé faute de personnel. Une sortie enregistrée avant la libération de la chambre fait apparaître une place trop tôt ; une sortie non saisie masque une capacité. Les cellules de gestion des lits ont besoin de statuts définis par les métiers et de saisies rapides. En santé mentale s'ajoutent les sorties de courte durée et programmes de soins encadrés par le Code de la santé publique, les absences non autorisées qui déclenchent un signalement, et les chambres d'isolement soumises à un régime juridique propre.

### Mesurer la qualité des identités et des mouvements

La qualité d'une donnée se définit par rapport à un usage : exactitude, complétude, cohérence, actualité, unicité et traçabilité ne pèsent pas de la même façon pour planifier un rendez-vous ou alimenter le DMP. Quelques indicateurs suffisent, à condition d'être définis précisément, calculés automatiquement et restitués aux équipes capables de corriger la cause ; le {{ch:donnees-pilotage}} décrit la fiche qui doit accompagner chacun.

| Indicateur | Calcul | Cible indicative | Destinataire |
|---|---|---|---|
| Identités qualifiées | Qualifiées / venues du mois | > 85 % hors urgences | Instance stratégique |
| Doublons créés | Fusions / créations du mois | < 1 % | CIV, accueil |
| Collisions détectées | Nombre par trimestre | 0, chacune analysée | Direction, qualité |
| Délai de traitement | Médiane signalement-clôture | < 7 jours | CIV |
| Délai de saisie des mouvements | Médiane heure réelle-saisie | < 30 min | Cadres d'unité |
| Port du bracelet | Audit sur échantillon | > 95 % | Direction des soins |

Ces cibles indicatives sont à recaler sur la situation de départ ; une hausse des doublons peut aussi signifier que la détection s'améliore.

> **ASTUCE** — Mesurez séparément les doublons créés dans le mois et le stock historique. Le premier indicateur pilote les pratiques d'accueil, le second une campagne d'assainissement ; les additionner rend les deux illisibles.

### Erreurs fréquentes

- **Fusionner sur la ressemblance** — Rapprocher deux identités sur le nom et la date, sans vérifier lieu de naissance, venues et antécédents, transforme un doublon en collision.
- **Confondre récupérée et qualifiée** — Utiliser dans un échange externe le matricule INS d'une identité obtenue par la seule carte Vitale.
- **Oublier les applications aval** — Considérer une fusion terminée dans la GAM alors que le laboratoire ou l'imagerie conservent deux dossiers.
- **Créer au lieu de chercher** — Créer une identité après une recherche infructueuse sur le seul nom d'usage.
- **Ignorer le mode dégradé** — Ne pas avoir prévu comment créer des identités et tracer les mouvements lorsque la GAM est indisponible (voir {{ch:pca-pra}}).

### Liste de contrôle

- [ ] Une politique d'identitovigilance validée désigne l'instance stratégique et la CIV, avec leurs droits applicatifs.
- [ ] Les règles du RNIV en vigueur sont paramétrées dans la GAM (traits, statuts, attributs).
- [ ] La recherche multicritère et phonétique est obligatoire avant toute création.
- [ ] Une convention d'identité provisoire et des kits prénumérotés existent pour les urgences et les afflux massifs.
- [ ] Fusion et défusion imposent une décision humaine tracée et ont été testées sur données fictives, application aval comprise.
- [ ] Les indicateurs ci-dessus sont calculés automatiquement et revus en instance.

### En résumé

- Identité, identifiant, dossier, venue et mouvement sont des notions distinctes ; les confondre produit des erreurs qui se propagent par les interfaces.
- L'INS ne vaut pour l'échange que si l'identité est qualifiée, vérifiée par un justificatif et confirmée par le téléservice ; la carte Vitale ne prouve pas l'identité.
- L'identitovigilance repose sur une instance stratégique, une cellule dotée de droits spécifiques et des gestes quotidiens : rechercher avant de créer, bracelet, question ouverte.
- Le doublon fragmente, la collision mélange : dans le doute, on tolère un doublon et l'on ne fusionne jamais sans décision humaine documentée.
- Un outil de détection normalise, bloque et pondère ; il alimente une file de travail et se calibre sur des cas déjà tranchés.
- Identités provisoires, jumeaux, personnes sans domicile, mesures de protection et soins sans consentement exigent des procédures et des champs structurés propres.
- Les mouvements distinguent heure réelle et heure de saisie, traitent les annulations et alimentent une gestion des lits aux statuts définis par les métiers.
- Quelques indicateurs bien définis suffisent à piloter, s'ils sont restitués à ceux qui peuvent corriger la cause.
