## Données, indicateurs et pilotage

Un hôpital produit chaque jour des volumes considérables de données sans avoir jamais décidé de les produire, et il est tentant de croire qu'il suffit de les verser dans un entrepôt pour piloter. Ce chapitre défend la démarche inverse : partir d'une question de décision, définir l'indicateur qui y répond, remonter la chaîne de production jusqu'à la saisie, mesurer la qualité et protéger les personnes que les données décrivent. Il couvre les fiches d'indicateur et de donnée, la chaîne de production, la qualité, le rôle du DIM, les entrepôts de données de santé, la confidentialité des analyses — avec un calcul qui masque les petits effectifs —, les tableaux de bord et le pilotage du portefeuille. Un indicateur mal défini déplace les efforts vers ce qui se compte ; une statistique mal protégée peut révéler une hospitalisation aussi sûrement qu'un dossier ouvert.

### Une même donnée, deux usages

Le dossier patient informatisé (DPI), la gestion administrative du malade (GAM) ou l'agenda de consultation sont des systèmes opérationnels : ils servent la prise en charge d'une personne identifiée, à un instant donné. Les entrepôts et les tableaux de bord sont des systèmes de pilotage : ils agrègent, comparent et suivent dans le temps, au service de décisions d'organisation, de financement, de qualité ou de recherche. La même donnée change de nature en passant de l'un à l'autre, parce que sa finalité change ; or c'est la finalité qui fonde un traitement de données personnelles. Alimenter un tableau de bord à partir du dossier constitue donc un traitement distinct, avec sa finalité, sa base légale, ses destinataires et sa durée de conservation (voir {{ch:cadre-juridique}}). L'absence de nom dans un fichier ne le soustrait pas au RGPD.

Le rapport au temps diffère aussi : le système opérationnel se corrige en continu, le système de pilotage photographie un état à une date d'extraction. Les controverses de chiffres en conseil de pôle opposent rarement deux erreurs, bien plus souvent deux dates d'extraction ou deux définitions.

| Famille | Exemples | Source d'autorité | Contrôles de départ |
|---|---|---|---|
| Administrative | Identité, venues, rendez-vous | GAM, agendas | Doublons, dates, identifiants |
| Clinique | Prescriptions, résultats | DPI, SGL, RIS | Bon patient, complétude utile |
| Activité | Séjours, actes ambulatoires | PMSI, RIM-P (DIM) | Règles de codage, exhaustivité |
| Ressources | Effectifs, lits, plages | GRH, gestion des lits | Période, définition des absences |
| Technique | Disponibilité, incidents | Supervision, support | Horodatage, couverture |

Pour chaque donnée, un seul système fait foi et reçoit les corrections ; lorsque deux systèmes revendiquent la même donnée — les lits ouverts dans la gestion des lits et dans le planning soignant —, l'écart finit dans un indicateur.

### De la question de décision à l'indicateur

Un indicateur répond à une question que quelqu'un doit trancher. « Combien de personnes attendent plus de six semaines un premier rendez-vous en centre médico-psychologique (CMP), et faut-il redéployer une plage d'accueil ? » est une question de décision ; « suivre l'activité des CMP » n'en est pas une. Avant toute extraction, il faut écrire qui décide, quelle décision est en jeu, à quel rythme et à partir de quel seuil une action serait déclenchée. Sans décision identifiable, l'indicateur est décoratif : il coûte en maintenance, encombre les écrans et justifie des saisies dont personne ne fera usage.

#### La fiche d'indicateur

La fiche est le contrat entre ceux qui produisent le chiffre et ceux qui l'utilisent. Elle se rédige avant le tableau de bord, se valide avec les équipes mesurées et se versionne : toute modification de règle porte une date, faute de quoi les séries deviennent incomparables sans que personne ne s'en aperçoive. Elle est conservée avec le code de calcul, par exemple en YAML.

```yaml
indicateur: taux_rdv_non_honores_cmp
version: 3 (2026-09-01)
question: "Faut-il renforcer les rappels avant rendez-vous, et dans quels CMP ?"
decideur: chef de pôle de psychiatrie adulte
numerateur: rendez-vous individuels « non honoré, non excusé »
denominateur: rendez-vous honorés + non honorés (annulations exclues)
exclusions:
  - annulation par l'établissement ou par le patient avant la veille 12 h
  - activités de groupe (CATTP), suivies par un autre indicateur
periode: mois civil, extraction à M+10 jours
source: agenda du DPI, contrôle de cohérence avec le RIM-P
proprietaire: cadre supérieur de pôle
diffusion: {seuil_petits_effectifs: 11, destinataires: [bureau de pôle]}
limites: statut saisi a posteriori ; visites à domicile mal tracées
```

Chaque terme du taux cache un choix : une annulation la veille au soir, une téléconsultation échouée pour raison technique, une visite à domicile où la personne est absente. Selon les réponses, deux CMP qui vivent la même réalité affichent 8 % et 15 % ; la comparaison n'a de sens qu'entre structures appliquant la même version de la fiche.

#### Typologie des indicateurs

La distinction entre indicateurs de structure, de processus et de résultat, héritée des travaux sur la qualité des soins, protège de la confusion entre moyens et effets ; on y ajoute activité, efficience et expérience des patients. Les indicateurs de qualité et de sécurité des soins (IQSS) nationaux obéissent à des cahiers des charges précis et ne se recalculent pas librement depuis l'entrepôt local.

| Type | Question | Exemple | Piège fréquent |
|---|---|---|---|
| Structure | Avons-nous les moyens ? | ETP infirmiers par CMP | Confondre moyens et service |
| Processus | Faisons-nous ce qui est prévu ? | Délai de premier rendez-vous | Mesurer ce qui s'extrait |
| Résultat | Quel effet pour le patient ? | Réhospitalisation à 30 jours | Conclure à une causalité |
| Activité | Combien ? | File active, journées | Lire un volume comme une qualité |
| Efficience | À quel coût ? | Coût d'une journée | Périmètres différents |
| Expérience | Comment est-ce vécu ? | Réclamations, enquêtes | Faible taux de réponse |

> **ASTUCE** — Avant de publier un premier chiffre, recalculez l'indicateur à la main sur une vingtaine de dossiers tirés au hasard et relus avec un professionnel du service : la plupart des erreurs de définition apparaissent dès ce contrôle.

### La chaîne de production et ses responsables

Entre l'acte de soin et la décision du directoire, l'information traverse une dizaine d'étapes, et chacune peut introduire une erreur : saisie tardive, champ détourné de son usage, jointure mal construite, filtre oublié, graphique trompeur, interprétation hâtive.

```text
Question -> source d'autorité -> extraction autorisée -> transformation versionnée
-> contrôles de qualité -> calcul -> règles de diffusion -> visualisation
-> interprétation métier -> décision -> correction des données à la source
```

Trois principes rendent la chaîne maîtrisable. La provenance : chaque chiffre publié se relie à une version de règle, une date d'extraction et des sources. La reproductibilité : les transformations vivent dans des scripts ou des requêtes versionnés, jamais dans des manipulations de tableur que personne ne saura refaire le mois suivant. La légitimité des rapprochements : croiser agenda, PMSI et données RH crée un traitement nouveau, qui exige une finalité et des contrôles d'accès explicites.

| Étape | Réalise | Garant | Consultés |
|---|---|---|---|
| Définition | Contrôle de gestion, DIM | Décideur métier | Équipes, DPO |
| Saisie à la source | Professionnels | Chef de service, cadre | DSI (ergonomie) |
| Extraction, calcul | DSI, équipe data | Propriétaire de la donnée | DIM |
| Contrôles de qualité | Équipe data | Référent de donnée | Équipes |
| Diffusion | Contrôle de gestion | Direction | DPO (seuils) |

Le référent de donnée — le *data steward* des anglophones — est le maillon le plus souvent absent : il connaît le sens métier d'une donnée, arbitre les cas limites et porte les corrections auprès des équipes. Cadre, médecin du DIM, pharmacien ou responsable administratif selon la donnée, il n'exige pas un temps plein, mais il doit être nommé.

### Fiche de donnée et qualité

#### Décrire chaque donnée

Ce que la fiche d'indicateur fait pour un calcul, la fiche de donnée le fait pour chaque élément élémentaire : nom, définition en langage métier, type et unité, valeurs autorisées, système d'autorité, propriétaire, fréquence de mise à jour, contrôles appliqués, provenance, habilitations et durée de conservation. Pour le « mode de sortie » d'un séjour, par exemple, elle précise la liste des valeurs, qui la renseigne (médecin ou secrétariat), à quel moment, et comment elle se rapproche du codage PMSI. Rassemblées dans un dictionnaire de données ou un catalogue, ces fiches évitent qu'un même mot recouvre deux réalités et rendent visible la donnée sans propriétaire. Elles servent aussi à la sécurité : on ne peut fixer le niveau de confidentialité ni les droits d'accès d'une donnée que l'on n'a pas décrite.

#### Mesurer et corriger la qualité

La qualité d'une donnée est son aptitude à servir un usage donné : complète mais fausse, exacte à une date mais périmée, suffisante pour le soin mais pas pour la facturation. Les dimensions usuelles permettent de poser des contrôles précis plutôt que de déplorer une « mauvaise qualité » générale.

| Dimension | Contrôle type | Exemple hospitalier |
|---|---|---|
| Exactitude | Rapprochement avec une source | Date de sortie différente du courrier |
| Complétude | Taux de champs vides | Mode de sortie absent |
| Cohérence | Règles croisées | Sortie antérieure à l'entrée |
| Unicité | Recherche de doublons | Deux identités pour un patient |
| Actualité | Âge de la donnée | Lit affiché libre mais occupé |
| Validité | Listes de valeurs | Code diagnostic inexistant |

Chaque contrôle désigne qui traite l'écart et dans quel délai ; sinon il produit une liste d'erreurs que personne ne lit. La correction se fait dans le système d'autorité et non dans l'entrepôt, car corriger en aval crée deux vérités et prive les équipes du retour qui leur permettrait d'ajuster leur saisie. La qualité se suit par ses propres indicateurs : taux d'anomalies, délai de correction, part des séjours codés à M+1. Les doublons d'identité, qui faussent à la fois file active, délais et réhospitalisations, relèvent de l'identitovigilance (voir {{ch:identite-admissions}}). En santé mentale, l'activité ambulatoire — entretiens, visites à domicile, appels — est souvent saisie avec retard : mieux vaut des délais d'extraction réalistes et une saisie mobile ergonomique qu'une exigence d'exhaustivité immédiate.

### Le DIM, pivot de l'information médicale

Le département d'information médicale, placé sous la responsabilité d'un médecin, organise le recueil des données d'activité : PMSI en médecine, chirurgie et obstétrique, en soins médicaux et de réadaptation et en hospitalisation à domicile, et recueil d'information médicalisé en psychiatrie (RIM-P), qui couvre le temps complet, le temps partiel et l'ambulatoire. Transmises à l'ATIH selon les règles en vigueur, ces données fondent une part du financement et sont contrôlées par l'Assurance maladie. Les informations nominatives traitées par le DIM restent couvertes par le secret médical ; leur sortie vers d'autres services n'est jamais automatique.

Le DIM apporte au pilotage son expertise sur le codage, l'exhaustivité et les biais connus. Les données PMSI, consolidées avec retard, se prêtent mal au pilotage au jour le jour ; les données brutes du dossier, immédiates, n'ont pas la qualité d'un recueil contrôlé : un bon tableau de bord combine les deux et affiche la source de chaque chiffre. En psychiatrie, la réforme du financement engagée en 2022 a renforcé l'enjeu d'un recueil fiable ; ses modalités évoluent et se vérifient auprès du DIM.

> **NOTE** — Le DIM n'est pas un service d'extraction à la demande. Ses ressources sont rares et ses données sensibles : les demandes d'analyse passent par le circuit de priorisation des projets, avec une question, un demandeur et une finalité vérifiée.

### Entrepôts de données de santé : cadre et gouvernance

Un entrepôt de données de santé (EDS) rassemble sur une longue période des données du dossier, du PMSI, du laboratoire ou de la pharmacie pour les réutiliser en pilotage, en évaluation ou en recherche. Ce n'est ni une sauvegarde ni un système d'archivage (voir {{ch:archivage}}) : on n'y soigne personne. Sa valeur tient à la profondeur historique et aux croisements possibles ; son risque aussi, car il concentre l'histoire médicale de dizaines de milliers de personnes.

#### Le cadre juridique en bref

Un EDS traite des catégories particulières de données (article 9 du RGPD) et s'appuie sur une exception du texte, typiquement l'intérêt public dans le domaine de la santé ou la recherche. La CNIL a publié en 2021 un référentiel pour les entrepôts fondés sur l'intérêt public : un établissement qui s'y conforme est dispensé d'autorisation, faute de quoi l'autorisation de la CNIL est requise (version en vigueur à vérifier). Constituer l'entrepôt et mener une étude sont deux traitements distincts : l'étude relève de ses propres formalités, par exemple la conformité à une méthodologie de référence comme la MR-004 pour les recherches n'impliquant pas la personne humaine, ou une autorisation après avis du comité éthique et scientifique compétent. Information des patients, droit d'opposition et transparence sur les projets — souvent un portail public des études — font partie des conditions. L'espace européen des données de santé (règlement (UE) 2025/327) organise en outre l'utilisation secondaire à l'échelle de l'Union, avec une application étalée sur plusieurs années.

#### Gouvernance, architecture et coûts

La gouvernance d'un entrepôt se juge à sa capacité de dire non. Un comité scientifique et éthique examine chaque projet : intérêt, finalité, données strictement nécessaires, méthode. Le directeur, responsable de traitement, signe ; le DPO conseille et contrôle ; le RSSI fixe les exigences de sécurité ; le DIM éclaire les données ; les représentants des usagers gagnent à être associés. Les accès sont nominatifs, limités au projet et dans le temps, journalisés, et seuls des résultats agrégés vérifiés sortent de l'espace sécurisé de travail.

L'architecture type sépare une zone de collecte, identifiante, d'une zone d'analyse alimentée après pseudonymisation, la table de correspondance étant gardée par une équipe distincte. Un modèle commun comme OMOP, porté par la communauté ouverte OHDSI, facilite le partage des méthodes. Si un tiers héberge l'entrepôt, le régime HDS s'applique (voir {{ch:hebergement-hds-cloud}}). Le coût, surtout humain — ingénieurs de données, référents, juriste, temps du DIM —, atteint plusieurs centaines de milliers d'euros par an pour un entrepôt d'établissement (ordre de grandeur, à recaler sur devis). Pour un établissement moyen ou de santé mentale, rejoindre un entrepôt de GHT, régional ou universitaire est souvent plus réaliste.

### Protéger la confidentialité des analyses

#### Pseudonymiser n'est pas anonymiser

Une donnée pseudonymisée demeure personnelle tant qu'une réidentification reste possible par des moyens raisonnables, via la table de correspondance ou par croisement. L'anonymisation suppose l'impossibilité d'isoler un individu, de relier des enregistrements concernant la même personne et d'en déduire une information nouvelle : ce sont les trois critères retenus par les autorités européennes de protection des données. Dates précises, commune, âge exact, diagnostic rare ou profession sont des quasi-identifiants : aucun ne désigne seul une personne, leur combinaison le fait souvent. Le texte libre est le cas le plus difficile, car il cite proches, lieux et employeurs.

#### Petits effectifs et recoupements

Une statistique agrégée peut révéler une personne : « un patient de 15 ans hospitalisé sans consentement, domicilié dans telle commune, en mars » est identifié par tous ceux qui le connaissent. Les règles de diffusion fixent donc un seuil sous lequel un effectif n'est pas publié ; les seuils pratiqués se situent couramment entre 5 et 11, et le choix se fait avec le DPO selon la sensibilité et le public. Si le total d'une ligne est publié, une cellule masquée se déduit par soustraction, d'où le masquage secondaire ; deux publications sur des périmètres voisins créent le même risque par différence.

| Technique | Principe | Limite |
|---|---|---|
| Masquage primaire | Ne pas publier sous le seuil | Insuffisant si totaux publiés |
| Masquage secondaire | Masquer une autre cellule | Perte d'information |
| Regroupement | Classes d'âge, trimestres | Lisibilité réduite |
| Arrondi, bruit | Perturber les valeurs | Totaux incohérents |
| Contrôle de sortie | Revue humaine avant diffusion | Coût, délai |

La santé mentale cumule les facteurs de risque : petites structures, mesures rares comme les soins sur décision du représentant de l'État, mineurs ; un territoire insulaire, où chacun se connaît, accentue l'effet. Un chef de pôle peut voir des effectifs fins pour organiser son activité, mais un tableau présenté au conseil de surveillance respecte les seuils.

#### Exemple : un taux qui protège les petits effectifs

Le code suivant, limité à la bibliothèque standard, calcule le taux de rendez-vous non honorés par CMP selon la fiche ci-dessus, puis applique les règles de diffusion. Le premier bloc compte numérateurs et dénominateurs.

```python
from collections import Counter
from dataclasses import dataclass

SEUIL = 11  # à fixer avec le DPO : aucun effectif publié entre 1 et 10


@dataclass(frozen=True)
class RendezVous:
    cmp: str
    statut: str  # "honore", "non_honore" ou "annule"


def compter(rdvs: list[RendezVous]) -> dict[str, tuple[int, int]]:
    """Numérateur et dénominateur par CMP, selon la fiche d'indicateur."""
    eligibles = Counter(r.cmp for r in rdvs if r.statut != "annule")
    absents = Counter(r.cmp for r in rdvs if r.statut == "non_honore")
    return {cmp: (absents[cmp], n) for cmp, n in eligibles.items()}
```

Le second bloc masque les cellules sous le seuil, ajoute un masquage secondaire lorsqu'une seule ligne est masquée alors que le total est publié, et formate avec la virgule décimale.

```python
def a_masquer(num: int, den: int) -> bool:
    return 0 < num < SEUIL or den < SEUIL


def formater(num: int, den: int) -> str:
    taux = f"{100 * num / den:.1f}".replace(".", ",")
    return f"{num}/{den} ({taux} %)"


def publier(comptes: dict[str, tuple[int, int]]) -> dict[str, str]:
    masques = {c for c, (n, d) in comptes.items() if a_masquer(n, d)}
    if len(masques) == 1 and len(comptes) > 1:
        # Masquage secondaire : sinon, total moins les autres lignes = cellule.
        autres = {c: v for c, v in comptes.items() if c not in masques}
        masques.add(min(autres, key=lambda c: autres[c][1]))
    lignes = {
        c: "masqué (< seuil)" if c in masques else formater(n, d)
        for c, (n, d) in sorted(comptes.items())
    }
    total_n = sum(n for n, _ in comptes.values())
    total_d = sum(d for _, d in comptes.values())
    lignes["Total"] = formater(total_n, total_d)
    return lignes
```

Un jeu fictif vérifie le comportement.

```python
VOLUMES = {  # non honorés, honorés, annulés (données fictives)
    "CMP Nord": (18, 160, 12),
    "CMP Ouest": (25, 210, 9),
    "CMP Sud": (4, 35, 3),
}

rdvs: list[RendezVous] = []
for cmp, (absents, honores, annules) in VOLUMES.items():
    rdvs += [RendezVous(cmp, "non_honore")] * absents
    rdvs += [RendezVous(cmp, "honore")] * honores
    rdvs += [RendezVous(cmp, "annule")] * annules

for cmp, valeur in publier(compter(rdvs)).items():
    print(f"{cmp:<10} {valeur}")
```

```text
CMP Nord   masqué (< seuil)
CMP Ouest  25/235 (10,6 %)
CMP Sud    masqué (< seuil)
Total      47/452 (10,4 %)
```

Le CMP Sud est masqué parce que ses quatre absences sont sous le seuil ; le CMP Nord l'est par masquage secondaire, sans quoi le total moins la ligne du CMP Ouest révélerait le CMP Sud. Seul leur cumul, 22 sur 217, reste déductible, et il dépasse le seuil. Une version de production traiterait aussi les tableaux à double entrée, où le masquage secondaire porte sur lignes et colonnes.

#### Environnements, accès et exports

L'accès aux données d'analyse s'attribue au besoin d'en connaître et se revoit périodiquement (voir {{ch:iam}}). Développement et recette utilisent des données fictives ou dûment protégées, jamais une copie brute de la production sur un serveur moins surveillé. Les exports individuels restent l'exception, tracés et limités dans le temps : le tableur nominatif posé sur le bureau d'un poste partagé demeure l'une des fuites les plus banales. Les accès aux espaces d'analyse se journalisent comme les accès aux dossiers (voir {{ch:traces-journalisation}}).

> **ATTENTION** — « Sans nom » ne signifie pas « anonyme ». Une extraction qui conserve date de naissance, commune et dates de séjour permet souvent de retrouver une personne en quelques minutes : traitez-la comme une donnée de santé identifiante.

### Tableaux de bord et pilotage de portefeuille

#### Trois niveaux de tableau de bord

Un tableau de bord se conçoit pour un destinataire, un rythme et un type de décision. Mélanger sur le même écran les lits disponibles à 14 h et l'avancement du schéma directeur produit un outil que personne n'utilise vraiment.

| Niveau | Destinataire | Rythme | Exemples |
|---|---|---|---|
| Stratégique | Directoire, conseil | Trimestriel | File active, délais d'accès |
| Tactique | Bureau de pôle | Mensuel | Occupation, délais CMP |
| Opérationnel | Unité, gestion des lits | Quotidien | Lits libres, attente aux urgences |
| Service numérique | Comité SI | Mensuel | Disponibilité, flux en erreur |

Quelques règles évitent la plupart des déceptions : cinq à dix indicateurs par tableau, des tendances plutôt que des valeurs isolées, la distribution plutôt que la seule moyenne pour les délais, la date d'extraction, la version de la fiche et les limites connues visibles à côté du chiffre.

#### De l'indicateur à l'amélioration

Un indicateur déclenche une question, pas une conclusion. Si le taux d'absence augmente, il faut examiner définitions, mode de contact, saisonnalité et pratiques de saisie avant d'attribuer une cause. Dès qu'un indicateur devient un objectif assorti d'enjeux, les comportements s'adaptent à la mesure : un délai de premier rendez-vous s'améliore parce qu'un bref entretien d'accueil est désormais compté comme tel. La parade consiste à suivre des indicateurs qui se surveillent mutuellement et à écouter les équipes mesurées.

Un service numérique se mesure avec la même rigueur. Disponible 99 % du temps sur 30 jours, il cumule environ 7 h 12 min d'indisponibilité si la mesure couvre toutes les heures ; le chiffre ne dit rien de la répartition des coupures, ni de leur effet à 3 h ou pendant la visite du matin. On y ajoute incidents perçus, délais de rétablissement, flux en erreur et recours au mode dégradé (voir {{ch:achats-exploitation}}).

#### Piloter le portefeuille de projets

Le portefeuille applique au SI la discipline de l'indicateur. Chaque projet a une fiche : objectif, sponsor, bénéfices mesurables, coût complet, risques, dépendances, échéance, critères d'arrêt. Le comité compare les demandes à la capacité réelle des équipes ; un projet réglementaire urgent peut en déplacer un autre si la décision est explicite. Une revue des bénéfices quelques mois après la mise en service vérifie que l'indicateur visé a bougé, et conduit parfois à retirer une fonction ou une extraction inutilisée : chaque flux supprimé est aussi une surface d'exposition en moins.

### Cas fictif : le délai d'accès aux CMP

**Scénario fictif — Mangot-Vulcin.** La direction veut présenter au conseil de surveillance le délai d'accès aux CMP adultes. Une première extraction de l'agenda affiche un délai moyen de 21 jours entre demande et premier rendez-vous ; les équipes contestent aussitôt ce chiffre, éloigné de ce qu'elles vivent au téléphone. La cheffe de projet suspend la diffusion et réunit un cadre par CMP, un médecin du DIM, une secrétaire médicale et le contrôle de gestion. Trois problèmes apparaissent. Dans un CMP, la demande n'est saisie qu'au moment où un rendez-vous est proposé, les demandes en attente restant sur un cahier : le délai y est invisible. Le « premier rendez-vous » mélange évaluation infirmière téléphonique et première consultation médicale. Enfin, la moyenne masque une distribution étalée : la plupart des personnes sont vues en moins de deux semaines, une minorité attend plus de trois mois.

Le groupe réécrit la fiche : date de demande saisie dès le premier contact, deux délais distincts, médiane et part des attentes de plus de six semaines, extraction à M+10 jours. Le DPO valide seuil de 11, regroupement des mineurs et absence de ventilation par commune. Trois mois plus tard, la part d'attente longue est nettement plus élevée dans un CMP privé de médecin depuis plusieurs semaines ; le bureau de pôle redéploie une demi-journée de consultation et organise un rappel des personnes en attente. Effet durable : parce que l'indicateur est discuté chaque mois, la saisie des demandes s'est améliorée partout, et le cahier a disparu sans consigne.

### Erreurs fréquentes et liste de contrôle

- **Le tableau de bord avant la question** — Visualiser ce qui est disponible, puis chercher à qui cela pourrait servir.
- **La moyenne seule** — Résumer un délai par une moyenne qui masque précisément les attentes longues.
- **La comparaison sans définition commune** — Classer des services qui n'appliquent pas la même version de la fiche.
- **La correction dans l'entrepôt** — Rectifier en aval, créer deux vérités et priver les équipes de retour.
- **« Sans nom, donc anonyme »** — Diffuser extractions pseudonymisées et petits effectifs comme s'ils étaient sans risque.
- **L'indicateur devenu cible** — Attacher des enjeux forts à un chiffre unique, qui s'améliore sans que la réalité change.

Avant de publier un indicateur :

- [ ] La question, le décideur et le seuil d'action sont écrits.
- [ ] La fiche est versionnée, validée par les équipes mesurées et accessible depuis le tableau de bord.
- [ ] La source d'autorité, la date d'extraction et le degré de consolidation sont affichés.
- [ ] Le calcul a été vérifié à la main sur un échantillon de dossiers.
- [ ] Finalité, base légale, destinataires et règles de diffusion ont été validés avec le DPO.
- [ ] Les limites connues accompagnent le chiffre, et une date de revue est fixée.

### En résumé

- Passer du soin au pilotage change la finalité : c'est un traitement distinct, avec base légale, destinataires et durée.
- Un indicateur répond à une question de décision ; sa fiche versionnée fixe numérateur, dénominateur, exclusions, période, source et règles de diffusion.
- La chaîne de production exige provenance, reproductibilité et un responsable par étape, à commencer par le référent de donnée.
- Chaque donnée se décrit dans une fiche ; sa qualité se contrôle par dimensions et se corrige à la source.
- Le DIM apporte l'expertise du PMSI et du RIM-P ; ses données restent couvertes par le secret médical.
- Un entrepôt de données de santé repose sur le cadre de la CNIL, une gouvernance capable de refuser et des sorties agrégées contrôlées.
- Pseudonymiser n'est pas anonymiser ; les petits effectifs se protègent par seuil, masquage secondaire et regroupement.
- Un tableau de bord sert un destinataire et un rythme, montre distributions et limites, et ses indicateurs se retirent lorsqu'ils ne servent plus.
