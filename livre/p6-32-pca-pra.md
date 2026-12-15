## Plans de continuité et de reprise d'activité

Un hôpital ne ferme pas. Il peut perdre son dossier patient, son réseau ou sa salle informatique, mais il doit continuer d'accueillir, de soigner et de tracer, de jour comme de nuit. La continuité d'activité prépare ce moment : elle traduit les tolérances des activités de soins en objectifs mesurables, les confronte à l'architecture réelle — bâti, énergie, réseaux, socle, fournisseurs — et organise le travail des équipes privées de leur outil. Ce chapitre suit cette chaîne du bilan d'impact aux modes dégradés, avec trois cas fictifs et les contraintes propres à un territoire insulaire.

### Enjeux, cadrage et démarche

Avant de dessiner une architecture, il faut savoir contre quoi l'on se protège, sur quel périmètre et avec quelle gouvernance.

#### De la panne au sinistre généralisé

Longtemps, la continuité du SI hospitalier s'est pensée contre des événements physiques et localisés : incendie de salle, dégât des eaux, panne de stockage. La réponse consistait à doubler équipements et salles, et à rédiger un plan de reprise centré sur la restauration de serveurs, en supposant que le reste du système servirait de base de repli.

Les attaques par rançongiciel contre des établissements français — Dax et Villefranche-sur-Saône en février 2021, le Centre hospitalier Sud Francilien en août 2022, Versailles en décembre 2022, Armentières puis Cannes en 2024 — ont imposé un autre scénario de référence. Un attaquant qui contrôle l'annuaire atteint simultanément les deux salles, les répliques et parfois les sauvegardes en ligne. L'établissement ne bascule pas : il reconstruit, et le fonctionnement dégradé se compte en semaines. Le PCA traite donc deux familles : les sinistres physiques, auxquels répond la bascule, et les compromissions, auxquelles répond la reconstruction.

La dépendance a elle aussi changé. Un établissement MCO ne sait plus admettre, prescrire, dispenser ou lire une image sans son SI, et les professionnels recrutés depuis une décennie n'ont jamais travaillé sur dossier papier. La perte du SI est un risque pour les patients, que la certification de la HAS examine à travers la gestion des situations dégradées. La désignation des GHT comme opérateurs de services essentiels au titre de NIS 1, puis la directive NIS 2, dont la transposition française est à vérifier dans la version en vigueur, en font une exigence de sécurité ; le programme CaRE a placé exercices de crise, sauvegardes et capacité de reprise au cœur de ses objectifs, et la norme ISO 22301:2019 fournit le cadre d'un système de management de la continuité.

La confusion la plus répandue consiste à appeler « PCA » ce qui n'est qu'un plan de reprise informatique : on restaure alors des serveurs pour des services qui, entre-temps, ont dû s'organiser seuls.

| Plan | Question traitée | Porteur | Horizon |
|---|---|---|---|
| PCA | Comment poursuivre les activités prioritaires ? | Direction et métiers | Toute l'interruption |
| PCI (continuité informatique) | Comment maintenir les services SI vitaux ? | DSI | Minutes à heures |
| PRA | Comment rétablir services et données ? | DSI, éditeurs, hébergeurs | Heures à semaines |
| Modes dégradés | Comment soigner sans l'outil ? | Encadrement, soignants | Dès la première minute |
| Plan blanc | Comment absorber une situation sanitaire exceptionnelle ? | Direction | Crise sanitaire |
| Gestion de crise cyber | Comment décider et communiquer ? | Cellule de crise | Toute la crise |

Le PCA est l'ensemble ; le PCI, le PRA et les modes dégradés en sont des composantes. Le plan blanc, intégré au plan de gestion des tensions hospitalières et des situations sanitaires exceptionnelles, s'articule avec lui : une cyberattaque peut justifier son déclenchement pour déprogrammer des interventions ou réorienter des patients (voir {{ch:incidents-crise}}).

#### Un périmètre défini par les activités et les effets

Le périmètre d'un PCA se décrit en activités, pas en applications : « accueillir un patient aux urgences », « dispenser les médicaments », « libérer une charge de stérilisation », « tenir les échéances des soins sans consentement ». Applications, serveurs et réseaux apparaissent ensuite comme dépendances. Pour un premier cycle, mieux vaut couvrir correctement dix à quinze activités vitales que survoler tout l'établissement. La dimension territoriale se décide dès le cadrage, car l'annuaire commun ou l'hébergement mutualisé du GHT concentrent souvent les points de défaillance communs.

Plutôt que d'énumérer les causes, il est plus efficace de raisonner sur quelques scénarios d'effets : des causes très différentes produisent les mêmes conséquences et appellent les mêmes réponses.

| Scénario d'effet | Causes typiques | Stratégie dominante |
|---|---|---|
| Perte d'une salle informatique | Incendie, eau, panne de froid | Bascule sur la seconde salle |
| Perte du réseau d'un bâtiment | Travaux, panne, coupure d'énergie | Redondance, mode dégradé local |
| Perte des liaisons extérieures | Câble, opérateur, cyclone | Secours d'opérateur, services locaux |
| Perte d'une application majeure | Bogue, mise à jour, éditeur | Retour arrière, mode dégradé |
| Compromission généralisée | Rançongiciel, sabotage | Isolement, reconstruction |
| Défaillance d'un prestataire | Faillite, sinistre chez l'hébergeur | Réversibilité, copie détenue |
| Indisponibilité du personnel | Épidémie, routes coupées | Polyvalence, astreinte sur site |

Chaque scénario est décliné en hypothèses explicites — durée, jour et heure, sites touchés, ressources disponibles — qui dimensionnent les solutions puis nourrissent les exercices : un sinistre un samedi à 3 h, avec une astreinte unique, n'appelle pas les réponses d'un mardi à 10 h.

#### Instances, rôles et livrables

Le PCA est un projet de direction. Le sponsor est le directeur ou un adjoint ; le comité de pilotage réunit la direction des soins, la CME, la qualité, les services techniques, l'ingénierie biomédicale, la DSI, le RSSI et, selon le périmètre, la pharmacie et la biologie. Le chef de projet, souvent le RSSI, anime sans décider des tolérances ni des investissements. Chaque pôle désigne un référent continuité, en pratique un cadre de santé épaulé par un médecin.

| Activité | Direction | Métiers | DSI | RSSI |
|---|---|---|---|---|
| Valider périmètre et scénarios | A | C | C | R |
| Conduire le bilan d'impact | I | A | C | R |
| Concevoir les solutions techniques | I | C | A, R | C |
| Rédiger les modes dégradés | I | A, R | C | C |
| Arbitrer budget et risque résiduel | A | C | C | R |
| Organiser les exercices | A | R | R | R |
| Maintenir le plan à jour | I | R | R | A |

Pour un établissement de 650 lits, un premier cycle demande douze à dix-huit mois, un chef de projet au moins à mi-temps et quelques jours par an et par référent ; ces ordres de grandeur doublent lorsque des travaux de bâti sont nécessaires.

#### Sept étapes, une confrontation

| Étape | Contenu | Livrable | Durée indicative |
|---|---|---|---|
| 1. Cadrage | Périmètre, scénarios, gouvernance | Note de cadrage | 1 mois |
| 2. Bilan d'impact | Entretiens par activité, tolérances | Fiches validées | 2 à 3 mois |
| 3. Dépendances | Applications, socle, bâti, fournisseurs | Graphe, registre | 2 mois |
| 4. Stratégie | Écarts, options, arbitrages | Dossier de décision | 1 mois |
| 5. Mise en œuvre | Travaux, architecture, contrats, fiches | Plans et fiches | 6 à 12 mois |
| 6. Exercices | Tests techniques, exercices sur table | Rapports, actions | Continu |
| 7. Maintien | Revue annuelle, gestion des changements | Plan à jour | Continu |

Le moment décisif est l'étape 4 : la confrontation entre le besoin des métiers et la capacité réelle de l'infrastructure, des contrats et des équipes. Un service estime qu'au-delà de quatre heures d'indisponibilité les conséquences deviennent difficiles à maîtriser ; le fournisseur annonce un rétablissement en huit heures et une sauvegarde quotidienne. Trois leviers réduisent l'écart : allonger la tolérance par un mode dégradé éprouvé, augmenter la capacité par l'investissement ou le contrat, ou accepter formellement le risque résiduel par une décision tracée de la direction (voir {{ch:appreciation-risques}}).

### Traduire les besoins des services en objectifs mesurables

#### Mener le bilan d'impact

Le bilan d'impact sur l'activité se conduit par entretien, activité par activité, avec un médecin, un cadre et la personne qui assure le secrétariat ou la logistique. La question n'est pas « cette application est-elle critique ? », à laquelle chacun répond oui, mais « que se passe-t-il au bout d'une heure, de quatre heures, d'un jour, de trois jours ? ». Pour chaque palier, on qualifie l'impact sur la sécurité des patients, les obligations juridiques, les finances et l'image, et l'on repère les périodes de moindre tolérance : nuit, week-end, épidémies hivernales. L'entretien recueille aussi ce qui nourrira le mode dégradé : informations indispensables, durée pendant laquelle le papier reste tenable, effort de ressaisie. « Qu'avez-vous fait lors de la dernière panne ? » produit des réponses plus fiables que les déclarations de principe.

| Délai | Urgences (fictif) | Stérilisation (fictif) | Facturation (fictif) |
|---|---|---|---|
| 1 h | Gêne, passage au papier | Sans effet visible | Sans effet |
| 4 h | Antécédents inaccessibles, file qui s'allonge | Traçabilité manuelle, débit réduit | Sans effet |
| 24 h | Risque patient, régulation informée | Interventions déprogrammées | Retard de facturation |
| 72 h | Fonctionnement non soutenable | Bloc réduit aux urgences | Tension de trésorerie |

#### DMIA, RTO, RPO : trois grandeurs, trois propriétaires

La durée maximale d'interruption admissible (DMIA) est une grandeur métier : le délai au-delà duquel les conséquences deviennent inacceptables pour l'activité. L'objectif de délai de reprise (RTO, *recovery time objective*) est une grandeur technique : le temps visé entre la décision de reprise et la remise à disposition d'un service contrôlé. L'objectif de point de reprise (RPO, *recovery point objective*) exprime en durée la perte de données maximale admissible. La DMIA appartient au responsable d'activité ; le RTO et le RPO appartiennent à la DSI, qui s'engage à les tenir avec ses fournisseurs. Le RTO n'épuise pas la DMIA : il faut détecter et décider avant, puis reconstituer après (ressaisie, contrôle des identités, rapprochement des prescriptions).

```text
Contrainte : détection + décision + RTO + reconstitution <= DMIA

Exemple fictif : DPI aux urgences du CHA
  DMIA avec mode dégradé éprouvé ............ 12 h
  détection et qualification ................. 0,5 h
  décision de bascule ou de restauration ..... 0,5 h
  RTO (service rétabli et contrôlé) .......... 6 h
  reconstitution (ressaisie, contrôles) ...... 4 h
  marge ...................................... 1 h
```

Le RPO souffre d'une illusion symétrique. Une sauvegarde quotidienne à 22 h donne un RPO théorique de 24 h, mais un sinistre à 21 h, après deux nuits d'échec non détectées, fait perdre près de 72 h de données. Après une compromission, le RPO réel est celui du dernier point de sauvegarde sain, qui peut précéder l'attaque de plusieurs jours (voir {{ch:sauvegarde-restauration}}).

> **NOTE** — La DMIA dépend du mode dégradé. Aux urgences, elle peut passer d'une heure sans préparation à douze heures avec un dossier papier pré-imprimé, une liste des patients présents et un poste de consultation de secours. Investir dans le mode dégradé est souvent le levier le plus rentable du PCA, bien avant une seconde salle.

#### Classer les services

Les DMIA connues, on regroupe les services du SI en quatre classes aux engagements homogènes. Le classement porte sur le service rendu : une base qui porte un service de classe 1 et un de classe 3 hérite de la classe la plus exigeante.

| Classe | DMIA indicative | RTO / RPO cibles | Exemples (fictifs) |
|---|---|---|---|
| 1 — vitale | Moins de 4 h | 1 h / 15 min | Annuaire, réseau, téléphonie, DPI |
| 2 — critique | 4 à 24 h | 4 h / 1 h | Identité, laboratoire, PACS, pharmacie |
| 3 — importante | 1 à 3 jours | 24 h / 24 h | Facturation, GRH, messagerie |
| 4 — différable | Plus de 3 jours | 1 semaine / 24 h | Décisionnel, intranet, formation |

La classe figure dans la cartographie applicative avec le propriétaire, les dépendances et la date du dernier test (voir {{ch:cartographie-applicative}}). Elle devient une exigence de projet : aucune application ne devrait entrer en production sans classe, sans mode dégradé décrit et sans test de restauration.

### Bâti, énergie et cheminements réseau

La continuité commence par des murs, des câbles et des kilowatts. Cette dimension relève des services techniques, obéit aux marchés de travaux et se planifie sur douze à vingt-quatre mois : le schéma directeur du SI doit être confronté au programme immobilier dès le cadrage.

#### Implanter deux salles

Les deux salles doivent être assez éloignées pour ne pas partager le même sinistre — incendie, inondation, tableau électrique commun — et assez proches pour permettre une réplication synchrone, soit quelques centaines de mètres à quelques kilomètres de fibre. L'idéal est deux bâtiments distincts, à défaut deux compartiments coupe-feu sans réseau commun, loin des sous-sols inondables, des toitures-terrasses et des réseaux d'eau. Détection incendie précoce, extinction adaptée, contrôle d'accès journalisé et supervision environnementale sont des standards. Les classifications de l'Uptime Institute ou la série de normes EN 50600 fournissent un vocabulaire commun ; une salle hospitalière vise au moins la maintenance sans interruption de l'énergie et du froid.

#### Câbles, fourreaux et arrivées des opérateurs

Une liaison n'est redondante que si ses deux chemins ne partagent ni fourreau, ni chambre de tirage, ni équipement actif, ni alimentation : une boucle de fibre empruntant deux tranchées distinctes sur le site, deux adductions par deux points distincts chez deux opérateurs dont les cheminements ne convergent pas plus loin. Seuls les plans de cheminement annexés au contrat permettent de le vérifier. Les travaux sont la première cause de coupure de fibre : la DSI doit être destinataire des déclarations préalables aux travaux à proximité des réseaux (DT-DICT) et des plans de récolement.

> **ATTENTION** — Une « seconde liaison » qui emprunte le même fourreau, aboutit au même commutateur, dépend du même onduleur ou du même opérateur de collecte n'est pas indépendante : elle tombera avec la première. Exigez les plans et testez en coupant réellement le lien principal.

#### Électricité et froid

Les établissements de santé disposent de groupes électrogènes au titre de la sécurité électrique des soins, mais il faut vérifier que les salles et les locaux techniques d'étage sont réellement raccordés aux circuits secourus. Les onduleurs assurent la transition jusqu'au démarrage du groupe ; leur autonomie réelle, batteries vieillies comprises, se mesure. Le groupe se teste en charge réelle, et son autonomie en carburant se compte en jours, avec un réapprovisionnement prioritaire contractualisé. Le froid est en redondance N+1 sur circuit secouru, car une salle dense privée de climatisation dépasse ses seuils en quelques dizaines de minutes, et ses alarmes remontent à l'astreinte.

#### Les locaux techniques d'étage

Les commutateurs d'étage alimentent par le câble téléphones, bornes Wi-Fi et certains dispositifs médicaux : non secourus, ils éteignent la téléphonie d'un service dont les serveurs fonctionnent parfaitement. Chaque local d'étage mérite un onduleur supervisé, une double liaison montante vers deux cœurs de réseau et une sonde de température.

| Élément | Exigence de continuité | Preuve attendue |
|---|---|---|
| Salles | Deux bâtiments ou deux compartiments | Plans, avis de la sécurité incendie |
| Énergie | Onduleur et groupe, maintenance sans coupure | Essai en charge daté |
| Froid | N+1, alarme supervisée | Journal d'alarmes, essai de bascule |
| Adductions | Deux opérateurs, deux cheminements | Plans contractuels de cheminement |
| Locaux d'étage | Circuit secouru, double lien montant | Inventaire, test de coupure |
| Sismique | Baies ancrées et contreventées | Rapport de contrôle |

### Architecture de continuité et composants critiques

#### Actif-passif ou actif-actif

En actif-passif, la production tourne dans la salle A ; la salle B dispose d'équipements prêts à reprendre à partir d'une copie des données. La bascule est une décision humaine suivie d'une procédure, et le RTO se compte en heures. En actif-actif, les charges sont réparties sur les deux salles (grappes étendues, stockage en miroir synchrone) et la perte d'une salle se traduit par une baisse de performance plutôt que par une interruption. Ce confort coûte cher et exige un témoin de quorum sur un troisième emplacement, faute de quoi une rupture du lien entre salles laisse chacune se croire seule maîtresse des données. Certains logiciels métier ne s'y prêtent pas : l'architecture réaliste est mixte, actif-actif pour le socle et la classe 1, actif-passif pour le reste.

#### Répliquer, basculer, revenir

La réplication synchrone écrit chaque donnée dans les deux salles avant d'acquitter l'écriture : RPO nul, mais latence de l'ordre de la milliseconde, donc distance limitée. La réplication asynchrone tolère la distance au prix de quelques secondes à quelques minutes de données perdues. Pour les bases cliniques, l'envoi des journaux de transactions vers une base de secours est souvent le mode le plus fiable. La bascule est une procédure écrite : qui décide, sur quels critères, dans quel ordre, comment on vérifie le service avant de le rouvrir. Le retour à la situation nominale, souvent plus délicat que l'aller, se teste au même titre.

> **ATTENTION** — La réplication propage instantanément les erreurs : suppression, corruption logique ou chiffrement malveillant se retrouvent en quelques millisecondes dans la salle de secours. Une réplique n'est pas une sauvegarde ; seule une copie indépendante, isolée et versionnée permet de revenir en arrière.

#### Un troisième site, sur l'île ou au-delà

Le troisième site protège contre un sinistre de campus : un autre établissement du GHT, en hébergement réciproque, ou un prestataire de reprise certifié HDS (voir {{ch:hebergement-hds-cloud}}). Hors du territoire, une latence de l'ordre de la centaine de millisecondes le réserve aux copies de données et aux services différables ; il protège alors contre un séisme majeur ou une crise régionale.

#### Reconstruire après une compromission

Contre un rançongiciel, la continuité passe par la capacité à reconstruire un noyau sain dans un environnement isolé : quelques serveurs, du stockage et des commutateurs hors du domaine de production, administrés par des comptes distincts, où l'on restaure l'annuaire depuis une sauvegarde de confiance, puis les services par priorité. S'y ajoutent des images de référence, une documentation hors ligne et une procédure éprouvée de restauration de forêt d'annuaire. L'objectif : rétablir le noyau vital — annuaire, DNS, identité, DPI, laboratoire — en trois à cinq jours plutôt qu'en trois semaines.

| Option | RTO typique | RPO typique | Coût relatif | Limite principale |
|---|---|---|---|---|
| Salle unique et sauvegardes | Jours | 24 h | Faible | Perte de salle, arrêt prolongé |
| Deux salles actif-passif | 2 à 8 h | Minutes à heures | Moyen | Bascule rarement testée |
| Deux salles actif-actif | Minutes | Proche de zéro | Élevé | Sans effet contre un rançongiciel |
| Troisième site ou prestataire | Heures | Minutes | Moyen à élevé | Liaisons, latence |
| Reconstruction isolée | Jours | Dernier point sain | Moyen | Préparation exigeante |

#### Les briques du socle dont tout dépend

Le DPI, le laboratoire ou l'imagerie reposent sur des services d'infrastructure invisibles tant qu'ils fonctionnent. Leur défaillance rend « en panne » des applications saines, et leur restauration conditionne tout le reste.

| Composant | Effet d'une panne | Mesure de continuité |
|---|---|---|
| Annuaire | Plus personne ne se connecte | Plusieurs contrôleurs, sauvegarde hors domaine |
| DNS, DHCP | Services injoignables | Redondance, zones de secours |
| Horloge (NTP) | Authentification en échec, traces faussées | Deux sources, dont une locale |
| Réseau de cœur | Arrêt général | Double cœur, liens redondés |
| Stockage | Arrêt des machines virtuelles | Baies répliquées, supervision |
| Virtualisation | Arrêt massif de serveurs | Grappes, console restaurable |
| Sauvegarde | Aucune reprise possible | Infrastructure isolée, copie hors ligne |
| Messagerie | Perte de coordination | Messagerie de crise indépendante |
| Téléphonie | Risque vital immédiat | Lignes de secours, mobiles |
| Interfaces | Résultats non intégrés | Files persistantes, rejeu |
| Impression | Étiquettes et bracelets bloqués | Imprimantes secourues, stock pré-imprimé |
| Certificats | Connexions refusées | Suivi des expirations |

Ces dépendances fixent l'ordre de redémarrage, donc le RTO réellement atteignable. Un graphe révèle deux pièges : des chaînes trop longues pour tenir les objectifs, et des dépendances circulaires, comme un serveur de sauvegarde qui exige l'annuaire pour s'authentifier alors que l'annuaire doit être restauré depuis lui. Le module `graphlib` de la bibliothèque standard calcule l'heure de remise en service de chaque composant et détecte les cycles.

```python
from graphlib import CycleError, TopologicalSorter

Socle = dict[str, tuple[float, set[str]]]

# composant : (durée de remise en service en heures, dépendances directes)
SOCLE: Socle = {
    "energie": (0.5, set()),
    "reseau": (1.0, {"energie"}),
    "stockage": (1.5, {"energie"}),
    "virtualisation": (1.0, {"reseau", "stockage"}),
    "annuaire_dns": (2.0, {"virtualisation"}),
    "base_dpi": (1.5, {"virtualisation"}),
    "dpi": (1.0, {"base_dpi", "annuaire_dns"}),
    "interfaces": (1.0, {"dpi"}),
    "laboratoire": (1.5, {"interfaces", "annuaire_dns"}),
}
RTO_CIBLE_H = {"dpi": 6.0, "laboratoire": 6.0}


def heures_de_reprise(socle: Socle) -> dict[str, float]:
    graphe = {nom: deps for nom, (_, deps) in socle.items()}
    fin: dict[str, float] = {}
    for nom in TopologicalSorter(graphe).static_order():
        duree, deps = socle[nom]
        fin[nom] = duree + max((fin[d] for d in deps), default=0.0)
    return fin


try:
    fin = heures_de_reprise(SOCLE)
except CycleError as exc:
    raise SystemExit(f"Dépendance circulaire : {' -> '.join(exc.args[1])}") from exc
for appli, cible in RTO_CIBLE_H.items():
    verdict = "tenu" if fin[appli] <= cible else "NON TENU"
    print(f"{appli:<12} rétabli à H+{fin[appli]:.1f}, cible {cible:.0f} h : {verdict}")
```

Avec ces durées fictives, le DPI est rétabli à H+6,0 et tient sa cible, mais le laboratoire n'arrive qu'à H+8,5 : il attend les interfaces, qui attendent le DPI. On peut démarrer le moteur d'interfaces en parallèle ou prolonger le mode dégradé du laboratoire. Le calcul suppose des équipes illimitées ; avec deux ingénieurs d'astreinte, une partie des tâches se sérialise. Déclarer un serveur de sauvegarde dépendant de l'annuaire, lui-même dépendant de la sauvegarde, fait apparaître le cycle.

### Trois études de cas fictives

#### Urgences du CHA : une appréciation des risques en atelier

**Scénario fictif.** Le service des urgences du Centre hospitalier des Alizés reçoit environ 50 000 passages par an, avec des pointes à 190 par jour en période épidémique. Deux demi-journées d'atelier réunissent le chef de service, le cadre, une infirmière d'accueil et d'orientation, l'ingénieur biomédical, la DSI et le RSSI. Le premier cartographie les dépendances : module urgences du DPI, identité, biologie, imagerie, téléphonie, imprimantes de bracelets, transport pneumatique des prélèvements. Le second cote six scénarios sur des échelles de gravité et de vraisemblance à quatre niveaux.

| Scénario | Gravité | Vraisemblance | Mesure retenue |
|---|---|---|---|
| DPI indisponible 4 h | 4 | 3 | Kit papier, poste de consultation de secours |
| Rançongiciel généralisé | 4 | 3 | Mode dégradé longue durée |
| Résultats de biologie non transmis | 4 | 3 | Appel des valeurs critiques |
| Perte du réseau du bâtiment | 4 | 2 | Double lien montant, onduleurs d'étage |
| Téléphonie sans fil hors service | 4 | 2 | Mobiles de secours chargés |
| Imprimantes d'étiquettes en panne | 3 | 3 | Stock d'étiquettes pré-imprimées |

Sans préparation, la DMIA du service est d'environ une heure : au-delà, l'infirmière d'accueil ne voit plus les antécédents et le risque d'erreur d'identité augmente. Les informations indispensables sont peu nombreuses : patients présents et localisation, allergies et traitements, examens en attente. Un kit papier vérifié chaque trimestre et un poste de consultation de secours portent la DMIA à douze heures. Le rançongiciel, lui, relève du mode dégradé de longue durée et de la cellule de crise.

> **ASTUCE** — Le poste de consultation de secours est un portable chiffré, hors domaine, sur onduleur, qui reçoit toutes les trente minutes un export chiffré des patients présents. En cas d'attaque, la dernière photographie reste lisible. Faites valider le dispositif par le DPO et tracez chaque consultation.

#### Stérilisation du CHA : quand le stock fixe la DMIA

**Scénario fictif.** La stérilisation centrale du CHA traite les dispositifs médicaux réutilisables de quatorze salles d'opération. Laveurs-désinfecteurs et autoclaves transmettent leurs enregistrements de cycle à un logiciel de traçabilité, qui relie chaque composition à chaque cycle puis, au bloc, à chaque patient, conformément aux bonnes pratiques de pharmacie hospitalière et aux exigences liées au risque des agents transmissibles non conventionnels. L'analyse révèle un serveur de traçabilité unique, hors support et jamais restauré, des imprimantes d'étiquettes non secourues et des automates accessibles depuis le réseau bureautique. La DMIA se déduit ici d'un stock : le bloc consomme environ 120 compositions par jour et le stock stérile couvre la matinée opératoire. En traçabilité papier, le débit baisse d'environ 40 % ; au-delà de huit heures il faut déprogrammer. La stérilisation, que personne n'avait citée en entretien de direction, est donc un service de classe 2.

Le plan combine six mesures : logiciel migré sur la grappe répliquée avec restauration testée chaque semestre ; procédure papier exercée deux fois par an ; isolement du réseau des automates ; onduleurs pour les imprimantes ; intervention de l'éditeur en quatre heures, en heure locale ; convention de sous-traitance avec un autre établissement du GHT, sachant que sur une île les alternatives sont rares. La ressaisie de la traçabilité papier, indispensable pour retrouver plus tard les patients exposés à une composition, est chiffrée et planifiée dès la conception.

#### Mangot-Vulcin : échéances juridiques et continuité du lien

**Scénario fictif — Mangot-Vulcin.** Une compromission de l'infrastructure mutualisée du GHT fictif des Alizés rend le SI du site de Mangot-Vulcin indisponible pendant cinq jours. On pourrait croire que la santé mentale supporte mieux l'interruption ; l'exercice sur table démontre le contraire. La première tension est juridique : pour chaque patient en soins sans consentement, certificats et saisines du juge obéissent à des échéances légales dont le non-respect peut entraîner la mainlevée de la mesure, or leur calendrier vivait dans le DPI. La deuxième touche aux traitements, notamment les injections à action prolongée planifiées dans les agendas, dont l'oubli peut précipiter une rechute. La troisième concerne l'ambulatoire : CMP et équipes mobiles ne savent plus qui voir ni où, alors que les patients les plus fragiles sont ceux qui ne rappelleront pas. Le téléphone y est l'outil vital, et le papier pose une question de confidentialité accrue.

Les mesures retenues sont surtout organisationnelles. Chaque unité imprime chaque semaine un état de continuité — patients présents, statut juridique, échéances, traitements programmés — conservé sous clé et détruit à l'édition suivante. Le bureau des soins sans consentement tient un échéancier de secours ; chaque CMP imprime le vendredi l'agenda de la semaine suivante ; deux lignes indépendantes de la téléphonie sur IP sont maintenues. Au retour du SI, la réconciliation commence par le registre de l'isolement et de la contention. En santé mentale, le PCA porte moins sur les machines que sur les délais juridiques, la continuité de la relation et la confidentialité des supports.

### L'insularité comme hypothèse de travail

Les plans rédigés en métropole reposent sur des hypothèses implicites : une pièce arrive le lendemain, un câble coupé est réparé dans la journée, l'éditeur décroche aux heures ouvrées, les renforts viennent par la route. En Martinique, chacune doit être vérifiée, et plusieurs sont fausses. L'insularité allonge les délais et rend simultanés des événements que l'on croyait indépendants.

| Aléa | Effet sur le SI | Mesure | Vérification |
|---|---|---|---|
| Cyclone (juin à novembre) | Coupures, accès impossibles | Préparation saisonnière | Exercice avant la saison |
| Séisme (zone 5) | Deux salles touchées ensemble | Ancrage, copie hors du territoire | Contrôle des fixations |
| Montagne Pelée | Cendres, évacuations | Filtres, scénarios d'évacuation | Revue annuelle |
| Coupure de câble sous-marin | Services hors île injoignables | Services vitaux sur l'île | Test de coupure |
| Réseau électrique isolé | Délestages, effondrement | Groupes, carburant, onduleurs | Essai en charge |
| Éloignement des fournisseurs | Pièces en jours ou semaines | Stock local de pièces | Inventaire du stock |
| Décalage horaire | Support métropolitain fermé | Support en heure locale | Appel de test |

Le cyclone s'annonce, ce qui est précieux. Une liste de contrôle déclenchée par les niveaux de vigilance lance des sauvegardes complètes et l'externalisation d'une copie, le plein des groupes, la protection des salles contre les infiltrations et l'hébergement sur place d'une équipe. Après le passage, les routes peuvent rester coupées plusieurs jours et le carburant devient une ressource disputée.

Le séisme, imprévisible et régional, met en défaut deux salles d'un même campus : ancrage des baies et copie des données vitales hors du territoire, ou au moins dans un établissement éloigné, sont les seules parades. La coupure d'un câble sous-marin, dont la réparation peut demander plusieurs semaines, rend injoignables des services hébergés hors de l'île alors qu'ils fonctionnent ; chaque service SaaS doit donc être qualifié selon qu'il reste utilisable ou non sans lien vers la métropole. Les liaisons satellitaires de secours ont un débit, une latence et un coût à qualifier avant la crise.

> **NOTE** — Le décalage horaire est de cinq heures en hiver et de six en été. Un support joignable de 9 h à 18 h à Paris ferme à 13 h en hiver et à 12 h en été en Martinique : tout l'après-midi local est hors des heures ouvrées métropolitaines. Exigez des engagements exprimés en heure locale et testez-les par un appel réel en fin de journée.

L'éloignement transforme une maintenance « J+1 » en trois à dix jours ouvrés. Un stock local de pièces critiques — disques, alimentations, modules optiques, commutateurs, un serveur de réserve — est un investissement de continuité. L'astreinte, enfin, peut ne pas pouvoir rejoindre le site : accès d'administration à distance sécurisés et entraide formalisée entre établissements du GHT deviennent indispensables.

### Faire vivre le plan

Un plan rédigé n'est pas encore une capacité : il faut que les informaticiens puissent travailler quand leur environnement a disparu, que le dispositif soit éprouvé et que la direction le pilote.

#### Le plan de repli de la DSI

La DSI est elle-même une activité à protéger. En crise, ses bureaux peuvent être inaccessibles, ses postes chiffrés, ses comptes d'administration compromis et sa documentation stockée sur le serveur qui vient de tomber. Le plan de repli répond à une question simple : où, avec quoi et avec qui les informaticiens travaillent-ils quand leur environnement a disparu ?

```yaml
plan_de_repli_dsi:  # exemple fictif, CHA
  declenchement: "DSI ou astreinte de direction"
  lieu_principal: "Bâtiment logistique, salle 2.14, circuit secouru"
  lieu_alternatif: "Hôpital de proximité du GHT, salle B"
  kit:
    - "6 portables hors domaine, chiffrés, mis à jour chaque mois"
    - "2 routeurs cellulaires, opérateurs distincts"
    - "1 téléphone satellitaire, batterie vérifiée chaque mois"
    - "Documentation hors ligne datée : plans IP, schémas, procédures"
    - "Commutateur, câbles, adaptateurs, clés USB d'installation"
  secrets:
    stockage: "Deux coffres sur deux sites, enveloppes scellées"
    ouverture: "À deux personnes, consignée dans la main courante"
  equipes:
    rotation_max_heures: 12
    renforts: ["GHT", "éditeur du DPI", "prestataire de réponse à incident"]
```

Les comptes d'urgence de l'annuaire, des hyperviseurs, du stockage et du réseau sont conservés hors ligne, sous double contrôle, et testés lors des exercices : un mot de passe d'urgence jamais essayé est une hypothèse, pas une ressource. La messagerie et l'annuaire téléphonique de crise sont indépendants du SI compromis (voir {{ch:cellule-de-crise}}). Reste la dimension humaine, la plus négligée : une crise cyber dure des semaines, et des équipes qui travaillent vingt heures par jour s'épuisent puis se trompent. Le plan prévoit des rotations de douze heures au plus, l'identification des personnes seules à savoir faire, des renforts préparés et la logistique élémentaire : repas, hébergement, soutien psychologique.

#### Éprouver le plan : tests et exercices

Un plan jamais exercé est une intention. Les tests techniques prouvent que les dispositifs fonctionnent ; les exercices vérifient que les personnes savent décider, communiquer et agir. Un programme annuel progresse du plus simple au plus complet, en commençant par ce qui ne met pas l'activité en danger.

| Type | Objectif | Fréquence indicative | Participants |
|---|---|---|---|
| Restauration unitaire | Prouver qu'une sauvegarde est exploitable | Mensuelle, par rotation | Exploitation |
| Bascule technique | Mesurer le RTO réel | Annuelle par service vital | DSI, éditeurs |
| Exercice sur table | Valider décisions et rôles | Semestrielle | Direction, métiers, DSI |
| Mode dégradé en unité | Entraîner au papier | Annuelle par unité critique | Soignants, cadres |
| Simulation de crise cyber | Éprouver la cellule de crise | Annuelle | Cellule de crise |
| Exercice grandeur nature | Tester la chaîne complète | Tous les deux à trois ans | Établissement, GHT |

Un exercice se prépare comme un projet : objectifs mesurables, chronologie des stimulations, observateurs, grille d'évaluation, règles d'interruption si une situation réelle survient. Les mesures sont factuelles : délai réel de bascule comparé au RTO, délai de réunion de la cellule de crise, joignabilité des contacts, temps pour retrouver un mot de passe d'urgence. Les guides de l'ANSSI consacrés aux exercices de crise cyber fournissent une méthode, et des trames figurent à l'{{ch:trames-exercices}}. Les bascules en production se planifient sur des créneaux de moindre activité, avec un plan de retour arrière ; les éditeurs y participent en vertu du contrat, et s'il ne le prévoit pas, c'est la première action corrective. Les constats sont prévisibles — contacts obsolètes, mots de passe introuvables, formulaires périmés, procédure citant un serveur décommissionné — et chacun reçoit un responsable et une échéance dans le retour d'expérience. Un exercice qui révèle des défaillances est un exercice réussi.

#### Piloter dans la durée

La continuité se dégrade d'elle-même : chaque changement d'application, de serveur ou de fournisseur rend une partie du plan obsolète, et un PCA non entretenu donne une assurance qu'il ne justifie plus. Le levier le plus efficace est une porte de continuité dans la gestion des changements : pas de mise en production sans classe, mode dégradé, restauration testée et cartographie à jour. Les contrats fixent RTO et RPO par service, support en heure locale, participation aux exercices et restitution des données. À l'échelle du GHT, un annuaire et un DPI communs créent un point de défaillance commun qu'il faut traiter comme tel.

| Poste (CH fictif de 650 lits) | Investissement | Fonctionnement annuel |
|---|---|---|
| Accompagnement et bilan d'impact | 30 à 80 k€ | — |
| Seconde salle (selon bâti) | 0,3 à 1,5 M€ | 20 à 60 k€ |
| Stockage répliqué, grappes | 200 à 600 k€ | Maintenance 15 à 20 % |
| Environnement de reconstruction | 100 à 300 k€ | 10 à 30 k€ |
| Exercices et formation | — | 15 à 40 k€ |
| Pilotage interne | — | 0,5 à 1 ETP |

Ces ordres de grandeur sont indicatifs, à recaler sur devis, et consolidés avec les autres projets au {{ch:aspects-financiers-securite}}. Le comité de sécurité suit peu d'indicateurs : part des services de classes 1 et 2 testés depuis moins de douze mois, écart entre RTO mesuré et cible, part des unités critiques exercées au mode dégradé dans l'année. Lorsqu'un écart ne peut être comblé, le risque résiduel fait l'objet d'une acceptation formelle et datée par la direction, revue chaque année.

### Soigner sans l'outil : les modes dégradés

Le mode dégradé est la partie du PCA que voient les soignants, et celle qui protège réellement les patients pendant les premières heures. Il décrit, pour chaque secteur, les informations minimales, les supports et leur protection, la traçabilité, les seuils d'escalade et le rapprochement ultérieur, sans créer de dossier parallèle permanent.

Le kit contient des formulaires préimprimés à jour (prescription, administration, demande d'examen), une plage de numéros d'identité provisoires réservée avec la cellule d'identitovigilance, les procédures du secteur et l'annuaire de crise. Il est vérifié chaque trimestre, car une plage d'identités déjà consommée est un piège. Le déclenchement suit des seuils explicites : au-delà de trente minutes d'indisponibilité, le cadre ou le médecin responsable décide du passage au papier ; au-delà de deux heures, la direction de garde est informée et peut réunir la cellule de crise.

| Secteur | Mode dégradé | Ressource minimale | Point de réconciliation |
|---|---|---|---|
| Urgences | Dossier papier, liste des présents | Poste de consultation de secours | Passages, actes, identités |
| Biologie | Résultats imprimés, valeurs critiques appelées | Imprimante, téléphone | Intégration différée |
| Pharmacie | Ordonnances papier, dotations | Liste des traitements en cours | Dispensations |
| Bloc | Programme imprimé la veille | Dossier d'anesthésie papier | Traçabilité des dispositifs |
| Psychiatrie | Échéancier et registre papier | État de continuité hebdomadaire | Échéances juridiques |

La sortie du mode dégradé est aussi délicate que l'entrée. Le retour se fait service par service, après contrôle par un utilisateur référent. Cinq jours de papier aux urgences représentent plusieurs centaines d'heures de ressaisie, à prioriser (traitements, résultats, échéances, actes facturables). Les erreurs de transcription médicamenteuse et les doublons d'identité sont les deux risques majeurs de cette phase ; la pharmacie et la cellule d'identitovigilance revoient les dossiers concernés avant destruction sécurisée des supports.

### Erreurs fréquentes et liste de contrôle

#### Erreurs fréquentes

- **Confondre PCA et PRA** — Le plan se réduit à la restauration de serveurs, sans organisation des services pendant l'interruption.
- **Laisser la DSI fixer les tolérances** — Sans bilan d'impact validé par les métiers, les RTO reflètent ce que l'infrastructure sait faire, pas ce dont les soins ont besoin.
- **Croire que deux salles protègent de tout** — La réplication actif-actif ne sert à rien contre une compromission de l'annuaire.
- **Oublier le socle** — Annuaire, DNS, horloge, impression et téléphonie conditionnent le redémarrage de toutes les applications.
- **Supposer l'indépendance des liaisons** — Deux liens dans le même fourreau ou chez le même opérateur de collecte tombent ensemble.
- **Écrire pour l'auditeur** — Un document de deux cents pages que personne n'ouvre en crise ne remplace pas dix fiches réflexes exercées.
- **Négliger la reconstitution** — La ressaisie après plusieurs jours de papier mobilise des centaines d'heures et crée ses propres risques.
- **Ignorer l'insularité** — Délais de livraison, décalage horaire et dépendance aux câbles invalident les engagements standard.

#### Liste de contrôle du plan

- [ ] Chaque activité vitale dispose d'une fiche de bilan d'impact validée par son responsable.
- [ ] Chaque service du SI a une classe, un RTO, un RPO et un propriétaire métier.
- [ ] Les dépendances au socle sont cartographiées et l'ordre de redémarrage est calculé.
- [ ] Salles, énergie, froid et adductions ont été vérifiés sur pièces et par un essai.
- [ ] Un environnement de reconstruction isolé et une procédure de restauration de l'annuaire existent.
- [ ] Chaque unité critique dispose d'un kit de mode dégradé vérifié dans le trimestre.
- [ ] Le plan de repli de la DSI, ses secrets d'urgence et son kit ont été testés.
- [ ] Les contrats fixent RTO, RPO, horaires de support en heure locale et participation aux exercices.
- [ ] Le programme d'exercices est validé et le dernier retour d'expérience est suivi.
- [ ] Les risques résiduels sont acceptés formellement par la direction.

### En résumé

- Le PCA est un projet de direction qui part des activités de soins ; le PCI, le PRA et les modes dégradés en sont des composantes.
- Les rançongiciels imposent un second scénario de référence : on ne bascule pas, on reconstruit un noyau sain dans un environnement isolé.
- La DMIA appartient aux métiers, le RTO et le RPO à la DSI ; détection, décision et reconstitution consomment une part importante de la DMIA.
- Un mode dégradé éprouvé allonge la tolérance des services et constitue souvent l'investissement le plus rentable.
- Bâti, énergie, froid, fourreaux et locaux d'étage conditionnent la continuité autant que l'architecture informatique.
- Les composants du socle — annuaire, DNS, horloge, stockage, sauvegarde, téléphonie — fixent l'ordre de redémarrage et le RTO réellement atteignable.
- L'insularité allonge les délais et rend simultanés des aléas indépendants : services vitaux sur l'île, stock local, support en heure locale, copie hors du territoire.
- Seuls des tests et des exercices réguliers, suivis d'actions correctives, transforment le plan en capacité.
