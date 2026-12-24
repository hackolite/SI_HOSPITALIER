## Financer le SIH et raisonner en coût complet

Un projet numérique hospitalier est presque toujours présenté avec son prix d'achat, rarement avec son coût. Le devis de l'éditeur, la subvention obtenue et la ligne d'investissement votée ne disent rien des cinq années de maintenance, du temps des équipes internes, des formations à renouveler, des liens réseau à redonder ni du coût de sortie le jour où il faudra changer de solution. Ce chapitre donne au lecteur les repères nécessaires pour raisonner en coût complet dans le cadre budgétaire d'un établissement public de santé (EPS). Il présente la structure de ce budget en restant général, situe la part du SI dans les dépenses hospitalières, détaille les postes du coût complet, décrit les financements nationaux et territoriaux et leurs logiques d'attribution, examine la mutualisation au sein d'un groupement hospitalier de territoire (GHT), propose une manière de rendre compte de la valeur non financière et termine par deux calculs fictifs outillés de petits programmes Python : un coût complet sur cinq ans, puis un retour sur investissement. Les coûts propres aux projets de sécurité sont approfondis au {{ch:aspects-financiers-securite}}.

### Le cadre budgétaire d'un établissement public de santé

#### Un budget en deux sections

Depuis la réforme liée à la tarification à l'activité, le budget d'un EPS prend la forme d'un état des prévisions de recettes et de dépenses (EPRD), régi par l'instruction budgétaire et comptable M21. L'EPRD comprend un compte de résultat prévisionnel principal, consacré à l'activité de soins financée par l'assurance maladie, et des comptes de résultat prévisionnels annexes pour les activités qui relèvent d'autres financements (hébergement de personnes âgées, écoles paramédicales, par exemple). Il distingue deux sections. La section d'exploitation retrace les charges et les produits de l'année ; la section d'investissement, présentée dans le tableau de financement, retrace les acquisitions d'immobilisations et leurs ressources : capacité d'autofinancement, emprunts, subventions. Un plan global de financement pluriannuel projette l'ensemble sur plusieurs années et sert de base au dialogue avec l'agence régionale de santé (ARS), qui approuve l'EPRD.

Les charges d'exploitation se répartissent schématiquement en quatre titres : les charges de personnel (titre 1), les charges à caractère médical (titre 2), les charges à caractère hôtelier et général (titre 3), enfin les amortissements, provisions, charges financières et exceptionnelles (titre 4). Le personnel représente de l'ordre des deux tiers des charges d'un établissement, ce qui laisse peu de marge aux autres postes. Les règles d'imputation précises relèvent de la nomenclature comptable en vigueur et du dialogue entre l'ordonnateur et le comptable public ; le tableau suivant n'en donne qu'une lecture simplifiée, suffisante pour raisonner.

| Dépense du SI | Section | Imputation schématique | Point d'attention |
|---|---|---|---|
| Matériel, licences perpétuelles | Investissement | Immobilisation puis amortissement (titre 4) | Durée d'amortissement |
| Paramétrage, développement immobilisable | Investissement | Immobilisation incorporelle | À valider avec le comptable |
| Maintenance et support | Exploitation | Titre 3 | Révision annuelle des prix |
| Abonnement SaaS, hébergement externalisé | Exploitation | Titre 3 | Pèse sur le résultat de l'année |
| Télécommunications | Exploitation | Titre 3 | Redondance, liens inter-sites |
| Personnel de la DSI | Exploitation | Titre 1 | Absent des fiches projet |
| Formation des utilisateurs | Exploitation | Plan de formation ou projet | Temps de remplacement |

#### Pourquoi la frontière entre investissement et exploitation compte

La distinction n'est pas une subtilité comptable. Une licence perpétuelle s'immobilise et s'amortit sur plusieurs exercices ; elle peut être financée par une subvention d'investissement ou un emprunt, et son coût annuel se lisse. Un abonnement en mode SaaS est une charge d'exploitation de l'année, qui pèse directement sur le résultat et ne peut en principe pas être couverte par une aide à l'investissement. Pour un établissement en déficit, dont les marges d'exploitation sont la contrainte la plus serrée, le passage au SaaS transforme une dépense finançable en une dépense difficile à absorber, même si le coût complet est comparable. Inversement, un établissement qui achète des licences grâce à une subvention découvre ensuite une maintenance annuelle que personne n'a inscrite au budget d'exploitation. Toute décision d'architecture doit donc être accompagnée de sa traduction budgétaire, section par section et année par année.

> **NOTE** — En règle générale, un EPS ne récupère pas la TVA sur les achats liés à son activité de soins. Les comparaisons d'offres et les calculs de coût complet se font donc toutes taxes comprises ; raisonner hors taxes, comme le font les fournisseurs, revient à oublier un sixième de la dépense réelle au taux normal de 20 %.

### Combien un hôpital consacre-t-il à son SI ?

La part du budget d'exploitation consacrée au système d'information dans les hôpitaux français est couramment estimée autour de 1,5 à 2 %, sensiblement moins que dans d'autres pays comparables. Quant à la sécurité, il est souvent recommandé de lui consacrer de 5 à 10 % du budget du SI. Ces chiffres sont des ordres de grandeur et doivent être maniés avec prudence, car leur périmètre varie d'une étude à l'autre : inclut-on le personnel de la DSI, les amortissements, les logiciels biomédicaux, la téléphonie, l'impression, les coûts mutualisés refacturés par l'établissement support du GHT ? Les publications nationales de type atlas des SIH, établies à partir des données déclarées par les établissements, fournissent des repères utiles, sous réserve de vérifier la définition des indicateurs.

Plutôt qu'un ratio unique, un établissement gagne à suivre un petit ensemble d'indicateurs, calculés chaque année selon la même méthode. Le tableau suivant les applique au Centre hospitalier des Alizés (CHA), établissement fictif de 650 lits ; les valeurs sont inventées pour l'exemple.

| Indicateur | Formule | Valeur fictive au CHA | Commentaire |
|---|---|---|---|
| Part du SI dans les charges | Dépenses SI / charges d'exploitation | 1,8 % | 5,6 M€ sur 310 M€ |
| Part du personnel dans le SI | Personnel DSI / dépenses SI | 40 % | Inclut l'astreinte |
| Part de la sécurité | Dépenses sécurité / dépenses SI | 6 % | Temps interne compris |
| Dépense SI par lit | Dépenses SI / lits installés | ≈ 8 600 € | Ignore l'ambulatoire |
| Part du fonctionnement courant | Coûts récurrents / dépenses SI | 75 % | Marge projet réduite |

Le dernier indicateur est souvent le plus éclairant. Lorsque les trois quarts du budget servent à faire fonctionner l'existant, chaque nouveau projet qui ajoute du récurrent sans en retirer réduit mécaniquement la capacité future de l'établissement à investir. C'est l'argument le plus solide en faveur du décommissionnement des applications redondantes et du raisonnement en coût complet.

### Le coût complet, poste par poste

Le coût complet, ou coût total de possession (*total cost of ownership*), additionne toutes les dépenses liées à une solution sur sa durée de vie, quelle que soit leur nature et quel que soit le budget qui les porte. La notion, popularisée à la fin des années 1980 par les cabinets d'analyse du marché informatique, a une vertu principale : elle oblige à rendre visibles les coûts qui ne figurent pas sur le devis.

#### Ce qui figure sur le devis

Le devis d'un éditeur comprend les licences ou l'abonnement, les prestations d'installation et de paramétrage, parfois le matériel et une première année de maintenance. Pour un logiciel acquis en licence perpétuelle, la maintenance annuelle représente couramment de l'ordre de 15 à 20 % du prix des licences, révisée chaque année selon un indice prévu au marché ; sur cinq ans, elle égale ou dépasse le prix d'achat. Pour un abonnement, la redevance inclut en principe maintenance et hébergement, mais pas toujours les environnements de test, la réversibilité, les volumes supplémentaires ou les modules activés ultérieurement.

#### Ce qui n'y figure pas

Les postes absents du devis sont souvent plus lourds que ceux qui y figurent. L'hébergement sur site mobilise serveurs, stockage, sauvegarde, plan de reprise, énergie et climatisation. Les interfaces avec l'identité, les mouvements, la facturation ou le dossier patient exigent des développements, des licences de connecteurs et une surveillance permanente. Le personnel interne de la DSI administre, met à jour, gère les habilitations et assure le support. Le temps des équipes métier est le grand oublié : paramétrage, recette, formation, référents. La sécurité ajoute audits, durcissement, comptes à privilèges et supervision ; les évolutions réglementaires imposent des montées de version non choisies.

La formation illustre l'ampleur de ces coûts cachés. Former 1 200 utilisateurs à raison de trois heures chacun représente 3 600 heures, soit plus de deux équivalents temps plein annuels sur la base d'environ 1 600 heures travaillées par an. À un coût horaire chargé de l'ordre de 35 € pour un soignant, ordre de grandeur à recaler sur les données de l'établissement, cela dépasse 120 k€, sans compter le remplacement des agents formés pendant leur absence du service.

#### Ce qui arrive à la fin

Le coût de sortie est presque toujours ignoré au moment de l'achat. Il comprend l'extraction et la conversion des données, la reprise dans la nouvelle solution, une période de double fonctionnement, le maintien en consultation de l'historique pendant la durée légale de conservation des dossiers, l'archivage et le décommissionnement. Les clauses de réversibilité, détaillées au {{ch:achats-exploitation}}, en fixent une partie ; le reste doit être provisionné.

| Poste | Exemples | Ordre de grandeur indicatif | Piège fréquent |
|---|---|---|---|
| Licences ou abonnement | Licences, redevance annuelle | Devis | Modules et volumes oubliés |
| Maintenance | Correctifs, support éditeur | 15 à 20 % des licences par an | Indexation non anticipée |
| Infrastructure | Serveurs, stockage, PRA | Selon architecture | Renouvellement à 5 ans |
| Interfaces | Connecteurs, flux, supervision | Plusieurs k€ par flux | Maintenance des flux |
| Personnel DSI | Administration, support | 55 à 75 k€ chargés par ETP | Absent des fiches projet |
| Temps métier | Paramétrage, recette, référents | Heures × coût chargé | Prélevé sur le soin |
| Formation | Initiale et nouveaux arrivants | 2 à 4 h par utilisateur | Rotation des équipes |
| Sécurité | Audit, durcissement, supervision | Part du budget SI | Ajoutée après coup |
| Sortie | Extraction, archivage, double run | Plusieurs mois de redevance | Jamais provisionnée |

Tous ces montants sont des ordres de grandeur indicatifs, à recaler sur devis et sur les données de l'établissement.

### Les financements nationaux et territoriaux

#### Trois logiques d'attribution

Les financements extérieurs du numérique hospitalier relèvent de trois logiques, qui n'appellent pas la même préparation. L'appel à projets ou à candidatures sélectionne des dossiers et verse une subvention, en général pour un investissement : la qualité du dossier et le respect du calendrier priment. Le financement à l'usage, ou à l'atteinte de cibles, verse les fonds après que l'établissement a démontré des indicateurs : il impose de préfinancer les travaux, de mesurer selon une méthode contrôlable et de conserver les preuves. Les crédits de droit commun et la contractualisation avec l'ARS — aides à l'investissement, fonds d'intervention régional, crédits du fonds pour la modernisation et l'investissement en santé (FMIS), qui a succédé à l'ancien fonds de modernisation des établissements — financent des opérations négociées ; leurs modalités évoluent d'une année à l'autre et sont à vérifier dans les instructions en vigueur.

#### Ségur du numérique et programme CaRE

Le Ségur du numérique en santé, lancé en 2021 avec une enveloppe de l'ordre de 2 Md€ pour le numérique, a combiné deux mécanismes. Les éditeurs ont été financés pour livrer des versions conformes à des exigences nationales (alimentation du DMP, messagerie sécurisée de santé, INS, Pro Santé Connect) ; les établissements ont été financés à l'usage, sur des cibles mesurées. Le programme CaRE (Cybersécurité accélération et Résilience des Établissements), lancé fin 2023 pour 2023-2027, avec une enveloppe annoncée de l'ordre de 750 M€ à vérifier, finance la cybersécurité selon une logique de prérequis et de cibles : exercices de crise, sauvegardes, résilience. Dans les deux cas, le financement couvre une partie de l'effort initial ; les coûts récurrents créés — maintenance des nouvelles versions, supervision, exercices annuels, renouvellement des supports de sauvegarde — restent à la charge de l'établissement.

#### Fonds européens et spécificités ultramarines

Les établissements des régions ultrapériphériques, dont la Martinique, peuvent mobiliser dans certains cas les fonds européens de développement régional, selon les programmes opérationnels en vigueur et les priorités fixées par l'autorité de gestion, à identifier auprès de la collectivité compétente. Ces fonds exigent un cofinancement, une justification détaillée des dépenses, des délais d'instruction parfois longs et une piste d'audit sans faille. Les surcoûts propres à l'insularité — fret, délais d'approvisionnement, déplacements des prestataires, redondance des liaisons par câbles sous-marins — sont partiellement pris en compte dans les tarifs hospitaliers des départements d'outre-mer par un coefficient géographique, mais ils doivent figurer explicitement dans tout calcul de coût complet.

| Source | Mode d'attribution | Ce qu'elle finance | Vigilance |
|---|---|---|---|
| Ségur, volet établissements | À l'usage, sur cibles | Usages DMP, messagerie, INS | Préfinancement, preuves |
| CaRE | Prérequis et cibles | Sécurité, résilience, exercices | Calendrier à vérifier |
| Aides ARS, FMIS | Dossier, contractualisation | Surtout l'investissement | Aucun récurrent |
| Fonds européens | Appel à projets | Investissement territorial | Cofinancement, audit |
| Autofinancement, emprunt | Décision de l'établissement | Tout investissement | Capacité d'autofinancement |

> **ATTENTION** — Une subvention finance un investissement, presque jamais le fonctionnement qu'il engendre. Avant d'accepter un financement, inscrivez au plan pluriannuel et dans la trajectoire du schéma directeur ({{ch:trajectoire-schema-directeur}}) le récurrent qu'il crée : un projet subventionné à 80 % peut coûter davantage sur cinq ans qu'un projet autofinancé mais sobre en exploitation.

### Mutualiser à l'échelle du GHT

Les textes de 2016 relatifs aux GHT confient à l'établissement support la stratégie, l'optimisation et la gestion commune d'un système d'information convergent pour le compte des établissements parties. Le groupement n'ayant pas la personnalité morale, les dépenses mutualisées sont portées par l'établissement support puis réparties entre les établissements selon des clés définies dans la convention ou ses avenants ; les modalités comptables précises sont à vérifier avec la direction des finances et le comptable. La mutualisation produit des gains réels : un seul marché négocié pour plusieurs établissements, une infrastructure et un plan de reprise communs, des compétences rares partagées (architecte, RSSI, expert de l'interopérabilité), une astreinte organisée à plusieurs. Elle a aussi des coûts, souvent sous-estimés : projets de convergence, harmonisation des pratiques et des référentiels, liaisons inter-sites redondées, temps de gouvernance, perte de proximité pour les petits sites.

Le choix de la clé de répartition est un sujet politique autant que technique, car il détermine qui paie pour qui. Une clé simple et stable vaut mieux qu'une clé fine mais contestée chaque année.

| Clé de répartition | Adaptée à | Biais possible |
|---|---|---|
| Lits et places | Infrastructures communes | Pénalise l'hospitalisation complète |
| Nombre d'utilisateurs ou de comptes | Annuaire, messagerie, poste de travail | Comptes inactifs à épurer |
| Volume d'activité | DPI, facturation, laboratoire | Activités hétérogènes |
| Charges d'exploitation | Fonctions transversales | Peu lié à l'usage réel |
| Forfait plus part variable | Services mixtes | Complexité de calcul |

**Scénario fictif.** Dans le GHT fictif des Alizés, le centre de supervision de la sécurité, mutualisé, coûte 420 k€ par an. Une répartition aux lits ferait supporter l'essentiel du coût au CHA et une part marginale à l'établissement de santé mentale, alors que ses nombreux sites extrahospitaliers multiplient les équipements à surveiller. Le comité stratégique retient un forfait identique par établissement couvrant les coûts fixes (40 % du total), complété par une part proportionnelle au nombre d'équipements supervisés. La clé est révisée tous les trois ans, pas chaque année, pour donner de la visibilité à chacun. La convergence et la gouvernance de la sécurité à l'échelle du groupement sont traitées au {{ch:ght}}.

### Rendre compte de la valeur, y compris non financière

Le retour sur investissement financier est rarement la bonne mesure d'un projet de SIH. Peu de projets produisent des économies budgétaires certaines ; beaucoup produisent une valeur réelle qui ne se lit pas dans le compte de résultat. Les méthodes d'analyse de la valeur utilisées par l'État pour ses projets numériques combinent d'ailleurs rentabilité, bénéfices pour les usagers et les agents, réduction des risques et nécessité réglementaire. Un dossier de décision hospitalier gagne à distinguer cinq types de valeur, chacun avec un indicateur mesuré avant et après le projet ; ce sont eux qui alimentent la grille de priorisation décrite au {{ch:gouvernance-moa-moe}}.

| Type de valeur | Exemple d'indicateur | Monétisable ? |
|---|---|---|
| Sécurité des patients | Erreurs d'identité ou de médicament évitées | Rarement |
| Qualité et continuité | Délai de transmission de la lettre de liaison | Non |
| Temps des professionnels | Minutes de double saisie évitées par jour | Partiellement |
| Conformité | Obligation satisfaite, sanction évitée | Indirectement |
| Risque réduit | Perte annuelle attendue en baisse | Par hypothèse |

Deux règles évitent les dossiers trompeurs. La première : un temps libéré n'est pas une économie. Gagner dix minutes par infirmier et par jour libère du temps de soin, ce qui est précieux, mais ne réduit les dépenses que si l'établissement décide de supprimer des postes, décision qu'aucun dossier de projet ne devrait présupposer. La seconde : le risque évité se chiffre par hypothèse et doit être présenté comme tel. En notant $E = p \times I$ la perte annuelle attendue, produit d'une probabilité annuelle par un impact, une mesure qui ramènerait la probabilité d'une paralysie majeure de 4 % à 2 % pour un impact estimé à 10 M€ réduirait la perte attendue de 200 k€ par an. Ce calcul ordonne les priorités ; il ne prouve rien, car ni la probabilité ni l'impact ne sont connus avec précision. Il est plus honnête de présenter une fourchette et les hypothèses qui la fondent.

### Un coût complet fictif sur cinq ans

**Scénario fictif.** Le GHT fictif des Alizés doit remplacer le système de gestion de laboratoire (SGL) commun, installé au CHA. Deux options sont comparées. Dans la première, l'établissement acquiert des licences perpétuelles et héberge la solution dans sa salle informatique, avec réplication vers une seconde salle. Dans la seconde, il souscrit un abonnement en SaaS auprès d'un éditeur qui s'appuie sur un hébergeur certifié HDS situé hors de l'île, ce qui impose de redonder les liens réseau et de prévoir un mode dégradé local pour les urgences. Les montants, en milliers d'euros TTC, sont fictifs et arrondis ; la maintenance représente 18 % des 150 k€ de licences, et le personnel DSI est valorisé à 65 k€ chargés par ETP.

| Poste (k€ TTC) | Sur site, ponctuel | Sur site, par an | SaaS, ponctuel | SaaS, par an |
|---|---|---|---|---|
| Licences ou mise en service | 210 | — | 90 | — |
| Maintenance ou abonnement | — | 27 | — | 98 |
| Infrastructure sur site et PRA | 85 | 12 | — | — |
| Liens réseau redondés | — | — | 15 | 18 |
| Mode dégradé local | — | — | 15 | 3 |
| Interfaces | 50 | 8 | 50 | 8 |
| Personnel DSI | 30 | 52 | 30 | 26 |
| Temps des équipes du laboratoire | 40 | 6 | 40 | 6 |
| Formation | 25 | 5 | 25 | 5 |
| Sécurité | 10 | 6 | 8 | 4 |
| Réversibilité, en fin de période | 45 | — | 35 | — |
| Total | 495 | 116 | 308 | 168 |

En euros constants, le coût complet sur cinq ans s'élève à 1 075 k€ pour l'option sur site et à 1 148 k€ pour l'option SaaS. Ce calcul ignore deux effets : la révision annuelle des prix et la valeur du temps, une dépense de l'année 5 pesant moins qu'une dépense immédiate. Le programme suivant les intègre : les coûts récurrents suivent un indice de révision de 2,5 % par an, et les flux sont actualisés à 4 %, taux retenu ici par hypothèse. Pour une évaluation publique, le taux de référence publié par France Stratégie ou, à défaut, le coût d'emprunt de l'établissement sont à vérifier dans leur version en vigueur.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Poste:
    """Ligne de coût en euros TTC, aux conditions économiques de l'année 1."""

    nom: str
    ponctuel: float  # dépense de projet, engagée en année 1
    annuel: float  # dépense récurrente, de l'année 1 à la dernière année
    sortie: float = 0.0  # réversibilité et décommissionnement, dernière année


def flux(poste: Poste, annees: int, revision: float) -> list[float]:
    """Flux annuels en euros courants ; les montants suivent l'indice de révision."""
    montants = [poste.annuel * (1 + revision) ** n for n in range(annees)]
    montants[0] += poste.ponctuel
    montants[-1] += poste.sortie * (1 + revision) ** (annees - 1)
    return montants


def cout_complet(
    postes: list[Poste],
    annees: int = 5,
    taux: float = 0.04,
    revision: float = 0.025,
) -> tuple[float, float]:
    """Retourne le coût complet cumulé et le coût complet actualisé.

    L'année 1 n'est pas actualisée ; l'année n l'est par (1 + taux) ** (n - 1).
    """
    cumule = actualise = 0.0
    for poste in postes:
        for n, montant in enumerate(flux(poste, annees, revision)):
            cumule += montant
            actualise += montant / (1 + taux) ** n
    return cumule, actualise
```

Les deux options se décrivent ensuite comme de simples listes de postes, ce qui permet de versionner les hypothèses avec le dossier de décision et de les discuter avec la direction des finances.

```python
SUR_SITE = [
    Poste("Licences perpétuelles et paramétrage", ponctuel=210_000, annuel=0),
    Poste("Maintenance éditeur", ponctuel=0, annuel=27_000),
    Poste("Serveurs, stockage, sauvegarde, PRA", ponctuel=85_000, annuel=12_000),
    Poste("Interfaces", ponctuel=50_000, annuel=8_000),
    Poste("Personnel DSI", ponctuel=30_000, annuel=52_000),
    Poste("Temps des équipes du laboratoire", ponctuel=40_000, annuel=6_000),
    Poste("Formation", ponctuel=25_000, annuel=5_000),
    Poste("Sécurité", ponctuel=10_000, annuel=6_000),
    Poste("Réversibilité", ponctuel=0, annuel=0, sortie=45_000),
]
SAAS = [
    Poste("Mise en service et paramétrage", ponctuel=90_000, annuel=0),
    Poste("Abonnement, hébergement HDS inclus", ponctuel=0, annuel=98_000),
    Poste("Liens réseau redondés", ponctuel=15_000, annuel=18_000),
    Poste("Mode dégradé local", ponctuel=15_000, annuel=3_000),
    Poste("Interfaces", ponctuel=50_000, annuel=8_000),
    Poste("Personnel DSI", ponctuel=30_000, annuel=26_000),
    Poste("Temps des équipes du laboratoire", ponctuel=40_000, annuel=6_000),
    Poste("Formation", ponctuel=25_000, annuel=5_000),
    Poste("Sécurité", ponctuel=8_000, annuel=4_000),
    Poste("Réversibilité", ponctuel=0, annuel=0, sortie=35_000),
]


def euros(montant: float) -> str:
    return f"{montant:,.0f} €".replace(",", " ")


if __name__ == "__main__":
    print(f"{'Option':<10}{'Durée':<8}{'Cumulé':>14}{'Actualisé à 4 %':>18}")
    for nom, option in (("Sur site", SUR_SITE), ("SaaS", SAAS)):
        for annees in (5, 7):
            cumule, actualise = cout_complet(option, annees=annees)
            duree = f"{annees} ans"
            print(f"{nom:<10}{duree:<8}{euros(cumule):>14}{euros(actualise):>18}")
```

L'exécution produit le résultat suivant.

```text
Option    Durée           Cumulé   Actualisé à 4 %
Sur site  5 ans      1 109 406 €       1 055 968 €
Sur site  7 ans      1 377 688 €       1 268 941 €
SaaS      5 ans      1 194 697 €       1 122 140 €
SaaS      7 ans      1 581 558 €       1 431 399 €
```

Sur cinq ans, l'option sur site est moins coûteuse d'environ 66 k€ en valeur actualisée, soit 6 %. Cet écart est inférieur à l'incertitude des estimations à ce stade du projet, souvent de 15 à 30 % : une remise de 15 % sur l'abonnement suffirait à le combler. Sur sept ans, l'écart se creuse en faveur de l'option sur site, mais le programme n'intègre pas le renouvellement des serveurs, à prévoir vers la sixième année, qui en réduit une bonne partie. Le calcul ne tranche donc pas ; il déplace la décision vers les critères non financiers. L'option SaaS réduit la dépendance à des compétences rares et transfère l'hébergement certifié à un tiers, mais elle rend le laboratoire dépendant de la connectivité de l'île et impose une réversibilité négociée avec soin. L'option sur site garde la maîtrise en cas de coupure des câbles, au prix d'un plan de reprise à entretenir dans un environnement exposé aux cyclones et aux séismes. Les critères de choix d'un hébergeur sont détaillés au {{ch:hebergement-hds-cloud}}.

> **ASTUCE** — Présentez toujours le coût complet en trois scénarios (bas, central, haut) et faites varier d'un facteur raisonnable les deux hypothèses les plus incertaines, souvent le temps interne et la redevance après la période initiale. Une décision qui s'inverse dans le scénario haut mérite d'être réexaminée avant signature.

### Du coût complet au retour sur investissement

Le coût complet chiffre les dépenses d'un projet ; le retour sur investissement (ROI, pour *return on investment*) compare le gain net obtenu à ces dépenses. Appliqué à un dossier patient ou à un plan de continuité, il peut inciter à promettre des économies de personnel que personne n'a décidées. Il est surtout utile lorsque les gains se traduisent par des flux financiers réels — dépenses évitées, recettes sécurisées — et non seulement par du temps libéré ou un risque réduit. On calcule alors trois grandeurs sur le même horizon : le ROI simple, rapport entre le gain net cumulé et les coûts cumulés ; la valeur actuelle nette (VAN), somme des flux nets actualisés ; le délai de retour, temps nécessaire pour que les économies nettes d'exploitation couvrent l'investissement initial.

**Scénario fictif.** Le CHA adresse chaque année par la poste quelque 60 000 lettres de liaison et comptes rendus aux médecins de ville. La dépense évitable par envoi — affranchissement, impression, mise sous pli facturée à l'unité — est estimée à 1,20 €, soit au maximum 72 k€ par an, hypothèse à recaler sur les factures réelles. Le projet consiste à transmettre ces documents par la messagerie sécurisée de santé (MSSanté, voir {{ch:interoperabilite}}) : 90 k€ de mise en œuvre (interface avec le DPI, paramétrage, formation des secrétariats) et 25 k€ par an d'exploitation. L'adoption se mesure ici par la part des envois postaux effectivement supprimés : un document envoyé à la fois par voie électronique et par courrier ne fait rien économiser. Le programme compare trois hypothèses sur cinq ans, en euros constants, à 4 %, année 1 non actualisée. Pour le délai de retour simple, on suppose l'investissement engagé au départ et les économies nettes réparties régulièrement dans l'année.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Projet:
    investissement: float
    exploitation: float  # coût annuel
    gain_maximal: float  # dépenses évitables par an
    annees: int = 5


def indicateurs(
    projet: Projet, adoption: float, taux: float = 0.04
) -> tuple[float, float, float | None]:
    """VAN en euros, ROI simple et délai de retour sur l'horizon étudié."""
    if not 0 <= adoption <= 1:
        raise ValueError("Le taux d'adoption doit être compris entre 0 et 1.")
    gains = projet.gain_maximal * adoption
    economie = gains - projet.exploitation
    couts = projet.investissement + projet.exploitation * projet.annees
    roi = (gains * projet.annees - couts) / couts
    flux_actualises = (economie / (1 + taux) ** n for n in range(projet.annees))
    van = sum(flux_actualises) - projet.investissement
    retour = None
    if economie > 0 and economie * projet.annees >= projet.investissement:
        retour = projet.investissement / economie
    return van, roi, retour


COURRIERS = Projet(
    investissement=90_000, exploitation=25_000, gain_maximal=60_000 * 1.20
)

if __name__ == "__main__":
    print(f"{'Adoption':<10}{'VAN à 4 %':>12}{'ROI':>8}{'Retour':>12}")
    for adoption in (1.0, 0.8, 0.6):
        van, roi, retour = indicateurs(COURRIERS, adoption)
        if retour is None:
            delai = "non atteint"
        else:
            delai = f"{retour:.1f} an".replace(".", ",") + ("s" if retour >= 2 else "")
        taux = f"{100 * adoption:.0f} %"
        montant = f"{van:,.0f} €".replace(",", " ")
        rendement = f"{100 * roi:.1f} %".replace(".", ",")
        print(f"{taux:<10}{montant:>12}{rendement:>8}{delai:>12}")
```

L'exécution produit le résultat suivant.

```text
Adoption     VAN à 4 %     ROI      Retour
100 %        127 605 €  67,4 %      1,9 an
80 %          60 935 €  34,0 %     2,8 ans
60 %          -5 736 €   0,5 %     4,9 ans
```

À 60 % d'adoption, les économies brutes atteignent 216 k€ en cinq ans pour 215 k€ de dépenses. Le ROI simple est à peine positif et la VAN négative : les économies tardives ne compensent pas, en valeur actualisée, la dépense initiale. À 80 %, la VAN dépasse 60 k€. La décision porte donc aussi sur la conduite du changement : recenser les adresses sécurisées des correspondants, relancer les cabinets et organiser l'arrêt du double envoi. L'indicateur à suivre est la part des courriers postaux évités, non le nombre de messages émis.

Trois règles complètent celles posées plus haut sur la valeur non financière. La première : ne compter que des flux réels. Un temps libéré, une perte attendue réduite ou une sanction évitée se présentent à côté du calcul, jamais dedans. La deuxième : faire varier les hypothèses dont dépend le signe du résultat — ici l'adoption, ailleurs le volume, la date de mise en service ou le prix après la période initiale — et montrer le scénario défavorable. La troisième : distinguer le financement du rendement. Une aide nationale ou régionale réduit la dépense de l'établissement, mais ne rend pas utile un projet qui ne l'est pas ; le dossier présente la VAN avec et sans aide, pour que la décision ne repose pas sur la seule opportunité d'un guichet.

> **NOTE** — Pour un projet hospitalier, un ROI positif n'est ni nécessaire ni suffisant. Un plan de continuité, une gestion des identités ou une sauvegarde isolée n'en ont pas et restent prioritaires ; une dématérialisation mal adoptée peut en afficher un sur le papier sans jamais le réaliser. Le ROI éclaire une catégorie de décisions, il ne hiérarchise pas le portefeuille, qui relève de la grille décrite au {{ch:gouvernance-moa-moe}}.

### Erreurs fréquentes

- **Le devis pris pour le coût** — comparer des offres sur le seul prix d'acquisition favorise systématiquement les solutions dont le récurrent est élevé et les coûts de sortie cachés.
- **Le temps interne oublié** — ni le personnel de la DSI ni le temps des soignants n'apparaissent dans la fiche projet ; le projet est alors sous-évalué de 30 à 50 %, ordre de grandeur fréquemment constaté.
- **La subvention qui crée une charge** — un financement d'investissement accepté sans inscrire le fonctionnement qu'il engendre dans le plan pluriannuel.
- **Les économies de personnel promises** — un dossier qui justifie un projet par des suppressions de postes que personne n'a décidées perd toute crédibilité dès la première revue des bénéfices.
- **Le hors taxes** — oublier que l'établissement supporte en général la TVA fausse les comparaisons et les enveloppes.
- **La sortie jamais provisionnée** — la réversibilité est découverte au renouvellement du marché, quand l'établissement n'a plus de levier de négociation.
- **Le retour sur investissement calculé à pleine adoption** — un dossier de dématérialisation qui suppose que tous les utilisateurs et correspondants basculent dès le premier jour surestime les gains ; le signe du résultat dépend souvent du taux d'adoption, qu'il faut faire varier.
- **Le ratio comparé sans périmètre** — rapprocher la part du SI de deux établissements qui n'y incluent pas les mêmes dépenses conduit à des conclusions infondées.

Avant tout passage en comité, le dossier financier d'un projet peut être vérifié à l'aide de la liste suivante.

- [ ] Coût complet sur cinq ans au moins, TTC, en trois scénarios
- [ ] Ventilation par section budgétaire et par année
- [ ] Personnel de la DSI et temps métier valorisés
- [ ] Coûts de sécurité, de réversibilité et d'archivage inclus
- [ ] Récurrent créé par les financements extérieurs inscrit au plan pluriannuel
- [ ] Clé de répartition validée si le projet est mutualisé
- [ ] Valeur non financière décrite avec des indicateurs mesurés avant le projet
- [ ] ROI et VAN limités aux gains financiers réels, présentés pour plusieurs taux d'adoption, avec et sans aide extérieure
- [ ] Hypothèses datées, sourcées et signées par leur auteur

### En résumé

- Le budget d'un EPS distingue exploitation et investissement ; une licence s'amortit et peut être subventionnée, un abonnement SaaS pèse chaque année sur le résultat. Toute option d'architecture doit être traduite en sections et en années.
- La part du SI dans le budget d'exploitation des hôpitaux français est couramment estimée autour de 1,5 à 2 %, et l'on recommande souvent d'en consacrer 5 à 10 % à la sécurité ; ces ordres de grandeur n'ont de sens qu'avec un périmètre défini.
- Le coût complet additionne devis, infrastructure, interfaces, personnel interne, temps métier, formation, sécurité et sortie ; les postes absents du devis sont souvent les plus lourds.
- Les financements nationaux obéissent à trois logiques — appel à projets, financement à l'usage, contractualisation — et couvrent l'effort initial plutôt que le récurrent qu'ils créent.
- La mutualisation au sein du GHT apporte des gains d'échelle et des compétences partagées, à condition d'adopter une clé de répartition simple, stable et acceptée.
- La valeur d'un projet de SIH est surtout non financière : elle se mesure par des indicateurs avant et après, sans confondre temps libéré et économie, ni risque évité et certitude.
- Un calcul de coût complet actualisé, outillé et versionné, éclaire la décision sans la trancher lorsque les écarts restent inférieurs à l'incertitude des estimations.
- Le retour sur investissement ne s'applique qu'aux projets dont les gains sont des flux financiers réels ; il se calcule avec les conventions du coût complet et se présente selon plusieurs hypothèses d'adoption, dont dépend souvent son signe.
