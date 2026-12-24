## Infrastructures et dispositifs médicaux connectés

Un soignant ne demande ni un serveur ni un commutateur : il demande que le dossier s'ouvre au lit du patient, que la pompe transmette son débit, que le téléphone sonne quand une alarme se déclenche. L'infrastructure hospitalière n'a de valeur que par ce service rendu au soin. Elle réunit pourtant des équipements informatiques, des réseaux, des locaux techniques, des systèmes du bâtiment et des dispositifs médicaux (DM) qui n'ont ni le même cycle de vie ni les mêmes responsables, et dont certains ne peuvent être modifiés sans l'accord du fabricant et une validation biomédicale. Ce chapitre présente le socle commun et ses populations d'équipements, les modèles d'hébergement, la haute disponibilité et ses limites, les locaux et l'énergie, les dispositifs médicaux connectés jusqu'à la télésurveillance au domicile, le cycle de vie des équipements et les leviers d'une infrastructure sobre. Il s'appuie, sans les répéter, sur le {{ch:architecture-technique-osi}} pour les couches techniques, le {{ch:hebergement-hds-cloud}} pour la certification des hébergeurs et le {{ch:pca-pra}} pour la continuité d'activité.

### Un socle commun, des contraintes différentes

Le socle comprend postes, serveurs, stockage, réseaux filaires et sans fil, services d'identité, téléphonie, impression, énergie, climatisation, supervision, sauvegarde et hébergement. S'y raccordent automates, modalités d'imagerie, moniteurs, pompes et dispositifs de télésurveillance, ainsi que les systèmes du bâtiment : contrôle d'accès, gestion technique du bâtiment (GTB), appel malade, alarmes. Un service clinique repose sur un empilement — poste, réseau d'accès, services communs, application, données, hébergement, énergie — dont le maillon le plus faible fixe la qualité perçue ; le {{ch:architecture-technique-osi}} décrit ces couches et la propagation d'une panne de l'une à l'autre.

Un équipement est inventorié même s'il est loué, géré par un fournisseur ou installé avant l'arrivée d'une équipe. Sa fiche indique le responsable métier, le propriétaire, le fabricant, la version, les interfaces, le niveau de criticité, les accès de maintenance, les contraintes de mise à jour, les dates de support et les mesures compensatoires. Chaque population associe la direction des systèmes d'information (DSI) à d'autres responsables.

| Population | Responsable métier à associer | Particularité de cycle de vie |
|---|---|---|
| Poste de travail fixe | Service utilisateur, DSI | Renouvellement et correctifs planifiés |
| Poste partagé de soins | Cadre de santé, DSI | Session rapide, nettoyage, usage continu |
| Chariot de soins, tablette | Cadre de santé, DSI | Batteries, Wi-Fi, gestion de flotte |
| Imprimante d'étiquettes et de bracelets | Laboratoire, services cliniques | Consommables, file d'impression vitale |
| Téléphonie, alarme du travailleur isolé | Direction des soins, services techniques | Couverture radio, alimentation des bornes |
| Annuaire et services communs | DSI | Dépendance de tous les autres services |
| Serveur et stockage | DSI, exploitation | Capacité, sauvegarde, haute disponibilité |
| Dispositif médical | Biomédical, service clinique | Validation fabricant, maintenance réglementée |
| Équipement bâtiment | Services techniques | Continuité physique et réseau dédié |
| Terminal de fournisseur | Propriétaire du service, DSI | Accès externe, durée et journalisation |

#### Postes partagés, chariots et impression

Au poste partagé de soins, plusieurs professionnels se succèdent en quelques minutes, souvent gantés : la session doit s'ouvrir en quelques secondes, par badge ou authentification unique, et le verrouillage ne doit pas faire perdre une prescription en cours ({{ch:iam}}). Chariots et tablettes ajoutent batteries et itinérance Wi-Fi ; leur flotte se gère à distance, avec effacement en cas de perte ({{ch:securisation-parc}}). L'impression paraît secondaire jusqu'au jour où elle s'arrête : étiquettes de prélèvement et bracelets d'identification conditionnent le circuit du laboratoire et l'identitovigilance. Un serveur d'impression unique est un point unique de défaillance, à doubler ou à compenser par une imprimante de secours capable d'imprimer en local.

#### Téléphonie, Wi-Fi clinique et services communs

La téléphonie est le dernier lien quand tout le reste tombe. Les combinés sans fil numériques (DECT, *Digital Enhanced Cordless Telecommunications*) et la téléphonie sur IP (ToIP) reçoivent aussi les alarmes des dispositifs médicaux, l'appel malade et, en santé mentale, les alertes des dispositifs d'alarme pour travailleur isolé (DATI) ; une zone sans couverture dans un jardin thérapeutique devient un risque pour les personnes. Téléphones IP et bornes Wi-Fi sont souvent alimentés par le câble réseau (PoE, *Power over Ethernet*) : si les commutateurs d'étage ne sont pas secourus par un onduleur, une coupure éteint téléphones et Wi-Fi alors que les serveurs tournent encore.

Le Wi-Fi clinique est devenu une infrastructure de soins : couverture complète, y compris dans les salles plombées, les sous-sols et les ascenseurs, capacité dimensionnée pour les heures de pointe, itinérance rapide entre bornes. Une étude radio précède l'installation et se refait après chaque réaménagement. Les réseaux par population et leur authentification sont traités au {{ch:securite-reseau}}. L'annuaire et les services communs — résolution de noms, attribution d'adresses, heure, certificats — sont les fondations de tous les autres services : s'ils s'arrêtent, plus personne ne se connecte. Leur disponibilité doit viser plus haut que celle des applications qu'ils servent ; leur sécurité est traitée au {{ch:iam}}.

### Choisir un modèle d'hébergement

Un même établissement peut exploiter son dossier patient informatisé (DPI) dans ses salles, confier ses images à un hébergeur et sauvegarder dans un cloud. Chaque modèle déplace la maîtrise, les compétences, les coûts et les risques ; le choix se fait application par application, à partir du bilan d'impact de chaque activité ({{ch:pca-pra}}).

#### Du site propre au cloud

L'hébergement sur site (*on-premises*) donne la main sur le matériel, les fenêtres de maintenance et l'ordre de redémarrage. Il ne garantit l'autonomie que si les services indispensables, notamment l'authentification, restent accessibles en cas de coupure des liaisons extérieures. À l'échelle d'un groupement hospitalier de territoire (GHT) ou d'une structure régionale, la mutualisation partage investissements et astreintes, au prix de conventions précises et d'une dépendance aux liaisons ({{ch:ght}}).

En colocation, le prestataire accueille les serveurs de l'établissement ; en infogérance, il les exploite aussi. Le cloud se décline en infrastructure à la demande (IaaS, *Infrastructure as a Service*), plateforme (PaaS, *Platform as a Service*) et logiciel en service (SaaS, *Software as a Service*). À chaque niveau, le prestataire prend en charge davantage de tâches. Une architecture hybride peut ainsi associer un DPI sur site, un système d'archivage et de transmission d'images (PACS) mutualisé et une sauvegarde externalisée.

| Modèle | Ce qui reste à piloter | Poste de coût à surveiller | Épreuve avant de choisir |
|---|---|---|---|
| Salles en propre | Toute la chaîne, à toute heure | Énergie, astreintes, renouvellement | Ouvrir le DPI sans liaison extérieure |
| Mutualisation territoriale | Convention, priorités de reprise | Partage des investissements et des liaisons | Isoler un site du reste du GHT |
| Colocation ou infogérance | Répartition des interventions | Prestations hors forfait | Faire remplacer une pièce en urgence |
| Cloud IaaS ou PaaS | Architecture, accès, supervision | Consommation, transfert des données | Restaurer sur une autre infrastructure |
| SaaS | Habilitations, contrat, interfaces | Abonnements, sortie du contrat | Réimporter un export dans un autre outil |
| Hybride | Identités, flux et bascule entre sites | Exploitation de plusieurs environnements | Reprendre les échanges après une coupure |

Le site propre concentre l'investissement dans les salles et les matériels et dissimule une partie de son coût dans les salaires ; le cloud le convertit en fonctionnement qui croît avec l'usage — le volume des images en est l'exemple type —, et l'investissement réapparaît en liaisons doublées, migrations et compétences nouvelles : seule une comparaison en coût complet départage les modèles ({{ch:financement-cout-complet}}). Un service externe n'est jamais plus disponible que ses liaisons ; en Martinique, elles empruntent quelques câbles sous-marins, et la latence vers la métropole se compte en une à deux centaines de millisecondes (à mesurer sur place). Externaliser ne supprime pas les experts internes : il les déplace vers le pilotage du contrat, la sécurité et la préparation de la sortie.

#### « Cloud souverain » : un terme à déplier

Que recouvre la promesse de « cloud souverain » ? L'acheteur distingue la localisation des données et des copies, le lieu d'administration, l'exposition du prestataire et de ses sous-traitants aux lois extraterritoriales et la capacité de changer de technologie. Un centre de données à Paris ne répond qu'à la première question. La qualification SecNumCloud de l'Agence nationale de la sécurité des systèmes d'information (ANSSI) apporte des garanties sur une offre et un périmètre précis. Elle ne remplace ni la certification d'hébergeur de données de santé (HDS) lorsqu'elle est requise, ni un essai de réversibilité.

#### Ce que disent les textes

Pour les données personnelles de santé recueillies à l'occasion de la prévention, du diagnostic, des soins ou du suivi social et médico-social, l'hébergement numérique pour le compte du producteur des données ou du patient relève en principe de la certification HDS (article L1111-8 du Code de la santé publique). L'établissement qui conserve ses propres données dans ses salles n'est pas dans cette situation. En cas d'externalisation, on rapproche les activités réalisées par chaque intervenant — des locaux à la sauvegarde — du périmètre de son certificat. Le {{ch:hebergement-hds-cloud}} détaille le référentiel, la responsabilité partagée et la réversibilité, le {{ch:achats-exploitation}} les clauses du contrat.

La doctrine « cloud au centre » de l'État, issue d'une circulaire de 2021, et la loi n° 2024-449 du 21 mai 2024 visant à sécuriser et à réguler l'espace numérique (SREN) exigent, pour les données d'une sensibilité particulière de l'État et de certains organismes publics, des offres protégées contre l'accès d'autorités d'États tiers. Leur applicabilité exacte aux établissements de santé est à vérifier ; un établissement peut néanmoins s'en inspirer pour ses traitements les plus sensibles.

### Concevoir la haute disponibilité

#### Disponibilité, MTBF et MTTR

La disponibilité est la proportion du temps pendant laquelle un service rend ce qu'on attend de lui. Pour un composant réparable, elle dépend du temps moyen entre pannes (MTBF, *Mean Time Between Failures*) et du temps moyen de réparation (MTTR, *Mean Time To Repair*), détection, diagnostic, acheminement de la pièce et remise en service compris : elle vaut MTBF / (MTBF + MTTR). On gagne donc autant à raccourcir les réparations qu'à espacer les pannes : un stock de pièces et une procédure de redémarrage écrite valent parfois un second serveur.

Traduits en heures sur une année de 8 760 heures, des pourcentages voisins cessent de l'être. Architectures et usages sont des ordres de grandeur indicatifs, à recaler sur le bilan d'impact de l'établissement.

| Niveau visé | Indisponibilité annuelle | Architecture typique | Exemple d'usage |
|---|---|---|---|
| 99 % | 87,6 h, soit 3 j 15 h 36 min | Serveur unique, réparation en heures ouvrées | Intranet, outil de gestion interne |
| 99,5 % | 43,8 h, soit 1 j 20 h environ | Serveur virtualisé, maintenance sous un jour ouvré | Gestion documentaire, applications administratives |
| 99,9 % | 8,8 h, soit 8 h 46 min environ | Grappe de virtualisation, stockage redondé, astreinte | Prise de rendez-vous, consultations externes |
| 99,95 % | 4,4 h, soit 4 h 23 min environ | Base de données en grappe, supervision permanente | DPI, circuit du médicament, PACS |
| 99,99 % | 0,9 h, soit 53 min environ | Actif-actif sur deux salles, réseau doublé | Annuaire, réseau de cœur, téléphonie |

Un taux annuel ne fixe pas la durée maximale d'une panne. Un DPI indisponible quatre heures d'affilée peut tenir un engagement de 99,95 % sur l'année et dépasser dès la première heure le délai admissible par les urgences. Le bilan d'impact ({{ch:pca-pra}}) sert donc à fixer deux exigences distinctes dans le contrat : la disponibilité sur la période de référence et le délai de rétablissement par incident ({{ch:achats-exploitation}}).

#### Maillons en série, maillons en parallèle

Un service clinique est une chaîne. Lorsque tous les maillons sont nécessaires, ils sont en série et leurs disponibilités se multiplient : la chaîne est moins disponible que son maillon le plus faible. Lorsque des maillons équivalents peuvent se suppléer, ils sont en parallèle : le service ne tombe que s'ils tombent tous, et sa disponibilité vaut 1 moins le produit des indisponibilités. Deux serveurs disponibles à 99 % donnent ainsi, en parallèle, 1 − 0,01 × 0,01, soit 99,99 %. Ce calcul suppose des pannes indépendantes : une cause commune — même baie de stockage, même circuit électrique, même mise à jour appliquée aux deux nœuds — le rend faussement rassurant.

L'extrait suivant applique ces règles à une chaîne fictive d'accès au DPI — réseau de cœur, annuaire, serveurs applicatifs redondés, base de données, stockage, poste —, puis mesure l'effet d'une base de données en grappe et d'un délai de cinq jours pour obtenir une pièce de stockage.

```python
from math import prod

HEURES_PAR_AN = 8760


def disponibilite(mtbf_h: float, mttr_h: float) -> float:
    """Disponibilité d'un composant réparable : MTBF / (MTBF + MTTR)."""
    return mtbf_h / (mtbf_h + mttr_h)


def serie(*maillons: float) -> float:
    """Tous les maillons sont nécessaires : les disponibilités se multiplient."""
    return prod(maillons)


def parallele(*maillons: float) -> float:
    """Un seul maillon suffit : le service tombe si tous tombent ensemble."""
    return 1 - prod(1 - d for d in maillons)


def afficher(libelle: str, dispo: float) -> None:
    taux = f"{100 * dispo:.3f}".replace(".", ",")
    perte = f"{(1 - dispo) * HEURES_PAR_AN:.1f}".replace(".", ",")
    print(f"{libelle:<32} {taux} %  {perte:>5} h/an")


# Valeurs fictives, à remplacer par les mesures de l'établissement
CHAINE: dict[str, float] = {
    "réseau de cœur": 0.9999,
    "annuaire": 0.9995,
    "serveurs applicatifs redondés": parallele(0.995, 0.995),
    "base de données": 0.998,
    "stockage": disponibilite(mtbf_h=40_000, mttr_h=8),
    "poste et réseau d'accès": 0.999,
}
for maillon, dispo in CHAINE.items():
    afficher(maillon, dispo)
afficher("Chaîne de référence", serie(*CHAINE.values()))
grappe = CHAINE | {"base de données": parallele(0.998, 0.998)}
afficher("Base de données en grappe", serie(*grappe.values()))
insulaire = grappe | {"stockage": disponibilite(mtbf_h=40_000, mttr_h=120)}
afficher("Grappe, stockage réparé en 5 j", serie(*insulaire.values()))
```

L'exécution produit le résultat suivant.

```text
réseau de cœur                   99,990 %    0,9 h/an
annuaire                         99,950 %    4,4 h/an
serveurs applicatifs redondés    99,997 %    0,2 h/an
base de données                  99,800 %   17,5 h/an
stockage                         99,980 %    1,8 h/an
poste et réseau d'accès          99,900 %    8,8 h/an
Chaîne de référence              99,618 %   33,5 h/an
Base de données en grappe        99,817 %   16,0 h/an
Grappe, stockage réparé en 5 j   99,539 %   40,4 h/an
```

La chaîne de référence, à 99,618 %, perd 33,5 heures par an, dont plus de la moitié imputable à la base de données. Sa mise en grappe ramène la perte à 16 heures, et le maillon faible devient le poste et son réseau d'accès, souvent oublié. Mais si une pièce de stockage met cinq jours à arriver, ce qui n'a rien d'exceptionnel sur une île, la perte remonte à 40,4 heures : le temps de réparation a plus qu'annulé le gain de la redondance. Un stock de pièces critiques relève de la même ingénierie qu'une grappe.

#### Les patrons de redondance

| Patron | Protège contre | Ne protège pas contre | Point de vigilance |
|---|---|---|---|
| Grappe de serveurs avec bascule | Panne ou maintenance d'un nœud | Panne du stockage partagé, corruption | Bascule testée, quorum |
| Répartition de charge | Panne d'un serveur applicatif, pic d'activité | Panne de la base, erreur applicative | Répartiteur lui-même doublé |
| Réplication synchrone | Perte d'une baie ou d'une salle, sans perte de données | Suppression, chiffrement, corruption | Distance et latence limitées |
| Réplication asynchrone | Sinistre d'un site éloigné | Les mêmes, plus les dernières transactions | Retard de réplication mesuré |
| Double alimentation | Panne d'une alimentation, d'un circuit, d'un onduleur | Coupure prolongée sans groupe électrogène | Deux circuits distincts, chacun capable de porter la charge |
| Double adduction réseau | Coupure d'un câble, travaux de voirie | Panne commune chez l'opérateur | Cheminements et opérateurs distincts |
| Deux salles | Incendie, dégât des eaux, panne d'une salle | Sinistre régional, rançongiciel | Aucune ressource partagée |

Une bascule jamais déclenchée reste une hypothèse. Les architectures actif-passif et actif-actif, le quorum et la réplication entre salles sont décrits au {{ch:pca-pra}}.

#### Mesurer du côté de l'utilisateur

La disponibilité qui compte est celle que constate le soignant : un serveur « vert » derrière un annuaire lent ou un Wi-Fi saturé, c'est un DPI indisponible. Des sondes synthétiques ouvrent régulièrement le dossier d'un patient de test depuis une unité de soins et depuis un site distant, maintenances programmées comprises. Le {{ch:achats-exploitation}} traite du point de mesure contractuel.

> **ATTENTION** — La haute disponibilité protège contre la panne d'un composant, pas contre la corruption logique, l'erreur humaine ou le rançongiciel : la réplication recopie en quelques millisecondes une table supprimée ou des fichiers chiffrés par un attaquant. Elle ne remplace ni la sauvegarde isolée ({{ch:sauvegarde-restauration}}) ni le plan de reprise d'activité, ou PRA ({{ch:pca-pra}}).

**Scénario fictif — la grappe et sa baie unique.** Au Centre hospitalier des Alizés (CHA), la base du DPI tourne sur une grappe de deux serveurs présentée comme « hautement disponible ». Les deux nœuds utilisent la même baie de stockage, dotée de deux contrôleurs. Un mardi à 22 h, le prestataire applique un micrologiciel (*firmware*) correctif selon la procédure « sans interruption », qui redémarre les contrôleurs l'un après l'autre. Le second ne reprend pas les volumes : une incompatibilité avec le pilote multichemin des serveurs, pourtant signalée dans les notes de version, prive les deux nœuds de leurs disques au même instant. La grappe bascule… sur un nœud qui n'y a pas davantage accès. Le DPI reste indisponible 3 h 40 ; urgences et réanimation passent en procédures dégradées avec une copie de consultation en lecture seule hébergée hors de la grappe. Le retour d'expérience établit que la grappe protégeait contre la panne d'un serveur, pas contre celle du stockage partagé, et que la matrice de compatibilité n'avait pas été vérifiée. Le CHA traite désormais les micrologiciels comme des changements majeurs avec plan de retour arrière, réplique la base vers une baie de l'autre salle, revoit chaque trimestre la liste des points uniques de défaillance et exerce la bascule deux fois par an.

### Locaux, énergie et continuité

Un service hébergé sur site dépend du bâtiment : alimentation, onduleurs, groupes électrogènes, refroidissement, protection contre l'incendie, contrôle d'accès et procédures d'intervention. Ces équipements relèvent souvent des services techniques, alors que leur défaillance arrête les services de la DSI : responsabilités de surveillance, délais de remplacement et décision d'arrêt ordonné sont écrits et exercés. Les batteries d'onduleurs vieillissent, et seule une décharge contrôlée mesure leur autonomie réelle ; un groupe électrogène essayé à vide ne prouve pas qu'il reprendra la charge ; la climatisation se dimensionne avec une unité de plus que le besoin (redondance dite N+1), car une salle dense privée de froid gagne plusieurs degrés en quelques minutes. La supervision de l'environnement remonte vers l'exploitation sans relier directement le réseau du bâtiment au réseau hospitalier ({{ch:securite-reseau}}). Les locaux techniques d'étage, souvent privés d'onduleur et de climatisation, alimentent pourtant téléphones, bornes Wi-Fi et postes.

Les sites insulaires et les établissements exposés aux aléas doivent vérifier l'autonomie réelle des équipements, le stock de pièces et les délais logistiques, plutôt que supposer qu'un contrat garantit une intervention immédiate. En Martinique, l'air salin corrode les équipements des salles mal filtrées, la sismicité impose l'ancrage des baies et des batteries, et une pièce livrée en vingt-quatre heures en métropole met plusieurs jours à arriver. Les contrats précisent donc le lieu du stock de pièces, pas seulement le délai d'intervention, et un stock de pièces critiques est constitué sur l'île, au besoin mutualisé ({{ch:ght}}).

La redondance électrique ou réseau est évaluée de bout en bout : deux alimentations sur le même circuit, deux chemins dans la même gaine ou deux services dépendant d'un opérateur commun ne constituent pas une séparation suffisante. Les tests de transfert ont un périmètre, une fenêtre, des responsables et des critères de succès ; les fréquences ci-dessous sont indicatives, à recaler sur les textes applicables à l'alimentation électrique des établissements de santé, dont une circulaire du 8 septembre 2006 (version en vigueur à vérifier), et sur les plans de maintenance.

| Essai | Fréquence indicative | Critère de succès | Piège fréquent |
|---|---|---|---|
| Bascule sur onduleur | Semestrielle | Aucune coupure, autonomie mesurée | Batteries vieillies |
| Groupe électrogène en charge | Mensuelle | Reprise de la charge dans le délai prévu | Essai à vide |
| Perte d'une unité de climatisation | Annuelle | Température tenue | Redondance consommée par la croissance |
| Coupure d'un lien de cœur de réseau | Semestrielle | Aucun effet pour les soignants | Deux chemins dans la même gaine |
| Arrêt et redémarrage complets | Annuelle, avant la saison cyclonique | Ordre de redémarrage respecté | Dépendances circulaires |

> **ASTUCE** — Un redémarrage à froid révèle les dépendances circulaires qu'aucun schéma ne montre : un annuaire virtualisé sur une grappe dont le stockage exige l'annuaire pour démarrer, une console d'administration accessible seulement par authentification unique. Programmez-le avant la saison cyclonique, avec un ordre de redémarrage écrit.

### Dispositifs médicaux connectés et internet des objets médicaux

L'internet des objets médicaux (IoMT, *Internet of Medical Things*) réunit les dispositifs médicaux et capteurs qui échangent des données par un réseau, à l'hôpital comme au domicile. Leur cycle de vie dépend du fabricant et leur défaillance touche directement le patient.

#### Un équipement sous double contrainte

La sécurité numérique d'un dispositif médical ne se réduit pas à installer les dernières mises à jour. Le fabricant détermine les versions supportées, les conditions d'installation et les fonctions de sûreté ; l'établissement organise l'intégration, l'accès, la supervision et la continuité avec l'ingénierie biomédicale et les équipes cliniques. Toute modification suit le processus de gestion des changements et les exigences réglementaires applicables. Avant le raccordement, on examine la fonction clinique, les flux, ports et comptes de maintenance requis, la collecte des journaux, les dépendances de temps et les effets d'une interruption. Les dispositifs non supportés font l'objet d'un plan de remplacement ou de mesures compensatoires datées que détaille le {{ch:securisation-parc}}. Le plan de maintenance précise notifications, fenêtres, essais, validation clinique, retour arrière et information des équipes ; le fournisseur reçoit uniquement l'accès nécessaire, autorisé et traçable.

**Scénario fictif.** Au CHA, la console d'une modalité d'imagerie fonctionne sous un système d'exploitation que son éditeur ne corrige plus. Avant de modifier la configuration validée, l'équipe vérifie le contrat et consulte le fabricant, qui ne propose de version compatible qu'avec une nouvelle console. Elle mesure l'exposition, limite les communications aux flux vers le PACS et la liste de travail, place la télémaintenance sous le contrôle du bastion et inscrit le renouvellement au plan d'investissement. La dérogation est signée et datée ; le plan de continuité précise la solution de repli pendant l'intervention.

#### Une typologie des objets connectés

| Famille | Exemples | Liaison et données | Enjeu principal |
|---|---|---|---|
| Équipements hospitaliers | Moniteurs, pompes, respirateurs, automates, modalités | Filaire ou Wi-Fi vers DPI, PACS, centrale | Sécurité du patient, systèmes anciens |
| Objets portés ou à domicile | Capteurs, glucomètres, tensiomètres, défibrillateurs implantables télésuivis | Bluetooth basse consommation (BLE) vers un téléphone ou un boîtier, puis réseau de l'opérateur | Continuité hors de l'hôpital, identité, alertes |
| Capteurs d'environnement et de localisation | Sondes de réfrigérateurs de médicaments, étiquettes de localisation | Wi-Fi, radio basse consommation, passerelles | Nombre d'objets, inventaire |
| Passerelles et plateformes | Serveurs d'intégration, centrales, plateformes de télésurveillance | Réseau interne, internet vers un hébergeur certifié | Concentration des données et des accès |

Un tensiomètre marqué CE relève du règlement (UE) 2017/745 sur les dispositifs médicaux, un automate de laboratoire du règlement (UE) 2017/746 sur les dispositifs de diagnostic in vitro, alors qu'une étiquette de localisation n'est en général pas un dispositif médical. Les passerelles se protègent comme des serveurs critiques, et les données remontées ne deviennent cliniques qu'après validation par un soignant ({{ch:plateaux-techniques-urgences}}).

#### Exigences de sécurité : du fabricant à l'acheteur

Parmi les exigences générales en matière de sécurité et de performances de son annexe I, le règlement (UE) 2017/745 impose aux fabricants de développer les logiciels selon l'état de l'art en tenant compte de la sécurité de l'information et d'indiquer les exigences minimales de réseau et de sécurité informatique, dont la protection contre les accès non autorisés (points 17.2 et 17.4, numérotation à vérifier). Le groupe de coordination en matière de dispositifs médicaux (MDCG, *Medical Device Coordination Group*) les a précisées dans le guide MDCG 2019-16 (version en vigueur à vérifier), qui décrit une responsabilité partagée : le fabricant conçoit, documente et corrige ; l'établissement intègre, exploite et surveille.

Ce partage suppose que l'établissement obtienne les informations quand il a encore du poids : à l'achat. Le marché exige le formulaire de déclaration de sécurité du fabricant (MDS2, *Manufacturer Disclosure Statement for Medical Device Security*), qui décrit ports, protocoles, comptes, chiffrement et correctifs ; une nomenclature logicielle (SBOM, *Software Bill of Materials*) dans un format standard, qui dit en quelques minutes si un équipement embarque un composant vulnérable ; la durée garantie de fourniture des correctifs de sécurité ; une télémaintenance par le bastion plutôt que par une liaison permanente du fournisseur. Ces réponses deviennent des engagements contractuels. La norme IEC 80001-1 ({{ch:securite-reseau}}) organise la gestion des risques du réseau qui intègre ces équipements.

Un incident de sécurité touchant un dispositif peut relever de deux circuits. L'établissement évalue les critères de signalement des incidents graves de sécurité des systèmes d'information ({{ch:cadre-juridique}}). En parallèle, il associe le correspondant local de matériovigilance si le dispositif a entraîné ou risque d'entraîner un dommage grave, par exemple une modification du débit d'une pompe. Le signalement sans délai à l'Agence nationale de sécurité du médicament et des produits de santé (ANSM) prévu par l'article L5212-2 du Code de la santé publique ne se confond pas avec le signalement informatique. Le règlement (UE) 2024/2847 sur la cyberrésilience (*Cyber Resilience Act*) exclut les produits relevant des règlements 2017/745 et 2017/746, mais concerne d'autres équipements connectés — caméras, capteurs du bâtiment, imprimantes (calendrier à vérifier).

#### Qui fait quoi

La matrice RACI ci-dessous désigne, entre biomédical, DSI, responsable de la sécurité des systèmes d'information (RSSI), service clinique et fabricant, qui réalise (R), qui approuve et rend compte (A), qui est consulté (C) et qui est informé (I). Elle s'adapte à l'organisation locale.

| Activité | Biomédical | DSI | RSSI | Service clinique | Fabricant |
|---|---|---|---|---|---|
| Expression du besoin, choix | R | C | C | A | I |
| Analyse de sécurité avant achat | A | C | R | I | C |
| Raccordement, segmentation | C | R, A | C | I | C |
| Validation des correctifs | A | C | C | C | R |
| Règles de télémaintenance | C | R | A | I | C |
| Incident de sécurité touchant un DM | R | R | A | C | C |
| Signalement de matériovigilance | R, A | I | C | C | I |
| Retrait, effacement, révocation | A | R | C | I | C |

#### La télésurveillance, une chaîne qui sort de l'hôpital

La télésurveillance médicale prolonge le dispositif jusqu'au domicile : un objet mesure, une passerelle transmet, une plateforme analyse et alerte, un professionnel décide. Les actes de télémédecine et l'organisation médicale de la réception des alertes sont traités au {{ch:ia-innovation}} ; on s'intéresse ici à la chaîne technique et à ses points de rupture.

```text
[Objet connecté]   capteur de glucose, tensiomètre, prothèse cardiaque
       |           rupture : batterie, appairage perdu, mesure non faite
       |  Bluetooth basse consommation
       v
[Passerelle]       téléphone du patient, boîtier fourni, box internet
       |           rupture : zone blanche, forfait épuisé, mise à jour
       |  réseau mobile ou internet de l'opérateur
       v
[Plateforme]       hébergeur certifié HDS : réception, seuils, tableau de bord
       |           rupture : panne, seuils inadaptés, erreur d'identité
       |  application, appel, message texte, courriel
       v
[Professionnels]   infirmier, médecin, centre de réception des alertes
                   rupture : alerte non lue, hors horaires, sans escalade
```

Au domicile, un capteur prêté à un proche ou réaffecté sans réinitialisation peut attribuer des mesures au mauvais patient. La qualification de l'identité nationale de santé (INS) ne suffit pas : il faut vérifier le lien entre la personne, le capteur et le dossier à chaque attribution (voir {{ch:identite-admissions}}). Une alerte qui arrive sur une boîte que personne ne lit rassure à tort. Les alertes critiques n'empruntent donc pas la messagerie comme canal unique, exigent un acquittement et déclenchent à défaut une escalade. L'absence de transmission produit une alerte technique distincte. La chaîne se teste de bout en bout, de nuit comme de jour.

**Scénario fictif — Mangot-Vulcin.** Un projet hypothétique de télésurveillance de la glycémie est lancé à Mangot-Vulcin pour des patients diabétiques suivis en psychiatrie ambulatoire. La plateforme, hébergée en métropole, envoie ses alertes par courriel à la boîte fonctionnelle de l'unité de soins somatiques, lue en semaine et en journée. Un samedi à 23 h, une alerte d'hypoglycémie sévère est émise ; elle est lue le lundi. Le patient, secouru par un proche qui a appelé le centre 15, va bien ; l'événement indésirable est déclaré. L'analyse montre que les patients se croyaient surveillés en permanence, qu'alertes critiques et absences de transmission arrivaient sur le même canal sans acquittement, et que la plateforme horodatait à l'heure de Paris, ce qui a brouillé la chronologie. Le projet reprend avec des seuils personnalisés, des alertes critiques par appel à l'infirmier de garde, une escalade vers le médecin d'astreinte sans acquittement sous quinze minutes, une consigne écrite aux patients pour les heures non surveillées et un test mensuel de la chaîne.

### Cycle de vie et financement

L'acquisition comprend le coût d'intégration, les interfaces, la maintenance, les mises à jour, la formation, le support, le renouvellement, le stockage, la fin de vie et la réversibilité ; sur la durée, ces postes pèsent souvent plus que l'achat ({{ch:financement-cout-complet}}). Un équipement, même loué ou prêté, ne devrait pas être mis en service sans propriétaire, fiche d'inventaire, règle d'accès, contrat de maintenance et procédure de support. Les exigences de sécurité et d'interopérabilité sont insérées au marché et vérifiées en recette.

Les inventaires de la DSI, du biomédical et des services techniques sont rapprochés régulièrement. Chacun vit dans son outil : base de gestion des configurations (CMDB, *Configuration Management Database*) pour la DSI, gestion de maintenance assistée par ordinateur (GMAO) pour le biomédical et les services techniques. Le rapprochement passe par une clé commune, numéro d'inventaire ou adresse matérielle, et par la découverte du réseau, qui révèle les équipements qu'aucun inventaire ne connaît. Le renouvellement se planifie sur plusieurs années d'après l'âge, la fin du support de sécurité et la criticité ; à titre indicatif, à recaler sur les dates des fabricants : quatre à six ans pour un poste, cinq à sept pour un serveur, sept à dix pour un commutateur ou une modalité d'imagerie.

La fin de vie impose un effacement adapté des données, la révocation des certificats et comptes, le retrait des règles réseau, la restitution des éléments prêtés et l'archivage des dossiers de maintenance. Échographes repris, consoles envoyées en réparation et copieurs en fin de location emportent des disques chargés d'images et d'identités : l'effacement — réécriture vérifiée, effacement cryptographique ou destruction — donne lieu à un certificat par numéro de série, la publication SP 800-88 de l'institut américain des normes et de la technologie (NIST) servant souvent de référence (révision en vigueur à vérifier). Les données nécessaires à la continuité et aux obligations documentaires sont conservées selon des règles validées ({{ch:archivage}}), pas sur un disque oublié dans un local.

### Une infrastructure sobre

Pour réduire l'empreinte environnementale du numérique (*Green IT*), l'inventaire du parc et les factures d'électricité se lisent ensemble. Les travaux de l'Agence de la transition écologique (ADEME) et de l'Arcep distinguent le cycle de vie des terminaux, les réseaux et les centres de données. Remplacer prématurément un parc de postes pour économiser quelques watts peut coûter davantage à l'environnement que prolonger son usage. À l'inverse, externaliser une salle peut faire baisser la consommation affichée par l'hôpital sans réduire celle du service : le nouveau bilan doit inclure l'hébergement acheté.

La loi n° 2021-1485 du 15 novembre 2021 visant à réduire l'empreinte environnementale du numérique en France, dite REEN, encourage notamment l'allongement de la durée de vie des terminaux. Le référentiel général d'écoconception de services numériques (RGESN, édition 2024) donne des critères utilisables dans les marchés. Les services techniques vérifient aussi quels bâtiments relèvent du décret n° 2019-771 du 23 juillet 2019, dit « décret tertiaire ».

L'indicateur PUE (*Power Usage Effectiveness*, norme ISO/IEC 30134-2) rapporte l'énergie totale consommée par un centre de données à celle de ses seuls équipements informatiques. Pour 200 MWh consommés dans l'année, dont 100 MWh par les équipements, le PUE vaut 2. Si la charge informatique augmente et que la consommation du refroidissement reste stable, le PUE s'améliore alors même que la facture augmente : on suit donc aussi les MWh.

| Levier | Effet attendu | Indicateur | Précaution pour la sécurité des soins |
|---|---|---|---|
| Allonger la durée de vie des terminaux | Moins de fabrication | Âge moyen du parc | Jamais au-delà du support de sécurité |
| Réemployer, reconditionner | Seconde vie interne ou solidaire | Part réemployée | Effacement certifié avant toute sortie |
| Collecter les déchets d'équipements électriques et électroniques (DEEE) en filière agréée | Recyclage traçable | Bordereaux de suivi | Supports effacés ou détruits avant remise |
| Dimensionner au juste besoin | Moins de serveurs et de stockage | Taux d'occupation | Garder la marge qu'exige la redondance |
| Améliorer l'efficacité des salles | Moins d'énergie de refroidissement | PUE | Températures dans les plages des fabricants |
| Mutualiser salles et plateformes | Moins d'équipements | Nombre de salles | Ne pas créer de cause commune |
| Éteindre les postes hors usage | Moins de consommation nocturne | Postes éteints la nuit | Jamais dans les unités ouvertes 24 h/24 ; réveil à distance pour les correctifs |
| Hiérarchiser le stockage, purger selon les durées de conservation | Moins de disque rapide et de copies | Volume par niveau | Respecter durées légales et besoins de restauration |
| Écoconcevoir les services | Écrans légers, terminaux anciens supportés | Poids des pages | Ne pas dégrader l'ergonomie des écrans de soins |

### Erreurs fréquentes

- **Confondre redondance et indépendance** — Deux nœuds sur une baie unique, deux alimentations sur un même circuit ou deux liaisons dans la même gaine partagent une cause commune.
- **Compter sur la réplication contre le rançongiciel** — Elle propage suppression et chiffrement ; seuls une sauvegarde isolée et un PRA exercé permettent de revenir en arrière.
- **Mesurer la disponibilité au serveur** — Un tableau de bord vert ne dit rien du poste, du Wi-Fi ni de l'annuaire.
- **Choisir un hébergement sur le seul prix** — Coût complet, réversibilité et comportement en cas de coupure des liaisons départagent les modèles.
- **Raccorder un dispositif médical sans revue commune** — Branché par le seul fournisseur, il arrive avec des comptes par défaut et une télémaintenance hors contrôle.
- **Envoyer des alertes cliniques vers une boîte sans responsable** — Une alerte non lue rassure à tort ; chaque alerte a un destinataire, un acquittement et une escalade.
- **Prolonger un équipement au-delà de son support** — La sobriété ne justifie pas un équipement privé de correctifs sans mesures compensatoires datées.

### Liste de contrôle

- [ ] Chaque service vital a une chaîne de dépendances documentée, avec ses points uniques de défaillance.
- [ ] Le modèle d'hébergement de chaque application critique résulte d'une analyse écrite.
- [ ] Les niveaux de disponibilité découlent du bilan d'impact et se mesurent du côté de l'utilisateur.
- [ ] Les essais d'onduleur, de groupe, de climatisation, de réseau et de bascule suivent un calendrier.
- [ ] Un stock de pièces critiques couvre les délais d'approvisionnement insulaires.
- [ ] Les inventaires DSI, biomédical et services techniques sont rapprochés au moins une fois par an.
- [ ] Les marchés de dispositifs médicaux exigent MDS2, SBOM, durée de support et télémaintenance par le bastion.
- [ ] La chaîne d'alerte de chaque télésurveillance est testée de bout en bout, de nuit comme de jour.
- [ ] Chaque sortie d'équipement donne lieu à un effacement certifié et à la révocation des accès.

### En résumé

L'infrastructure hospitalière vaut par le service rendu au soin : elle forme une chaîne — poste, réseau, annuaire, application, données, hébergement, énergie — dont le maillon le plus faible fixe la qualité perçue. Le modèle d'hébergement se choisit application par application, en pesant maîtrise, compétences, coût complet, dépendance réseau, réversibilité et exposition extraterritoriale. La haute disponibilité se calcule — disponibilités multipliées en série, indisponibilités multipliées en parallèle — et se mesure chez le soignant ; elle protège contre la panne d'un composant, pas contre une cause commune, une erreur ou un rançongiciel, et ne remplace ni la sauvegarde isolée ni le PRA. Locaux, énergie et stocks de pièces se testent au lieu de se supposer.

Les dispositifs médicaux connectés ajoutent la contrainte du fabricant et le risque clinique : la sécurité se négocie à l'achat, les rôles se répartissent par écrit et un incident numérique grave peut aussi relever de la matériovigilance. La télésurveillance étend la chaîne jusqu'au domicile, où batterie, réseau, identité et réception des alertes sont autant de points de rupture. Pour faire durer le parc, on rapproche les inventaires, on tient compte des dates de fin de support et on organise l'effacement des données et la révocation des accès au retrait de chaque équipement.
