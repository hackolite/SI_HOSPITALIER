## Exemple de métriques pour le calcul des risques

Cette annexe fournit un jeu complet de métriques prêt à adapter : échelles de gravité et de vraisemblance pensées pour un établissement de santé, matrice de criticité, règles de décision, règles d'agrégation, exemples calculés et petit programme de calcul. Elle donne un support concret à la démarche décrite au {{ch:appreciation-risques}} et reprend le vocabulaire posé au {{ch:dicp-risque}}. Les seuils sont calibrés pour le Centre hospitalier des Alizés (CHA), établissement MCO fictif de 650 lits, et pour le GHT fictif des Alizés ; ils doivent être recalés avec la direction, les représentants médicaux et soignants, le DPO et la direction financière avant tout usage réel. Une échelle ne vaut que si tous ceux qui l'emploient la lisent de la même manière : le travail de calibrage collectif compte davantage que les chiffres proposés ici.

### Principes de construction

Une métrique de risque utile répond à une seule question : quels scénarios faut-il traiter en premier, et qui doit accepter ceux que l'on ne traite pas ? Pour y parvenir, les échelles retenues suivent cinq principes. Elles comptent quatre niveaux, nombre pair qui interdit le refuge confortable dans la valeur médiane. Chaque niveau est défini par des critères observables (une durée, un nombre de personnes, un effet clinique, un montant) plutôt que par des adjectifs que chacun interprète à sa façon. La gravité est évaluée séparément sur plusieurs dimensions, puis agrégée selon une règle explicite. La vraisemblance porte sur un scénario précis, c'est-à-dire une source de risque, un chemin d'attaque ou de défaillance et un événement redouté, et non sur une menace générique comme « les rançongiciels ». Enfin, les mêmes échelles s'appliquent à toutes les directions et à tous les établissements du GHT, faute de quoi aucune consolidation n'a de sens.

Ces principes rejoignent l'usage courant des méthodes d'appréciation des risques, notamment EBIOS Risk Manager, dont le guide propose lui aussi des échelles à quatre niveaux, et les exigences d'appréciation des risques de l'ISO/IEC 27001 (voir {{ch:corpus-normatif}}). Les libellés et les seuils ci-dessous sont propres à cet ouvrage.

> **NOTE** — La dimension « sécurité des patients » prime sur toutes les autres. Deux scénarios de même score sont départagés d'abord par la gravité, puis par l'atteinte aux patients : c'est la traduction opérationnelle de la hiérarchie des besoins présentée au {{ch:dicp-risque}}.

### Échelle de gravité

La gravité mesure l'ampleur des conséquences si le scénario se réalise, en supposant les mesures existantes. Elle s'apprécie sur six dimensions : sécurité des patients, continuité des soins et de l'activité, données personnelles et droits des personnes, finances, conformité juridique, confiance et image. La continuité est exprimée par ses effets (mode dégradé, déprogrammation, transfert) plutôt que par une durée unique, car quatre heures d'arrêt n'ont pas le même poids aux urgences et au service des archives ; les durées propres à chaque application figurent dans la cartographie catégorisée (voir {{ch:cartographie-applicative}}).

| Niveau | Sécurité des patients | Continuité des soins | Données et droits |
|---|---|---|---|
| G1 Mineure | Aucun effet sur la prise en charge | Gêne locale, contournement simple | Donnée peu sensible, sans diffusion |
| G2 Sérieuse | Retard ou gêne sans conséquence clinique | Mode dégradé maîtrisé, moins de 24 h | Exposition interne limitée à quelques dossiers |
| G3 Grave | Erreur ou perte de chance réversible | Déprogrammations, transferts ponctuels | Données de santé de nombreux patients exposées |
| G4 Majeure | Dommage grave possible, décès | Activité critique arrêtée, plan blanc | Divulgation publique massive ou très sensible |

| Niveau | Finances (indicatif) | Conformité | Confiance et image |
|---|---|---|---|
| G1 Mineure | Moins de 50 k€ | Écart interne sans suite | Aucune visibilité externe |
| G2 Sérieuse | 50 à 500 k€ | Observation ou réserve d'une autorité | Plaintes isolées, écho local |
| G3 Grave | 0,5 à 5 M€ | Mise en demeure, contentieux | Presse régionale, défiance des usagers |
| G4 Majeure | Plus de 5 M€ | Sanction lourde, poursuites pénales | Écho national, défiance durable |

Les seuils financiers sont des ordres de grandeur pour un établissement de la taille du CHA, à recaler sur son budget : pour un établissement de santé mentale de taille moyenne, on les divise couramment par trois ou quatre. Ils incluent les coûts directs (reconstruction, prestataires, heures supplémentaires, matériel de remplacement) et les pertes de recettes liées à l'activité déprogrammée, mais pas des amendes théoriques dont la probabilité n'est pas étayée. Pour la dimension « données et droits », certaines informations sont très sensibles par nature : santé mentale, soins sans consentement, addictions, infection par le VIH, mineurs, victimes de violences. L'exposition d'un seul dossier de ce type concernant une personne connue du public peut justifier un niveau G3, voire G4.

> **ATTENTION** — Ne jamais moyenner les dimensions. Un scénario coté G3 pour les données, G1 pour les finances et G1 pour la continuité a une gravité G3 ; la moyenne (environ 1,7) ferait disparaître exactement ce que l'analyse devait révéler.

### Échelle de vraisemblance

La vraisemblance combine la fréquence observée, l'exposition de l'actif, la capacité et la motivation des sources de risque, et l'état des mesures en place. Les données statistiques fiables sont rares en santé : on s'appuie sur l'historique d'incidents de l'établissement, sur l'observatoire des signalements publié par l'ANS et le CERT Santé, sur la veille (voir {{ch:mutualisation-veille}}) et sur le raisonnement par sources de risque, plutôt que sur des probabilités chiffrées qui donneraient une fausse impression de précision.

| Niveau | Repère qualitatif | Repère de fréquence |
|---|---|---|
| V1 Improbable | Moyens importants requis, jamais observé dans le secteur | Moins d'une fois en dix ans |
| V2 Possible | Observé dans le secteur, mesures partielles en place | Une fois en trois à dix ans |
| V3 Probable | Fréquent dans le secteur, ou déjà survenu ici | Une fois par an à une fois en trois ans |
| V4 Quasi certaine | Menace active, vulnérabilité connue et exploitée | Plusieurs fois par an |

Pour choisir un niveau, conserver la justification et les incertitudes. Si deux interruptions de liaison ont été observées en un an, noter leur durée, leur cause et les effets des mesures prises depuis. Un changement d'opérateur peut rendre la série passée moins représentative ; l'absence d'événement enregistré peut aussi indiquer que l'historique est incomplet. Distinguer enfin le signal et la conséquence : recevoir un message d'hameçonnage n'implique pas qu'un compte soit compromis. C'est la vraisemblance du scénario retenu, avec les protections en place, qu'il faut coter.

### Matrice de criticité et règles de décision

Le niveau de risque se calcule par le produit $R = G \times V$, compris entre 1 et 16. Quatre classes en découlent : faible de 1 à 2, modéré de 3 à 4, élevé de 6 à 8, critique de 9 à 16. Une règle de plancher complète le calcul : tout scénario de gravité G4 est classé au moins « élevé », quelle que soit sa vraisemblance. Sans elle, une panne improbable mais capable d'arrêter tout l'hôpital serait rangée avec les désagréments mineurs et fréquents.

| Gravité | V1 | V2 | V3 | V4 |
|---|---|---|---|---|
| G4 Majeure | 4, élevé (plancher) | 8, élevé | 12, critique | 16, critique |
| G3 Grave | 3, modéré | 6, élevé | 9, critique | 12, critique |
| G2 Sérieuse | 2, faible | 4, modéré | 6, élevé | 8, élevé |
| G1 Mineure | 1, faible | 2, faible | 3, modéré | 4, modéré |

Chaque classe déclenche une décision type, un délai et un niveau d'acceptation. L'acceptation d'un risque résiduel est écrite, datée, motivée et limitée dans le temps, en général à douze mois ; elle relève du propriétaire du risque, c'est-à-dire du responsable de l'activité exposée, et non du RSSI, qui instruit et conseille (voir {{ch:rssi-organisation}}).

| Niveau | Traitement attendu | Acceptation du résiduel | Suivi |
|---|---|---|---|
| Critique | Mesures immédiates, plan sous un mois | Directeur, après avis du comité de sécurité | Mensuel, rapport au directoire |
| Élevé | Plan de traitement sous six mois | Directeur ou délégataire désigné | Trimestriel en comité de sécurité |
| Modéré | Inscription au plan annuel | Propriétaire du risque | Revue annuelle du registre |
| Faible | Aucun traitement obligatoire | Propriétaire du risque | Revue annuelle du registre |

### Règles d'agrégation

#### Agréger les dimensions d'un scénario

La gravité d'un scénario est le maximum des gravités cotées sur les six dimensions. La vraisemblance est celle du chemin le plus plausible : si un même événement redouté peut résulter d'une erreur interne cotée V2 et d'une attaque externe cotée V3, on retient V3, et l'on documente les deux chemins, car ils n'appellent pas les mêmes mesures.

#### Tenir compte des mesures

Le risque résiduel se recalcule après mesures, selon des règles fixées à l'avance pour éviter l'optimisme. Une mesure ne compte que si elle est déployée sur tout le périmètre du scénario et si son efficacité a été vérifiée : une sauvegarde jamais restaurée n'abaisse rien.

| Type de mesure | Effet admis | Condition |
|---|---|---|
| Prévention (MFA, correctifs, filtrage) | V réduite d'un niveau | Déployée sur tout le périmètre |
| Préventions multiples et indépendantes | V réduite de deux niveaux au plus | Vérifiées par audit ou test |
| Détection et réponse supervisées | V ou G réduite d'un niveau, pas les deux | Supervision effective 24 h/24 |
| Limitation (sauvegarde hors ligne, mode dégradé) | G réduite d'un niveau | Restauration ou exercice réussi dans l'année |
| Transfert (assurance, contrat) | Aucun effet sur G et V | Traité dans le volet financier |

L'assurance cyber mérite une mention particulière : elle compense une partie des pertes financières, mais ne réduit ni l'atteinte aux patients, ni l'indisponibilité, ni la divulgation. Elle peut abaisser la seule dimension financière, jamais la gravité d'ensemble si une autre dimension la porte (voir {{ch:aspects-financiers-securite}}).

#### Consolider plusieurs risques

Les scores ne s'additionnent pas : dix risques faibles ne font pas un risque critique, et un risque critique ne se dilue pas dans une moyenne. Pour un actif, une activité ou un établissement, on présente le niveau maximal et la répartition des risques par classe. Pour suivre une tendance dans le temps, un indice d'exposition pondéré (8 par risque critique, 4 par élevé, 2 par modéré, 1 par faible) peut figurer au tableau de bord (voir {{ch:tableau-de-bord-securite}}), à condition de ne jamais servir à comparer deux établissements dont les registres n'ont pas la même granularité. À l'échelle du GHT, l'établissement support consolide les registres établis avec les mêmes échelles, normalise les seuils financiers selon la taille de chaque membre et présente au comité de sécurité de groupement les risques élevés et critiques de chacun.

### Exemples calculés

**Scénario fictif.** Le comité de sécurité du CHA examine cinq scénarios issus de son registre. Les cotations brutes supposent les mesures existantes au moment de l'analyse ; les cotations résiduelles intègrent les mesures retenues, selon les règles d'agrégation précédentes.

| Scénario | Brut | Mesures retenues | Résiduel |
|---|---|---|---|
| R1 Rançongiciel sur les serveurs du CHA | G4 × V3 = 12, critique | MFA, EDR supervisé, sauvegarde immuable testée | G3 × V2 = 6, élevé |
| R2 Consultation illégitime d'un dossier sensible | G3 × V3 = 9, critique | Alertes sur dossiers sensibles, contrôles a posteriori | G3 × V2 = 6, élevé |
| R3 Coupure de la liaison vers l'hébergeur | G3 × V2 = 6, élevé | Second lien sur un autre câble, mode dégradé local | G2 × V2 = 4, modéré |
| R4 Panne de climatisation de la salle principale | G4 × V1 = 4, élevé (plancher) | Seconde salle, bascule exercée | G3 × V1 = 3, modéré |
| R5 Hameçonnage d'un compte administratif | G2 × V4 = 8, élevé | MFA et filtrage vérifiés par campagne | G2 × V2 = 4, modéré |

Le scénario R1 reste élevé malgré des mesures solides : la sauvegarde testée ramène la gravité de G4 à G3 parce que la reprise des applications critiques se compte en jours et non en semaines, mais l'activité subira tout de même des déprogrammations. Le directeur accepte ce résiduel par écrit, assorti d'un exercice de crise annuel (voir {{ch:incidents-crise}}).

**Scénario fictif — Mangot-Vulcin.** Le scénario R2 concerne l'établissement de santé mentale du GHT : un agent consulte par curiosité le dossier d'une personnalité locale hospitalisée. Les alertes et les contrôles a posteriori réduisent la vraisemblance, car ils dissuadent et permettent de sanctionner, mais ne réduisent pas la gravité : la divulgation, si elle a lieu, est irréversible. Le risque reste élevé, ce qui oriente vers des mesures complémentaires de prévention, comme la restriction des accès hors de l'équipe de soins et le bris de glace tracé (voir {{ch:iam}}).

Le scénario R3 illustre la contrainte insulaire : la liaison vers un hébergeur situé hors de l'île dépend des câbles sous-marins ; un second lien empruntant un autre câble, complété par un mode dégradé local, abaisse la gravité. Le scénario R4 montre l'utilité de la règle de plancher : sans elle, la perte de la salle principale serait classée au niveau d'un désagrément mineur.

### Calcul automatisé

Un tableur suffit pour un registre de quelques dizaines de risques. Un script rend toutefois les règles explicites, testables et identiques d'une année sur l'autre ; il peut s'appliquer à l'export du registre. Le premier bloc code les règles de l'annexe : gravité égale au maximum des dimensions, produit, seuils et plancher.

```python
from dataclasses import dataclass

SEUILS = ((9, "critique"), (6, "élevé"), (3, "modéré"), (1, "faible"))


@dataclass(frozen=True)
class Cotation:
    vraisemblance: int
    gravites: dict[str, int]

    @property
    def gravite(self) -> int:
        return max(self.gravites.values())

    @property
    def score(self) -> int:
        return self.gravite * self.vraisemblance

    @property
    def niveau(self) -> str:
        if self.gravite == 4 and self.score < 6:
            return "élevé"
        return next(nom for seuil, nom in SEUILS if self.score >= seuil)


def cotation(vraisemblance: int, **gravites: int) -> Cotation:
    return Cotation(vraisemblance, gravites)
```

Le second bloc décrit les cinq scénarios, puis les trie par score résiduel, gravité résiduelle et atteinte aux patients, conformément à la règle de départage.

```python
REGISTRE = [
    (
        "R1 Rançongiciel",
        cotation(3, patients=4, continuite=4, donnees=3),
        cotation(2, patients=3, continuite=3, donnees=3),
    ),
    (
        "R2 Consultation illégitime",
        cotation(3, donnees=3, image=3),
        cotation(2, donnees=3, image=3),
    ),
    (
        "R3 Coupure de liaison",
        cotation(2, patients=2, continuite=3),
        cotation(2, patients=2, continuite=2),
    ),
    (
        "R4 Climatisation",
        cotation(1, continuite=4, finances=3),
        cotation(1, continuite=3, finances=2),
    ),
    (
        "R5 Hameçonnage",
        cotation(4, donnees=2, finances=1),
        cotation(2, donnees=2, finances=1),
    ),
]


def priorite(risque: tuple[str, Cotation, Cotation]) -> tuple[int, int, int]:
    residuel = risque[2]
    return residuel.score, residuel.gravite, residuel.gravites.get("patients", 0)


for nom, brut, residuel in sorted(REGISTRE, key=priorite, reverse=True):
    print(
        f"{nom:<27} brut {brut.score:>2} {brut.niveau:<9}"
        f"résiduel {residuel.score:>2} {residuel.niveau}"
    )
```

L'exécution produit le classement suivant. R1 précède R2 à score égal parce qu'il atteint les patients ; R3 précède R5 pour la même raison.

```text
R1 Rançongiciel             brut 12 critique résiduel  6 élevé
R2 Consultation illégitime  brut  9 critique résiduel  6 élevé
R3 Coupure de liaison       brut  6 élevé    résiduel  4 modéré
R5 Hameçonnage              brut  8 élevé    résiduel  4 modéré
R4 Climatisation            brut  4 élevé    résiduel  3 modéré
```

### Limites et bon usage

Les échelles sont ordinales : multiplier des rangs est une convention commode, pas une mesure. Un score de 12 n'est pas « trois fois plus risqué » qu'un score de 4, et deux scores identiques peuvent recouvrir des situations de nature très différente, comme G4 × V1 et G1 × V4 ; c'est pourquoi la règle de plancher et la règle de départage sont indispensables. Plusieurs biais guettent les cotations : l'ancrage sur la première valeur proposée en atelier, l'optimisme sur l'efficacité des mesures existantes, la surestimation d'un scénario récemment médiatisé et la sous-estimation de ce qui n'est jamais arrivé localement. Le meilleur antidote consiste à conserver cinq ou six scénarios d'ancrage, cotés collectivement et relus à chaque campagne, qui servent d'étalons aux suivants.

Pour quelques risques majeurs dont les conséquences financières sont documentées, une approche quantitative (simulation de Monte-Carlo, méthode Open FAIR de l'Open Group) peut compléter la matrice et éclairer un arbitrage budgétaire. Elle demande des données et des compétences que peu d'établissements possèdent, et ne se justifie pas pour l'ensemble du registre. Dans tous les cas, la matrice est un outil de délibération : elle structure la discussion, elle ne décide pas à la place du propriétaire du risque ni du directeur.

- [ ] Les échelles ont été validées par la direction, la représentation médicale et soignante, le DPO et la direction financière.
- [ ] Les seuils financiers ont été recalés sur le budget de l'établissement.
- [ ] Les scénarios d'ancrage sont documentés et relus à chaque campagne.
- [ ] Les règles de plancher, de départage et de prise en compte des mesures sont écrites.
- [ ] Chaque acceptation de risque résiduel est signée, datée, motivée et limitée dans le temps.
- [ ] Les échelles sont réexaminées chaque année et après tout incident majeur.
