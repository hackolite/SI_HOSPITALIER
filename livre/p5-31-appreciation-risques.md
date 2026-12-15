## Apprécier et traiter les risques : méthodes et métriques

Tout SMSI repose sur une affirmation que l'auditeur finira par vérifier : les mesures en place ont été choisies parce qu'elles traitent des risques identifiés, et non parce qu'elles figuraient dans un catalogue. L'appréciation des risques est l'opération qui rend cette affirmation vraie. Elle relie trois mondes qui se parlent mal : celui des soins, qui sait ce qu'une heure sans dossier patient signifie pour une équipe mobile ; celui des techniciens, qui savent par où un attaquant entrerait ; celui de la direction, qui seule peut décider de ce qui sera traité, différé ou accepté. Le vocabulaire de base, critères DICP, besoins de sécurité, menace, vulnérabilité, a été posé au {{ch:dicp-risque}}. Ce chapitre passe à la pratique.

Il présente les principales méthodes et des échelles adaptées à la santé, déroule les cinq ateliers d'EBIOS Risk Manager sur un exemple fictif, discute la valeur réelle des calculs de risque, puis décrit le registre, l'articulation avec l'analyse d'impact exigée par le RGPD, l'acceptation du risque résiduel et l'homologation. Un jeu complet de métriques prêtes à adapter figure à l'{{ch:metriques-risques}}.

### Choisir une méthode d'appréciation

Les méthodes d'appréciation des risques se ressemblent davantage que leurs promoteurs ne l'admettent. Toutes identifient ce qui a de la valeur, imaginent ce qui peut lui arriver, estiment la gravité et la vraisemblance de ces scénarios, puis comparent le résultat à des critères fixés à l'avance. Elles diffèrent par leur point d'entrée, par leur niveau d'outillage et par la place qu'elles accordent aux chiffres.

| Méthode | Origine | Approche | Usage à l'hôpital |
|---|---|---|---|
| ISO/IEC 27005:2022 | ISO et CEI | Cadre générique, par événements ou par actifs | Référence pour répondre à l'ISO/IEC 27001 |
| EBIOS Risk Manager | ANSSI, 2018 | Scénarios, cinq ateliers, écosystème | SMSI, projets sensibles, homologation |
| MEHARI | CLUSIF | Base de scénarios et questionnaires d'audit | Diagnostic outillé et récurrent |
| NIST SP 800-30 | NIST (États-Unis) | Guide générique, plusieurs approches | Dialogue avec des fournisseurs américains |
| Open FAIR | The Open Group | Quantitative, fréquences et pertes | Arbitrage budgétaire sur quelques risques |
| AMDEC, nœud papillon | Sûreté de fonctionnement | Défaillances, causes et barrières | Risques accidentels et processus de soins |

Deux familles se dégagent. Les approches par actifs partent de l'inventaire et recensent, pour chaque serveur, application ou local, menaces et vulnérabilités : exhaustives et rassurantes, elles deviennent vite ingérables dans un hôpital qui compte des centaines d'applications, et noient les quelques scénarios qui comptent. Les approches par scénarios partent des événements redoutés et des sources de risque capables de les provoquer ; elles produisent moins de lignes, mieux argumentées et plus parlantes pour la direction. La révision 2022 de l'ISO/IEC 27005 reconnaît les deux voies, approche par événements et approche par actifs, et admet qu'on les combine.

La seconde ligne de partage oppose le qualitatif, des échelles ordinales qui suffisent à hiérarchiser et à décider, au quantitatif, qui exprime le risque en pertes probables et exige des données que peu d'hôpitaux possèdent. ISO 31000:2018 fournit le cadre général de management du risque, et ISO 27799:2016 son application aux informations de santé.

En France, EBIOS Risk Manager s'impose souvent par défaut : publiée par l'ANSSI, gratuite, connue des prestataires, elle place au centre de l'analyse l'écosystème dont dépend un SIH, éditeurs, hébergeur, établissement support du GHT. Le choix compte toutefois moins que la constance : un registre coté chaque année avec les mêmes règles vaut mieux qu'une succession de méthodes changées au gré des consultants. Les qualiticiens, familiers de l'AMDEC et des analyses de causes, sont des animateurs précieux, à condition de ne pas transposer à des attaquants qui s'adaptent des échelles conçues pour des défaillances accidentelles.

### Des échelles qui parlent aux soignants

Une échelle de cotation est un instrument de traduction. Elle doit permettre à un cadre de santé, à un administrateur système et à un directeur financier d'attribuer le même niveau au même événement. Cela exige des critères observables, une durée, un nombre de patients, un effet clinique, plutôt que des adjectifs. Quatre niveaux suffisent ; un nombre pair interdit le refuge dans la valeur médiane.

| Gravité | Patients et soins | Continuité de l'activité | Données et droits |
|---|---|---|---|
| G1 Mineure | Aucun effet sur la prise en charge | Gêne locale, contournement simple | Donnée peu sensible, sans diffusion |
| G2 Sérieuse | Retard sans conséquence clinique | Mode dégradé maîtrisé, moins de 24 h | Exposition interne de quelques dossiers |
| G3 Grave | Perte de chance réversible | Déprogrammations, ruptures de suivi | Données de nombreux patients exposées |
| G4 Majeure | Dommage grave possible, décès | Activité critique arrêtée | Divulgation publique ou très sensible |

La vraisemblance se cote sur quatre niveaux symétriques : V1 improbable (moyens importants requis, jamais observé dans le secteur), V2 possible (observé dans le secteur, mesures partielles), V3 probable (fréquent dans le secteur ou déjà survenu ici), V4 quasi certaine (menace active et vulnérabilité connue). Des repères de fréquence, de moins d'une fois en dix ans à plusieurs fois par an, aident pour les événements accidentels ; pour une attaque, la vraisemblance dépend surtout de la motivation de l'attaquant et de la difficulté du chemin.

Deux règles rendent ces échelles utilisables. La gravité d'un scénario est le maximum des dimensions cotées, jamais leur moyenne : une divulgation majeure n'est pas atténuée par l'absence d'effet financier. Les échelles sont communes à tout l'établissement, idéalement à tout le GHT, faute de quoi aucune consolidation n'a de sens. L'annexe ajoute des dimensions financière, réglementaire et d'image, avec des seuils à recaler sur la taille de l'établissement.

La santé a ses spécificités. La perte de chance, notion familière aux médecins et aux juges, donne un critère clinique précis au niveau G3. La continuité ne se mesure pas seulement en heures d'arrêt : une rupture de traitement pour un patient suivi en ambulatoire peut avoir des effets différés de plusieurs semaines. En santé mentale, la sensibilité des informations est telle qu'une divulgation portant sur un seul dossier peut justifier une cotation G4, quand la même fuite pour une consultation de dermatologie relèverait de G2.

> **ASTUCE** — Faites coter la gravité par les soignants et les responsables d'activité, la vraisemblance par les équipes techniques et le RSSI, puis confrontez les deux en séance. Chaque groupe juge mieux ce qu'il connaît, et la confrontation fait émerger les hypothèses implicites, comme le mode dégradé que les uns croient opérationnel et que les autres savent jamais exercé.

### Les cinq ateliers d'EBIOS RM à Mangot-Vulcin

EBIOS Risk Manager, publiée par l'ANSSI en 2018, organise l'analyse en cinq ateliers : cadrage et socle de sécurité, sources de risque, scénarios stratégiques, scénarios opérationnels, traitement du risque. Les ateliers 1 et 5 encadrent l'étude ; les ateliers 2 à 4 en forment le cœur et se rejouent selon deux cycles, l'un stratégique, de quelques années, l'autre opérationnel, au moins annuel et après tout incident significatif. Ces trois ateliers portent sur les menaces intentionnelles ; l'essentiel des risques accidentels et environnementaux est traité par le socle de sécurité, c'est-à-dire par la conformité aux référentiels applicables.

**Scénario fictif — Mangot-Vulcin.** L'exemple qui suit est entièrement fictif et ne décrit pas le système d'information réel de l'établissement. On suppose que l'établissement de santé mentale de Mangot-Vulcin conduit une étude EBIOS RM sur sa prise en charge ambulatoire : centres médico-psychologiques (CMP), hôpitaux de jour et équipes mobiles qui interviennent au domicile des patients. Le dossier patient informatisé (DPI) est hébergé par l'établissement support du GHT ; les équipes mobiles s'y connectent depuis des portables par un VPN ; les échanges avec les médecins traitants passent par une messagerie sécurisée de santé ; l'éditeur du DPI assure la maintenance à distance. L'équipe d'étude réunit le RSSI, le DPO, un psychiatre chef de pôle, deux cadres de santé, le responsable de l'exploitation et le correspondant qualité.

#### Atelier 1 : cadrage, événements redoutés et socle

Le cadrage fixe le périmètre, les participants, le calendrier, une dizaine de demi-journées sur trois mois, et les échelles, puis identifie les valeurs métier à protéger et les biens supports qui les portent. L'équipe retient quatre valeurs métier : le suivi ambulatoire des patients (VM1), avec ses rendez-vous, ses visites à domicile et ses traitements injectables à intervalle fixe ; la gestion des soins sans consentement (VM2), enserrée dans des délais légaux et sous le contrôle du juge ; le secret des informations de santé mentale (VM3) ; la coordination avec les partenaires sanitaires et médico-sociaux (VM4). Les biens supports sont le DPI, les postes des CMP, les portables des équipes mobiles, l'annuaire, le VPN, la messagerie et la téléphonie.

Les événements redoutés croisent une valeur métier et un critère de sécurité, puis reçoivent une gravité cotée sur l'échelle de l'établissement par les soignants eux-mêmes.

| Événement redouté | Valeurs métier | Impacts principaux | Gravité |
|---|---|---|---|
| ER1 DPI indisponible pour les CMP plus de 48 h | VM1, VM2 | Ruptures de traitement, délais légaux menacés | G3 |
| ER2 Divulgation publique de dossiers psychiatriques | VM3 | Stigmatisation, mise en danger, sanction | G4 |
| ER3 Consultation illégitime du dossier d'une personne connue | VM3 | Atteinte à la vie privée, perte de confiance | G3 |
| ER4 Altération de prescriptions ou de certificats | VM1, VM2 | Erreur thérapeutique, mesure irrégulière | G4 |

L'examen du socle confronte ensuite l'existant aux référentiels applicables, RGPD, PGSSI-S, politique de sécurité du GHT, guide d'hygiène de l'ANSSI. Quatre écarts ressortent : le VPN n'exige qu'un mot de passe ; les postes partagés des CMP utilisent des comptes génériques ; les sauvegardes des serveurs locaux n'ont jamais été restaurées en test ; aucune revue des habilitations au DPI n'a eu lieu depuis deux ans. Ces écarts entrent directement dans le plan de traitement, sans attendre la fin de l'étude.

#### Atelier 2 : qui pourrait nous viser, et pourquoi

Le deuxième atelier recense les sources de risque et leurs objectifs visés, puis retient les couples les plus pertinents au regard de leur motivation, de leurs ressources et de leur activité constatée dans le secteur.

| Source de risque | Objectif visé | Motivation et ressources | Retenu |
|---|---|---|---|
| Groupe cybercriminel | Extorsion par chiffrement et menace de divulgation | Forte, ressources importantes | Oui |
| Agent interne curieux | Consulter le dossier d'un proche ou d'une personnalité | Moyenne, accès légitime | Oui |
| Proche d'un patient en conflit | Obtenir des informations, peser sur une mesure | Forte, ressources faibles | Oui |
| Hacktiviste | Défigurer le site, dénoncer une décision | Faible, ressources moyennes | Non, veille |
| Service de renseignement étatique | Espionnage | Intérêt très faible | Non |

Le groupe cybercriminel n'a aucun intérêt particulier pour la psychiatrie, mais les établissements de santé figurent régulièrement parmi ses victimes, ce qui suffit à le retenir. L'agent curieux est la source la plus probable de violation de confidentialité, et la plus difficile à prévenir, puisqu'il agit avec des droits légitimes. Écarter l'acteur étatique n'est pas de la naïveté : c'est une décision argumentée et consignée, à réexaminer si le contexte change.

#### Atelier 3 : l'écosystème et les scénarios stratégiques

Le troisième atelier cartographie les parties prenantes par lesquelles un attaquant pourrait passer. EBIOS RM propose de les coter sur quatre critères : la dépendance de l'établissement à leur égard, leur pénétration dans le système d'information, leur maturité en cybersécurité et la confiance qu'on leur accorde. Le niveau de menace d'une partie prenante rapporte son exposition, produit de la dépendance et de la pénétration, à sa fiabilité cyber, produit de la maturité et de la confiance. L'équipe fixe elle-même les seuils qui classent chaque partie prenante en zone de danger, de contrôle ou de veille. Le calcul tient en quelques lignes.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class PartiePrenante:
    nom: str
    dependance: int
    penetration: int
    maturite: int
    confiance: int

    @property
    def menace(self) -> float:
        exposition = self.dependance * self.penetration
        fiabilite = self.maturite * self.confiance
        return exposition / fiabilite


def zone(menace: float, danger: float = 2.0, controle: float = 0.9) -> str:
    if menace >= danger:
        return "danger"
    return "contrôle" if menace >= controle else "veille"


ECOSYSTEME = [
    PartiePrenante("Éditeur du DPI (télémaintenance)", 4, 4, 2, 3),
    PartiePrenante("Établissement support (hébergement)", 4, 3, 3, 4),
    PartiePrenante("Opérateur de télécommunications", 4, 1, 3, 3),
    PartiePrenante("Prestataire de transcription", 2, 2, 1, 2),
    PartiePrenante("Partenaires médico-sociaux", 2, 1, 1, 3),
]

for pp in sorted(ECOSYSTEME, key=lambda p: p.menace, reverse=True):
    print(f"{pp.nom:<38}{pp.menace:5.2f}  {zone(pp.menace)}")
```

Avec des critères cotés de 1 à 4 et des seuils fixés à 2 et 0,9, le programme produit le classement suivant.

```text
Éditeur du DPI (télémaintenance)       2.67  danger
Prestataire de transcription           2.00  danger
Établissement support (hébergement)    1.00  contrôle
Partenaires médico-sociaux             0.67  veille
Opérateur de télécommunications        0.44  veille
```

L'éditeur du DPI arrive en tête : il est indispensable, il dispose d'un accès permanent de télémaintenance, et l'établissement ne sait rien de ses pratiques de sécurité. Le prestataire de transcription des dictées médicales surprend davantage ; il pèse peu dans le fonctionnement, mais reçoit des enregistrements très sensibles et n'a jamais répondu au questionnaire de sécurité. L'établissement support, très pénétrant, reste en zone de contrôle parce que sa maturité est documentée par des audits réguliers. Ces cotations sont des jugements d'équipe : elles rendent la discussion explicite, sans prétendre à l'exactitude.

Les scénarios stratégiques décrivent ensuite à grands traits comment une source de risque atteint un événement redouté, directement ou par l'écosystème. Trois sont retenus. Dans SS1, le groupe cybercriminel compromet l'éditeur, emprunte son accès de télémaintenance, chiffre les serveurs et exfiltre des données (ER1, ER2). Dans SS2, il hameçonne un soignant d'équipe mobile, se connecte au VPN avec le mot de passe volé et progresse jusqu'à l'annuaire (ER1, ER2, ER4). Dans SS3, un agent consulte par curiosité le dossier d'une personnalité locale suivie au CMP (ER3). Un quatrième, où un proche obtient des informations par téléphone auprès d'un secrétariat, appelle une simple mesure organisationnelle. Des mesures sur l'écosystème sont identifiées dès ce stade : clauses de sécurité et droit d'audit chez l'éditeur, engagement de confidentialité du prestataire de transcription.

#### Atelier 4 : les scénarios opérationnels

Le quatrième atelier détaille les modes opératoires techniques des scénarios stratégiques, en suivant les phases proposées par la méthode : connaître la cible, y rentrer, trouver ce qui a de la valeur, l'exploiter. Chaque action élémentaire reçoit une vraisemblance. Pour SS2, l'équipe aboutit à la chaîne suivante.

```text
SO2 — Hameçonnage d'un soignant d'équipe mobile, puis rançongiciel
CONNAÎTRE  Collecte des adresses sur le site et les réseaux sociaux        V4
RENTRER    Faux message « mise à jour du VPN », saisie du mot de passe     V3
           Connexion au VPN avec l'identifiant volé, sans second facteur   V4
TROUVER    Reconnaissance de l'annuaire, comptes de service mal protégés   V3
           Élévation de privilèges par un compte d'administration          V3
EXPLOITER  Export des dossiers, puis chiffrement des serveurs et du DPI    V3
Vraisemblance retenue : V3 (probable), celle des maillons les plus difficiles
```

La règle d'agrégation retenue, une chaîne n'est pas plus vraisemblable que son maillon le plus difficile, est simple et prudente ; la méthode en admet d'autres, pourvu que la règle soit écrite et appliquée à tous les scénarios. L'intérêt de l'atelier est surtout de montrer où une mesure casse la chaîne : un second facteur sur le VPN fait passer l'étape de connexion de V4 à V1. L'équipe retiendra pourtant V2 après traitement, car d'autres chemins d'entrée restent ouverts. Les scénarios SO1 et SO3 sont détaillés de la même manière.

#### Atelier 5 : la stratégie de traitement

Le dernier atelier synthétise les risques, choisit pour chacun une option, réduire, transférer, éviter ou accepter, et formalise le plan d'amélioration continue de la sécurité (PACS), qui regroupe les mesures, leurs responsables, leurs échéances et leur coût. Les risques sont réévalués après mesures, selon des règles admises à l'avance : une mesure de prévention abaisse la vraisemblance, une mesure de limitation comme une sauvegarde hors ligne restaurée en test abaisse la gravité, une assurance n'abaisse ni l'une ni l'autre.

| Risque | Initial | Mesures principales | Résiduel |
|---|---|---|---|
| R1 Rançongiciel par la télémaintenance (SO1) | G4 V3, critique | Bastion avec second facteur, accès ouvert à la demande et enregistré | G3 V2, élevé |
| R2 Rançongiciel par hameçonnage et VPN (SO2) | G4 V3, critique | Second facteur sur le VPN, EDR supervisé, sauvegarde hors ligne testée | G3 V2, élevé |
| R3 Consultation illégitime (SO3) | G3 V3, critique | Accès par équipe de soins, alertes, contrôles a posteriori | G3 V2, élevé |
| R4 Informations obtenues par téléphone | G3 V2, élevé | Procédure de rappel, sensibilisation des secrétariats | G3 V1, modéré |
| R5 Coupure du lien vers l'hébergeur | G3 V2, élevé | Second lien, mode dégradé papier exercé | G2 V2, modéré |
| R6 Vol d'un portable d'équipe mobile | G2 V4, élevé | Chiffrement du disque, effacement à distance | G1 V4, modéré |
| R7 Altération de prescriptions dans le DPI | G4 V2, élevé | Traçabilité, revue pharmaceutique, contrôle d'intégrité | G4 V1, élevé |

Les risques R5, accidentel, et R6, malveillance opportuniste, ne viennent pas des scénarios EBIOS : ils proviennent du socle et de l'analyse complémentaire conduite avec le PCA. Le contrôle a posteriori des accès, mesure clé de R3, suppose des traces exploitables et une procédure de revue connue des agents (voir {{ch:traces-journalisation}}). R7 illustre une règle de plancher : un événement de gravité majeure ne descend jamais sous le niveau élevé, quelle que soit sa vraisemblance. Aucun des risques résiduels n'est critique ; les quatre risques élevés devront faire l'objet d'une acceptation formelle par le directeur.

### Ce que valent les calculs de risque

La plupart des registres calculent un score en multipliant la gravité par la vraisemblance, ce qui se résume par $R = G \times V$. La formule est commode, mais G et V sont des rangs, non des mesures : dire que G3 vaut trois fois G1 n'a pas plus de sens que dire qu'une mention « bien » vaut deux fois une mention « passable ». Le produit écrase surtout des situations très différentes : G4 × V1, l'événement rare et catastrophique, G2 × V2, l'incident courant et gênant, et G1 × V4, la nuisance quotidienne, obtiennent tous le score 4. Un registre trié par score place la perte de la salle informatique au niveau d'un désagrément mineur.

Deux corrections suffisent le plus souvent. La première remplace le produit par une matrice dont chaque case est fixée par décision explicite, asymétrique au profit de la gravité ; c'est là que s'inscrit la règle de plancher qui maintient tout événement G4 au moins au niveau élevé. La seconde fixe une règle de départage : à niveau égal, la gravité prime, puis l'atteinte aux patients. Le programme suivant applique la matrice de l'établissement aux risques résiduels de Mangot-Vulcin, les place dans la grille et les classe.

```python
from typing import NamedTuple

NIVEAUX = ("faible", "modéré", "élevé", "critique")
# Lignes : gravité G1 à G4 ; colonnes : vraisemblance V1 à V4.
MATRICE = (
    (0, 0, 1, 1),
    (0, 1, 2, 2),
    (1, 2, 3, 3),
    (2, 2, 3, 3),
)


class Risque(NamedTuple):
    ident: str
    gravite: int
    vraisemblance: int

    def niveau(self) -> int:
        return MATRICE[self.gravite - 1][self.vraisemblance - 1]


def grille(risques: list[Risque]) -> str:
    cases: dict[tuple[int, int], list[str]] = {}
    for r in risques:
        cases.setdefault((r.gravite, r.vraisemblance), []).append(r.ident)
    lignes = ["    V1        V2        V3        V4"]
    for g in range(4, 0, -1):
        cellules = [",".join(cases.get((g, v), ["."])) for v in range(1, 5)]
        lignes.append(f"G{g}  " + "".join(f"{c:<10}" for c in cellules).rstrip())
    return "\n".join(lignes)


residuels = [Risque("R1", 3, 2), Risque("R2", 3, 2), Risque("R3", 3, 2)]
residuels += [Risque("R4", 3, 1), Risque("R5", 2, 2), Risque("R6", 1, 4)]
residuels += [Risque("R7", 4, 1)]
print(grille(residuels))
# Priorisation : niveau d'abord ; à niveau égal, la gravité prime.
for r in sorted(residuels, key=lambda r: (r.niveau(), r.gravite), reverse=True):
    print(r.ident, f"G{r.gravite}V{r.vraisemblance}", NIVEAUX[r.niveau()])
```

La sortie montre la grille, puis l'ordre de traitement. R7, de vraisemblance minimale, passe devant les trois risques G3 × V2 : c'est l'effet voulu de la règle de départage, que le comité doit assumer en connaissance de cause. Un tri par score l'aurait relégué au rang de R5 et R6.

```text
    V1        V2        V3        V4
G4  R7        .         .         .
G3  R4        R1,R2,R3  .         .
G2  .         R5        .         .
G1  .         .         .         R6
R7 G4V1 élevé
R1 G3V2 élevé
R2 G3V2 élevé
R3 G3V2 élevé
R4 G3V1 modéré
R5 G2V2 modéré
R6 G1V4 modéré
```

L'agrégation pose un second problème. Dix risques faibles ne font pas un risque critique, et un risque critique ne se dilue pas dans une moyenne : pour présenter l'exposition d'une activité ou d'un établissement, on montre le niveau maximal et la répartition par classe, jamais une somme ni une moyenne de scores.

Les méthodes quantitatives promettent d'échapper à ces conventions. La plus ancienne calcule une espérance de perte annuelle, fréquence multipliée par coût unitaire ; Open FAIR estime fréquences et pertes par des fourchettes qu'une simulation de Monte-Carlo combine en distribution de pertes. Ces approches parlent la langue du directeur financier et éclairent un choix d'investissement, entre une seconde salle informatique et une assurance par exemple. Mais les données de fréquence fiables manquent dans le secteur, et la sécurité des patients ne se convertit pas en euros sans débat éthique.

> **ATTENTION** — Un score de 7,83 sur une échelle construite à partir de quatre niveaux ordinaux n'est pas plus juste qu'un « élevé » : il est seulement plus trompeur. La fausse précision donne aux décideurs l'illusion d'une mesure là où il n'y a qu'un jugement d'équipe. Affichez des niveaux, documentez les hypothèses, et réservez les chiffres aux quelques risques pour lesquels des données réelles existent.

Les biais humains pèsent autant que les formules : ancrage sur la première valeur proposée, optimisme sur des mesures jamais testées, surestimation du scénario médiatisé la veille. Quelques scénarios étalons, cotés collectivement et relus chaque année, servent de garde-fou.

### Tenir le registre des risques

Le registre est la mémoire de l'appréciation : il conserve, pour chaque risque, ce qui a été analysé, décidé et fait, et figure parmi les premières pièces que demande un auditeur. Un tableur partagé suffit souvent ; un outil dédié se justifie quand plusieurs établissements d'un GHT consolident leurs registres.

| Champ | Contenu | Exemple à Mangot-Vulcin |
|---|---|---|
| Identifiant et intitulé | Référence stable, scénario en une phrase | R2 Rançongiciel par hameçonnage et VPN |
| Scénario | Source de risque, chemin, événement redouté | Cybercriminel, SO2, ER1 et ER2 |
| Valeurs métier et biens supports | Ce qui est atteint | Suivi ambulatoire, VPN, annuaire, DPI |
| Propriétaire | Responsable qui décide du traitement | Directeur référent du pôle ambulatoire |
| Cotation initiale | Gravité, vraisemblance, niveau | G4 V3, critique |
| Mesures existantes et prévues | Avec renvoi au plan de traitement | Second facteur VPN (action A-12) |
| Cotation résiduelle | Après mesures vérifiées | G3 V2, élevé |
| Décision et échéance | Traitement, acceptation, date de revue | Accepté jusqu'au 30 juin 2027 |

Un risque suit un cycle de vie simple : identifié, coté, traité, accepté ou clos, puis réexaminé. Le registre est revu au moins chaque année en comité de sécurité, et à chaque changement de contexte : incident, nouveau projet, changement d'hébergeur, alerte sectorielle. Quelques dizaines de risques actifs suffisent à un établissement de taille moyenne ; au-delà de cent, le registre devient un inventaire que personne ne lit.

Chaque risque est relié aux mesures de la déclaration d'applicabilité et aux actions du plan de traitement, ce qui permet de justifier chaque mesure par un risque et de vérifier qu'aucun risque élevé n'est orphelin (voir {{ch:smsi}}). Le registre ne contient aucune donnée nominative de patient ni d'agent : un risque de consultation illégitime se décrit sans nommer la personnalité concernée. Il expose en revanche les faiblesses de l'établissement, et se diffuse donc selon le besoin d'en connaître.

> **NOTE** — Le registre des risques de sécurité et le registre des activités de traitement exigé par l'article 30 du RGPD sont deux documents distincts. Le premier recense des scénarios et des décisions ; le second décrit des traitements de données personnelles. Ils se répondent : chaque traitement sensible du second doit trouver ses risques dans le premier.

### Analyse de sécurité et AIPD : deux regards sur le même système

L'article 35 du RGPD impose une analyse d'impact relative à la protection des données (AIPD) lorsqu'un traitement est susceptible d'engendrer un risque élevé pour les droits et libertés des personnes. Les lignes directrices européennes retiennent neuf critères, dont les données sensibles, la grande échelle, les personnes vulnérables, le croisement de données et l'usage innovant ; un traitement qui en réunit deux appelle en principe une AIPD. La CNIL a publié en 2018 une liste de types de traitements pour lesquels l'AIPD est requise, qui vise notamment les traitements de données de santé mis en œuvre par les établissements de santé pour la prise en charge des personnes ; il convient d'en vérifier la version en vigueur. Un DPI de psychiatrie coche sans discussion les critères des données sensibles et des personnes vulnérables.

L'AIPD n'est pas une analyse de sécurité rebaptisée. Elle examine d'abord la nécessité et la proportionnalité du traitement, finalités, minimisation, durées de conservation, droits des personnes, puis apprécie les risques du point de vue des personnes concernées, non de l'établissement : la méthode de la CNIL les ramène à trois événements, accès illégitime, modification non désirée et disparition des données.

| Aspect | Analyse de risques SSI | AIPD |
|---|---|---|
| Ce qu'on protège | Les missions et le patrimoine de l'établissement | Les droits et libertés des personnes |
| Déclencheur | SMSI, projet, homologation | Traitement susceptible d'un risque élevé |
| Contenu propre | Écosystème, scénarios d'attaque, socle | Nécessité, proportionnalité, droits des personnes |
| Qui conduit et valide | RSSI et propriétaires de risques, direction | Responsable de traitement, avis du DPO |
| Suite en cas de risque élevé | Traitement ou acceptation par la direction | Consultation préalable de la CNIL (art. 36) |

Les deux démarches partagent leurs matériaux sans se confondre. L'étude EBIOS RM de Mangot-Vulcin alimente le volet sécurité de l'AIPD du DPI : ER2 et ER3 correspondent à l'accès illégitime, ER4 à la modification non désirée, ER1 à la disparition temporaire. En retour, l'AIPD apporte des exigences que les ateliers ignoraient, comme la limitation des accès des partenaires médico-sociaux aux seules informations nécessaires. Le DPO participe aux ateliers 1 et 5 ; le RSSI relit la partie sécurité de l'AIPD, que l'outil PIA, logiciel libre publié par la CNIL, aide à structurer. Si le risque résiduel pour les personnes reste élevé malgré les mesures, l'article 36 impose de consulter la CNIL avant la mise en œuvre, cas rare mais à envisager pour les projets les plus innovants. Le cadre juridique de l'AIPD est détaillé au {{ch:cadre-juridique}}.

### Accepter le risque, homologuer le système

Traiter un risque ne le supprime pas, et quelqu'un doit dire que la part restante est supportable. L'ISO/IEC 27001 demande que les critères d'acceptation soient définis à l'avance et que les propriétaires des risques approuvent le plan de traitement et acceptent les risques résiduels. Une acceptation valable désigne un signataire ayant autorité sur l'activité, décrit le risque et les mesures, motive la décision, en fixe la durée et les conditions de réexamen. Le niveau du signataire dépend du niveau du risque : le propriétaire pour un risque modéré, le directeur pour un risque élevé, le directeur après avis du comité de sécurité pour un risque critique qu'aucune mesure ne peut réduire à court terme.

```text
Décision d'acceptation AR-2026-07 (exemple fictif)
Risque        R2 Rançongiciel par hameçonnage et VPN, résiduel G3 V2, élevé
Mesures       Second facteur VPN, EDR supervisé, sauvegarde hors ligne testée
Motif         Réduction supplémentaire disproportionnée à court terme ;
              exposition résiduelle liée à l'annuaire partagé du GHT
Conditions    Exercice de restauration semestriel ; revue si incident
Durée         Jusqu'au 30 juin 2027
Signataire    Directeur de l'établissement, après avis du comité de sécurité
```

L'homologation est l'acte par lequel une autorité, au vu d'un dossier de sécurité, décide qu'un système peut être mis ou maintenu en service avec les risques résiduels qu'elle accepte. Le référentiel général de sécurité (RGS) l'impose aux autorités administratives pour leurs téléservices, et l'ANSSI la recommande pour tout système sensible, dans un guide qui en décrit la démarche en neuf étapes. L'étendue exacte de l'obligation pour un établissement public de santé est à vérifier avec le juriste dans les textes en vigueur ; l'intérêt de la démarche, lui, ne fait guère débat.

Le dossier d'homologation rassemble l'analyse de risques, la stratégie de traitement, les résultats d'audits ou de tests d'intrusion, les procédures d'exploitation et la liste des risques résiduels. La commission d'homologation, qui réunit autour de l'autorité les responsables métier, le RSSI, le DSI et le DPO, propose l'une de trois décisions : l'homologation, pour une durée déterminée ; une homologation provisoire, de courte durée, assortie de conditions à lever ; ou le refus, qui interdit la mise en service. L'homologation est revue à son échéance et à chaque évolution significative du système ou de la menace. Son intérêt est double : la mise en service d'un système sensible est décidée par une autorité identifiée, en connaissance des risques, et non par défaut le jour du démarrage ; le dossier devient la référence de sécurité du système. L'insertion de l'homologation dans la conduite de projet est traitée au {{ch:domaines-connexes}}.

### Bilan

#### Erreurs fréquentes

- Commencer par l'inventaire exhaustif des actifs et s'y épuiser avant d'avoir identifié un seul scénario.
- Coter la gravité sans les soignants, et découvrir après un incident que la « gêne mineure » était une rupture de traitement.
- Confier toute l'étude à un consultant : le rapport sera propre, mais personne dans l'établissement n'en portera les conclusions.
- Retenir toutes les sources de risque par prudence, au point de diluer l'analyse dans des scénarios invraisemblables.
- Considérer qu'une mesure prévue ou installée réduit le risque avant que son efficacité ait été vérifiée.
- Trier le registre par score et laisser les risques rares et majeurs au bas de la liste.
- Confondre AIPD et analyse de sécurité, ou les conduire sans que le DPO et le RSSI se parlent.
- Laisser des risques élevés sans acceptation signée, ou accepter sans limite de durée.

#### Liste de contrôle

- [ ] La méthode, les échelles et les règles d'agrégation sont écrites et validées par la direction.
- [ ] Les soignants et responsables d'activité ont coté la gravité des événements redoutés.
- [ ] Les choix de sources de risque retenues et écartées sont argumentés et consignés.
- [ ] Les parties prenantes critiques de l'écosystème sont cotées et font l'objet de mesures.
- [ ] Chaque risque du registre a un propriétaire, une cotation résiduelle et une date de revue.
- [ ] Chaque risque élevé ou critique est relié à des mesures de la déclaration d'applicabilité.
- [ ] Les traitements sensibles disposent d'une AIPD cohérente avec l'analyse de sécurité.
- [ ] Les risques résiduels élevés sont acceptés par écrit, pour une durée limitée.
- [ ] Les systèmes sensibles sont homologués, et les échéances d'homologation suivies.

### En résumé

- Apprécier les risques justifie chaque mesure du SMSI ; la méthode compte moins que sa constance d'une année sur l'autre.
- Les approches par scénarios, comme EBIOS Risk Manager, produisent moins de lignes que les approches par actifs, mais mieux argumentées et plus lisibles pour la direction.
- Des échelles à quatre niveaux, fondées sur des critères observables et cotées en partie par les soignants, rendent les cotations comparables.
- Les cinq ateliers d'EBIOS RM conduisent des valeurs métier aux mesures, en passant par les sources de risque, l'écosystème et les modes opératoires.
- Le produit de la gravité par la vraisemblance est une convention ; une matrice explicite, une règle de plancher et une règle de départage corrigent ses défauts.
- Le registre des risques, sans données nominatives, relie chaque risque à un propriétaire, à des mesures et à une décision datée.
- L'AIPD protège les personnes, l'analyse de sécurité protège l'établissement ; elles partagent leurs matériaux sans se confondre.
- Accepter un risque résiduel et homologuer un système sont des décisions de direction, écrites, motivées et limitées dans le temps.
