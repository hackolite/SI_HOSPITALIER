## Cartographier l'existant et bâtir une trajectoire

Un système d'information hospitalier ne se transforme ni par un « grand soir » ni par l'addition de projets demandés au fil de l'eau. Entre ces deux écueils, la méthode consiste à décrire honnêtement l'existant, à formuler une cible explicite, puis à tracer un chemin réaliste de l'une à l'autre en tenant compte des ressources, de la dette accumulée et de la capacité des équipes soignantes à absorber le changement. Ce chapitre va de la cartographie utile à la décision jusqu'aux indicateurs qui disent si la trajectoire est tenue, en passant par l'architecture cible, la dette technique et organisationnelle, le schéma directeur, la convergence des SI de GHT, la feuille de route par vagues et les scénarios d'arbitrage. Les techniques de cartographie des processus et des applications sont détaillées au {{ch:cartographie-processus}} : ici, la cartographie est un moyen, la trajectoire est la fin.

### Cartographier pour décider

La cartographie n'est pas un inventaire décoratif destiné à rassurer un auditeur. Elle sert à comprendre les dépendances avant de toucher à un composant, à prioriser les risques, à repérer les doublons fonctionnels, à organiser les contrats et à anticiper la sortie d'un fournisseur. Un centre hospitalier de taille moyenne exploite couramment entre 150 et 300 applications si l'on compte les logiciels des plateaux techniques, les outils administratifs et les petites bases locales (ordre de grandeur indicatif) ; aucune équipe ne peut toutes les documenter avec la même profondeur. La bonne question n'est donc pas « avons-nous tout cartographié ? » mais « savons-nous, pour les décisions des trois prochaines années, de quoi nous dépendons ? ». Une cartographie périmée est souvent plus dangereuse qu'une cartographie explicitement incomplète : elle donne une fausse assurance au moment précis où l'on s'appuie sur elle, pendant une crise ou une migration.

On commence par le périmètre utile : les applications et les flux qui portent les parcours critiques (identité et mouvements, dossier patient, circuit du médicament, biologie, imagerie, urgences, facturation, paie) et les composants dont tout dépend (annuaire, réseau, messagerie, sauvegarde, moteur d'intégration). Pour une application, la fiche minimale recense le nom et la version, la fonction, les utilisateurs et les sites, le propriétaire métier, les données traitées, la criticité, l'hébergement, les interfaces, les comptes à privilèges, le fournisseur, le contrat et son échéance, le support, la date de fin de maintenance, la sauvegarde, le mode dégradé et les dépendances. Pour un flux : émetteur, destinataire, événement déclencheur, données, format, transport, fréquence, responsable, contrôles, journalisation, accusé de réception, traitement des rejets et procédure de reprise. L'{{ch:cartographie-applicative}} propose un exemple rempli de cette grille.

#### Le niveau de confiance de chaque fiche

Chaque fiche porte un niveau de confiance qui indique d'où vient l'information. Cette simple colonne change l'usage de la cartographie en comité : on ne fonde pas un arbitrage de plusieurs millions d'euros sur une fiche déclarative jamais vérifiée, et l'on sait immédiatement quelles fiches requalifier avant une migration ou un exercice de continuité.

| Niveau | Source de l'information | Usage possible |
|---|---|---|
| Déclaré | Entretien, questionnaire, ancien document | Repérage, première priorisation |
| Vérifié | Contrat, console d'administration, spécification d'interface | Budget, planification, analyse de risque |
| Observé | Supervision, journaux, test effectif | Migration, PCA, décision de bascule |
| Périmé | Fiche non revue depuis plus d'un an | À requalifier avant tout usage |

> **ASTUCE** — Rattachez la mise à jour de la cartographie au processus de gestion des changements : un changement significatif n'est clos que lorsque les fiches concernées ont été révisées. C'est le seul mécanisme qui maintient durablement une cartographie à jour sans campagne annuelle épuisante (voir {{ch:achats-exploitation}}).

### Architecture actuelle et architecture cible

L'architecture actuelle décrit ce qui fonctionne effectivement, y compris ce qui ne figure dans aucun schéma officiel : la ressaisie d'un résultat reçu par télécopie, le tableur partagé qui sert de planning des lits, l'export nocturne qui alimente un tableau de bord sans que personne ne sache qui l'a écrit. Ces contournements ne sont pas des anomalies à masquer ; ils révèlent un besoin mal couvert et constituent des dépendances réelles, qu'une migration doit reprendre ou supprimer en connaissance de cause. L'architecture cible montre une capacité future, les principes d'évolution et les étapes réalistes pour l'atteindre. Les deux se décrivent selon cinq vues complémentaires, la sécurité étant traitée comme une propriété transversale de chacune plutôt que comme une vue à part.

| Vue | Question traitée | Livrable type |
|---|---|---|
| Métier | Quelles capacités l'établissement doit-il maîtriser ? | Carte des capacités |
| Fonctionnelle | Quelles fonctions, indépendamment des produits ? | Plan d'urbanisation |
| Applicative | Quelles applications et quels échanges les réalisent ? | Cartographie des applications et flux |
| Technique | Sur quelles infrastructures tout cela repose-t-il ? | Schéma d'infrastructure et d'hébergement |
| Données | Quelles sources de référence et quelles règles ? | Dictionnaire, référentiels, durées |

Une cible n'est pas une photo de catalogue d'éditeur. Elle précise les principes de découplage, la source de référence de chaque donnée maîtresse (identité, structure, professionnels, nomenclatures), les standards d'échange, les contrôles de sécurité, les coûts récurrents et les conditions de réversibilité. Elle se formule à un horizon de trois à cinq ans et reste volontairement sobre sur le choix des produits, qui relève des projets et des procédures d'achat. Une cible qui nomme déjà le futur DPI a en général été écrite à l'envers, à partir d'une démonstration commerciale.

#### Des principes d'architecture opposables

Les principes d'architecture transforment la cible en règles que l'on peut opposer à un projet, à un service demandeur ou à un fournisseur. Ils doivent être peu nombreux, vérifiables et approuvés par l'instance stratégique, faute de quoi ils restent des intentions. En voici un jeu typique, à adapter au contexte local :

```text
P1  Identité : l'identité patient naît dans le seul référentiel (INS qualifiée
    si disponible) ; les autres applications la consomment sans la recréer.
P2  Échanges : tout flux inter-applicatif passe par le moteur d'intégration,
    est supervisé et journalisé ; pas de nouveau lien point à point.
P3  Standards : HL7 v2 et FHIR pour les échanges cliniques, DICOM pour
    l'image, profils IHE et cadre d'interopérabilité national s'ils existent.
P4  Accès : authentification par l'annuaire central, profils par rôle,
    double facteur pour tout accès distant ou à privilèges.
P5  Hébergement : données de santé dans les salles de l'établissement ou
    chez un hébergeur certifié HDS ; sauvegarde hors ligne testée.
P6  Réversibilité : export documenté des données et métadonnées dans un
    format ouvert, testé avant la fin du premier tiers du contrat.
P7  Exploitation : aucune mise en service sans propriétaire, supervision,
    procédure de mode dégradé et budget de fonctionnement.
```

Un projet qui déroge à un principe n'est pas interdit pour autant : il justifie l'écart, en mesure le risque et obtient de l'instance compétente une dérogation datée, réexaminée à échéance. Cette discipline évite que la cible soit grignotée projet après projet, chaque exception paraissant raisonnable isolément.

### Dette technique et dette organisationnelle

La dette technique comprend les versions obsolètes, les systèmes d'exploitation hors support, les interfaces fragiles, les équipements sans contrat de maintenance, les compétences rares et la documentation manquante. La dette organisationnelle recouvre les responsabilités ambiguës, les procédures inconnues ou contradictoires, la dépendance à une personne clé, les accès jamais révisés et les pratiques de saisie divergentes d'une unité à l'autre. Les deux se renforcent : un système difficile à faire évoluer pousse les équipes à contourner, et le contournement devient à son tour une dépendance que personne n'a choisie. Comme une dette financière, elle porte des intérêts : temps perdu en ressaisies, incidents récurrents, surcoût de maintenance étendue, vulnérabilités impossibles à corriger faute de version compatible.

| Catégorie | Exemple hospitalier | Indicateur possible |
|---|---|---|
| Obsolescence | Serveur d'imagerie sur système hors support | Part des serveurs hors support |
| Intégration | Interfaces point à point sans alerte | Flux sans traitement des rejets |
| Compétences | Un seul technicien connaît la paie | Applications à référent unique |
| Sécurité | Comptes génériques partagés en unité | Comptes non nominatifs actifs |
| Organisation | Règles de saisie différentes selon les pôles | Écarts relevés en audit de dossiers |
| Contrats | Maintenance échue, éditeur racheté | Contrats échus ou sans réversibilité |

#### Rembourser, compenser ou assumer

La décision de moderniser ne se fonde pas sur l'âge seul. Il faut évaluer les impacts en cas de panne, de compromission, de perte de compétence, d'arrêt du support ou de rupture contractuelle. Une technologie ancienne mais maîtrisée, isolée et compensée n'a pas le même risque qu'une technologie récente sans sauvegarde testée ni responsable désigné. Pour chaque ligne du registre de dette, quatre options existent : rembourser (moderniser ou remplacer), compenser (segmenter le réseau, renforcer la supervision, documenter, former un second référent), décommissionner (supprimer une application redondante après archivage de ses données) ou assumer (accepter formellement le risque résiduel, avec un propriétaire, une date de réexamen et une trace écrite). Le traitement des systèmes obsolètes, notamment biomédicaux, est détaillé au {{ch:securisation-parc}}.

> **NOTE** — La dette organisationnelle est la plus sous-estimée parce qu'elle ne figure dans aucun inventaire technique. Une revue des habilitations jamais faite ou une procédure d'identitovigilance ignorée en unité pèsent pourtant autant qu'un serveur obsolète dans la survenue des incidents graves.

### Le schéma directeur du système d'information

Le schéma directeur du système d'information (SDSI) est le document stratégique pluriannuel qui relie les orientations de l'établissement — projet d'établissement, projet médical, projet de soins et, pour un GHT, projet médical partagé — au portefeuille de projets SI et aux moyens qui lui sont consacrés. Il couvre en général trois à cinq ans : au-delà, les hypothèses technologiques et réglementaires deviennent trop fragiles ; en deçà, le document se confond avec un plan annuel. Il ne remplace ni la politique de sécurité ni le budget, mais il les met en cohérence. Surtout, il n'est pas l'addition des demandes des services : un SDSI qui accepte tout ne priorise rien et sera contredit par le premier arbitrage budgétaire.

#### Contenu type

| Partie | Contenu | Contributeurs principaux |
|---|---|---|
| Synthèse | Enjeux, choix structurants, budget, risques | Direction, DSI |
| Orientations | Projets d'établissement, contraintes nationales | Direction, CME, DIM |
| État des lieux | Cartographie, dette, maturité, ressources | DSI, métiers |
| Cible | Principes, architectures, hébergement | DSI, architectes |
| Trajectoire | Portefeuille, vagues, dépendances, jalons | DSI, comité stratégique |
| Sécurité | Risques majeurs, socle, alignement sur la PSSI | RSSI, DPO |
| Moyens | Coût complet, effectifs, financements | DSI, direction financière |
| Pilotage | Instances, indicateurs, révision | Direction, DSI |

L'état des lieux combine une cartographie qualifiée, une auto-évaluation de maturité (voir {{ch:modeles-maturite}}), un relevé de la dette, l'analyse des ressources humaines et budgétaires, les résultats des audits et inspections récents et une enquête de satisfaction auprès des utilisateurs. Les orientations intègrent les contraintes nationales en cours — identité nationale de santé, services socles, programmes de financement, exigences de cybersécurité — sans en faire le seul moteur. Le volet sécurité ne se limite pas à une liste de projets : il reprend les risques majeurs issus de l'appréciation des risques et vérifie que la trajectoire les réduit effectivement, dans l'ordre de leur gravité.

#### Aligner le schéma directeur sur le projet médical

Le projet médical, partie centrale du projet d'établissement, fixe pour plusieurs années les orientations de l'activité : filières à développer, coopérations, organisation des urgences, virage ambulatoire. Le projet de soins, porté par la direction des soins, en est le pendant pour l'organisation soignante. Aligner le SDSI sur ces documents ne consiste pas à citer leurs titres en introduction, mais à traduire chaque orientation en capacités du système d'information, puis en projets, puis en indicateurs partagés avec les responsables médicaux et soignants. Hors obligations réglementaires et maintien du socle — sécurité, obsolescence, continuité —, le schéma directeur n'a pas de priorités propres : ce sont celles du projet médical et du projet de soins. Une orientation qui ne se traduit par aucune capacité doit être vérifiée ; une capacité qui ne sert aucune orientation doit être justifiée par une obligation ou par le socle.

| Orientation du projet médical (exemple fictif) | Capacité du SI à construire | Projets candidats | Indicateur partagé avec la CME |
|---|---|---|---|
| Développer la chirurgie ambulatoire | Programmation, appels de la veille et du lendemain, lettre de liaison remise le jour même | Module de programmation, rappels par SMS, messagerie sécurisée | Part des lettres de liaison remises à la sortie |
| Réduire l'attente aux urgences | Vision en temps réel des lits disponibles et des sorties prévues | Gestion des lits, tableau de bord de la cellule d'ordonnancement | Durée de passage des patients hospitalisés après les urgences |
| Structurer la filière de cancérologie | Comptes rendus d'anatomopathologie structurés, préparation des RCP | Interface avec le dossier communicant de cancérologie | Délai entre biopsie et RCP |
| Renforcer le suivi ambulatoire en psychiatrie | Agenda multiprofessionnel, accès mobile au dossier en visite à domicile | Mobilité, dossier ambulatoire partagé entre CMP | Délai de premier rendez-vous en CMP |
| Coopérer avec les EHPAD du territoire | Téléexpertise, accès au DMP, messagerie sécurisée | Plateforme régionale de télémédecine, alimentation du DMP | Délai de réponse aux demandes d'avis |

Trois pratiques rendent cet alignement durable. Les deux documents partagent un horizon et un calendrier de révision : un SDSI élaboré deux ans après le projet médical arrive au moment où celui-ci se révise déjà. Chaque projet du portefeuille porte la référence de l'orientation qu'il sert, ce qui permet au comité stratégique de lire le portefeuille à travers le projet médical et de repérer les orientations orphelines comme les projets sans orientation. Les indicateurs, enfin, sont communs : la CME suit le délai entre biopsie et réunion de concertation pluridisciplinaire (RCP), pas le taux de déploiement d'une interface. Dans un GHT, le projet médical partagé joue le même rôle pour le schéma directeur du système d'information convergent, comme le montre la section consacrée à la convergence ci-dessous. Les composantes applicatives citées dans le tableau sont décrites dans la partie III, notamment au {{ch:dossier-patient-medicament}} pour le dossier patient et au {{ch:interoperabilite}} pour les échanges.

#### Élaborer le schéma directeur

L'élaboration demande en général quatre à huit mois pour un centre hospitalier, davantage pour un groupement. Une démarche éprouvée enchaîne quatre phases : lancement et cadrage (mandat de la direction, périmètre, calendrier, comité de pilotage) ; état des lieux (entretiens avec les pôles, les directions fonctionnelles, la CME, la direction des soins, le DIM, questionnaires, relevés techniques) ; construction de la cible et des scénarios ; trajectoire, chiffrage et validation. Une assistance à maîtrise d'ouvrage extérieure est utile pour animer les ateliers et apporter un regard comparatif, à condition que l'établissement garde la plume : un schéma directeur générique se reconnaît à ce qu'il ne cite aucune contrainte locale. La validation passe par les instances (directoire, avis de la CME, information des instances représentatives selon les règles locales) et la direction générale en est le commanditaire, pas la seule DSI.

#### Gouvernance et révision

Le SDSI est suivi par l'instance stratégique du SI décrite au {{ch:gouvernance-moa-moe}}. Sa feuille de route est révisée chaque année, au moment de la préparation budgétaire, pour intégrer les projets achevés, les retards, les nouvelles obligations et les financements obtenus. Une clause de révision anticipée est prévue pour les événements majeurs : cyberattaque, fusion d'établissements, changement d'éditeur imposé par un rachat, nouveau programme national. Le lien avec le plan pluriannuel d'investissement est explicite, ligne à ligne pour les grands projets ; sans lui, le schéma reste une liste de vœux que la direction financière découvre au moment de l'arbitrer.

### Converger à l'échelle du GHT

La loi n° 2016-41 du 26 janvier 2016 et le décret n° 2016-524 du 27 avril 2016 ont confié à l'établissement support de chaque groupement hospitalier de territoire la stratégie, l'optimisation et la gestion commune d'un système d'information hospitalier convergent, aux côtés d'autres fonctions mutualisées comme le département de l'information médicale de territoire et la fonction achat. Le calendrier réglementaire initial, qui fixait des échéances rapprochées pour un schéma directeur commun puis pour la convergence effective, s'est révélé très optimiste ; fin 2026, les situations restent hétérogènes d'un groupement à l'autre. La convergence ne signifie pas nécessairement une application unique partout : elle désigne une capacité à partager l'identité, l'information et les ressources au service du parcours territorial.

| Niveau | Contenu | Prérequis principal |
|---|---|---|
| Gouvernance | DSI de groupement, SDSI unique, comité commun | Convention et mandat clairs |
| Référentiels | Identité de territoire, annuaire, structures | Identitovigilance commune |
| Infrastructure | Réseau inter-sites, hébergement, sauvegarde | Débits, redondance, budget |
| Applications support | Gestion économique, RH, achats | Règles de gestion harmonisées |
| Applications cliniques | DPI commun ou dossiers interopérés | Pratiques et paramétrages alignés |

L'ordre du tableau n'est pas fortuit : converger sur le DPI avant de disposer d'un référentiel d'identité commun conduit à fusionner des doublons à grande échelle et à attribuer des documents au mauvais patient. La présence d'un établissement de santé mentale dans le groupement ajoute une difficulté propre : un DPI conçu pour le court séjour couvre souvent mal la sectorisation, l'activité ambulatoire des CMP, le suivi des mesures de soins sans consentement ou la confidentialité renforcée de certaines informations. Une convergence raisonnable peut alors porter sur les référentiels, l'infrastructure et les échanges, avec un dossier spécialisé interopéré plutôt qu'un dossier unique imposé. En territoire insulaire, les choix d'hébergement — salles locales, hébergeur présent sur l'île, hébergeur en métropole — engagent la latence, la dépendance aux câbles sous-marins et la continuité pendant un cyclone ; ils relèvent du SDSI et non d'un arbitrage technique isolé. La dimension sécurité de la convergence est traitée au {{ch:ght}}.

> **ATTENTION** — Une convergence menée au rythme d'une échéance administrative, sans prérequis d'identité ni accompagnement des équipes, produit une standardisation par le bas et des contournements durables. Mieux vaut converger lentement sur les référentiels que forcer la bascule d'un DPI.

### Construire la feuille de route par vagues

La feuille de route assemble les initiatives en capacités et en jalons. Chaque initiative fait l'objet d'une fiche courte : prérequis, dépendances, bénéfice attendu, risque réduit, charge pour les métiers, coût d'investissement et de fonctionnement, indicateur de résultat, responsable et condition d'arrêt. L'ordonnancement suit une logique de fondations : qualité de l'identité et de l'annuaire, réseau fiable, gestion des accès, sauvegardes, supervision et mécanismes d'échange précèdent presque toujours les usages avancés que sont le portail patient, l'entrepôt de données ou l'aide à la décision. La contrainte la plus souvent oubliée n'est pas budgétaire mais humaine : un pôle absorbe rarement plus d'un ou deux changements majeurs par an, et les professionnels mobilisés pour la recette ou la formation sont ceux qui soignent.

Le regroupement en vagues découle directement du graphe des dépendances. La bibliothèque standard de Python fournit un tri topologique qui fait ce travail et détecte au passage les dépendances circulaires, signe d'un plan incohérent. L'exemple suivant ajoute la charge métier estimée de chaque initiative et signale les vagues qui dépassent la capacité d'absorption retenue.

```python
from graphlib import TopologicalSorter

# initiative : (charge métier en jours, prérequis) ; valeurs fictives
INITIATIVES: dict[str, tuple[int, set[str]]] = {
    "annuaire-commun": (10, set()),
    "reseau-inter-sites": (5, set()),
    "sauvegarde-hors-ligne": (5, set()),
    "mfa-acces-distants": (25, {"annuaire-commun"}),
    "identite-territoire": (60, {"annuaire-commun"}),
    "moteur-integration": (15, {"reseau-inter-sites"}),
    "dpi-convergent": (400, {"identite-territoire", "moteur-integration"}),
    "portail-patient": (40, {"identite-territoire", "mfa-acces-distants"}),
    "entrepot-donnees": (50, {"dpi-convergent"}),
}
CAPACITE_PAR_VAGUE = 300


def vagues(initiatives: dict[str, tuple[int, set[str]]]) -> list[list[str]]:
    """Regroupe les initiatives dont tous les prérequis sont achevés."""
    tri = TopologicalSorter({nom: pre for nom, (_, pre) in initiatives.items()})
    tri.prepare()  # lève CycleError si le plan contient une boucle
    resultat: list[list[str]] = []
    while tri.is_active():
        pretes = sorted(tri.get_ready())
        resultat.append(pretes)
        tri.done(*pretes)
    return resultat


for numero, vague in enumerate(vagues(INITIATIVES)):
    charge = sum(INITIATIVES[nom][0] for nom in vague)
    alerte = "  <- capacité dépassée" if charge > CAPACITE_PAR_VAGUE else ""
    print(f"Vague {numero} ({charge} j) : {', '.join(vague)}{alerte}")
```

L'exécution produit quatre vagues et signale que la troisième, qui cumule le DPI convergent et le portail patient, dépasse la capacité retenue :

```text
Vague 0 (20 j) : annuaire-commun, reseau-inter-sites, sauvegarde-hors-ligne
Vague 1 (100 j) : identite-territoire, mfa-acces-distants, moteur-integration
Vague 2 (440 j) : dpi-convergent, portail-patient  <- capacité dépassée
Vague 3 (50 j) : entrepot-donnees
```

L'outil ne décide pas : il rend visibles les conséquences d'un choix. Face à une vague surchargée, trois réponses sont possibles : étaler (décaler le portail d'une vague), réduire le périmètre (déployer le DPI par sites successifs) ou renforcer temporairement la capacité (remplacements financés pour libérer des référents). En pratique, une vague dure de six à dix-huit mois et se clôt par une revue qui vérifie l'atteinte des résultats avant d'engager la suivante.

**Scénario fictif — GHT des Alizés.** Lors de l'élaboration de son SDSI pour 2027-2031, le GHT fictif des Alizés part d'un constat contrasté. Le Centre hospitalier des Alizés (650 lits) réclame le remplacement de son DPI, jugé lent par la CME ; l'établissement de santé mentale du groupement dispose d'un dossier spécialisé apprécié ; les deux hôpitaux de proximité utilisent un DPI vieillissant dont l'éditeur annonce la fin de maintenance dans trois ans. L'état des lieux révèle quatre annuaires distincts, un taux de doublons potentiels proche de 3 % dans les hôpitaux de proximité, des sauvegardes jamais restaurées en conditions réelles et près de la moitié des échanges inter-établissements encore réalisés par télécopie ou courriel non sécurisé (chiffres fictifs). Le comité stratégique retient une première vague de dix-huit mois consacrée à l'annuaire commun, au double facteur pour les accès distants, à la sauvegarde hors ligne et à la redondance du réseau inter-sites par deux opérateurs aux chemins physiques distincts. La deuxième vague construit le référentiel d'identité de territoire et le moteur d'intégration commun. Le DPI convergent du CHA et des hôpitaux de proximité n'arrive qu'en troisième vague, interfacé avec le dossier de santé mentale, et le portail patient est décalé d'un an. La CME a mal accepté ce report ; l'argument décisif a été la simulation de fusion des identités, qui montrait plusieurs milliers de dossiers à rapprocher manuellement avant toute bascule. Le calendrier proscrit enfin les bascules majeures d'août à octobre, au cœur de la saison cyclonique.

### Scénarios d'arbitrage

La direction n'arbitre pas une trajectoire unique, elle choisit entre des options comparées sur les mêmes critères : valeur pour les patients et les professionnels, risques réduits, obligations satisfaites, charge pour les métiers, coût complet et risques propres à chaque option. Trois scénarios praticables suffisent ; un scénario « idéal » hors de portée, présenté pour faire passer le scénario médian, décrédibilise la DSI. Le tableau suivant illustre la présentation pour le CHA, avec des montants fictifs exprimés en surcoût sur cinq ans par rapport au budget courant (ordre de grandeur, à recaler sur devis).

| Scénario | Surcoût sur 5 ans | Risques réduits | Charge métier | Risque principal |
|---|---|---|---|---|
| A — Maintien | 1,5 M€ | Faibles, socle minimal | Faible | Fin de support, crise cyber |
| B — Trajectoire par vagues | 4 M€ | Socle, identité, échanges | Moyenne, étalée | Glissement de calendrier |
| C — Remplacement accéléré | 7 M€ | Élevés à terme | Forte, concentrée | Saturation des équipes |

Le scénario de maintien n'est jamais gratuit : il doit chiffrer le coût de l'inaction, c'est-à-dire la maintenance étendue des versions obsolètes, les contournements, l'exposition à une cyberattaque et l'impossibilité de répondre aux obligations nationales. Les projets obligatoires ou qui réduisent un risque inacceptable ne se comparent pas aux projets d'opportunité sur une échelle de rentabilité ; ils forment un socle non négociable, et l'arbitrage porte sur le reste. Les méthodes de coût complet utilisées pour chiffrer chaque scénario sont présentées au {{ch:financement-cout-complet}}. La décision est consignée : scénario retenu, motifs, désaccords exprimés, risques acceptés, conditions de réexamen.

### Piloter l'avancement

Une trajectoire se pilote avec peu d'indicateurs, choisis pour couvrir à la fois l'avancement (les moyens) et les résultats (ce qui change pour les patients, les professionnels et le niveau de risque). Les indicateurs d'avancement seuls produisent l'effet « pastèque » : vert à l'extérieur, rouge à l'intérieur, parce que tous les jalons sont tenus alors que les usages ne suivent pas.

| Indicateur | Définition | Fréquence | Instance |
|---|---|---|---|
| Jalons tenus | Jalons atteints sur jalons prévus à date | Trimestrielle | Comité stratégique |
| Consommation budgétaire | Engagé et payé sur prévu, par vague | Trimestrielle | Direction financière |
| Dette résorbée | Serveurs hors support, flux non supervisés | Semestrielle | Comité SI |
| Résultat métier | Doublons créés, délai de diffusion des comptes rendus | Trimestrielle | Comité stratégique, CME |
| Charge réelle | Jours métier consommés sur jours prévus | Mensuelle | Comité de projets |
| Risques majeurs | Nombre et ancienneté des risques ouverts | Trimestrielle | Comité de sécurité |

Un glissement de calendrier est normal dans un établissement qui soigne en continu ; ce qui ne l'est pas, c'est un glissement subi et non décidé. Chaque écart significatif remonte donc avec une proposition : absorber, décaler, réduire le périmètre ou renforcer. La revue annuelle du SDSI confronte les indicateurs de résultat à la situation de référence établie lors de l'état des lieux, ce qui suppose de l'avoir mesurée à l'époque.

### Erreurs fréquentes

- **Cartographier sans fin** — exiger un inventaire exhaustif avant toute décision, au lieu de qualifier d'abord les parcours critiques.
- **Une cible catalogue** — confondre l'architecture cible avec la plaquette d'un éditeur.
- **Oublier la capacité des métiers** — planifier selon les ressources de la DSI alors que la limite réelle est le temps des soignants.
- **Ignorer la dette organisationnelle** — moderniser les serveurs sans clarifier les propriétaires des applications, des données et des habilitations.
- **Un SDSI sans fonctionnement** — financer l'investissement sans les coûts récurrents, ce qui recrée de la dette dès la mise en service.
- **Converger par le haut** — commencer la convergence du GHT par le DPI plutôt que par l'identité, l'annuaire et les échanges.
- **Ne mesurer que les jalons** — piloter des livraisons au lieu de résultats, et découvrir trop tard que le service n'est pas utilisé.

#### Liste de contrôle du schéma directeur

- [ ] Le mandat de la direction générale et le périmètre (établissement ou GHT) sont écrits.
- [ ] Les applications et flux critiques sont cartographiés, avec un niveau de confiance par fiche.
- [ ] La dette technique et organisationnelle figure dans un registre avec une option de traitement par ligne.
- [ ] Les principes d'architecture sont approuvés et une procédure de dérogation existe.
- [ ] Chaque initiative dispose d'une fiche : prérequis, bénéfice, risque réduit, charge métier, coût complet, indicateur, responsable.
- [ ] Les vagues respectent les dépendances et la capacité d'absorption des pôles.
- [ ] Trois scénarios praticables, dont le maintien chiffré, ont été présentés et la décision est consignée.
- [ ] Les coûts de fonctionnement sont inscrits au budget et les indicateurs ont une situation de référence mesurée.

### En résumé

- La cartographie sert à décider : elle se limite d'abord aux parcours critiques et indique pour chaque fiche son niveau de confiance.
- L'architecture actuelle inclut les contournements ; la cible se décrit en cinq vues et se traduit en principes opposables, avec dérogations datées.
- La dette technique et la dette organisationnelle se renforcent ; chaque ligne du registre se rembourse, se compense, se décommissionne ou s'assume formellement.
- Le schéma directeur relie les projets d'établissement au portefeuille SI sur trois à cinq ans, avec une révision annuelle adossée au budget.
- La convergence des SI de GHT commence par la gouvernance, l'identité et l'infrastructure ; la santé mentale et l'insularité justifient des choix différenciés.
- La feuille de route par vagues découle des dépendances et de la capacité d'absorption des métiers, que l'on peut rendre visibles par un simple tri topologique.
- La direction arbitre entre trois scénarios praticables, dont le maintien chiffré, en traitant les obligations et les risques inacceptables comme un socle.
- Le pilotage combine indicateurs d'avancement et de résultat, mesurés par rapport à une situation de référence.
