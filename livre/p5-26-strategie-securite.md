## Repenser la stratégie de sécurité

Pendant des décennies, la sécurité du système d'information hospitalier s'est construite par sédimentation : un pare-feu acheté lors du raccordement à Internet, un antivirus généralisé après une épidémie virale, une politique de mots de passe rédigée pour un audit, une sauvegarde renforcée après la panne d'une baie de stockage. Chaque couche répondait à un événement ; aucune ne procédait d'une intention. Ce chapitre propose de remplacer cette accumulation par une stratégie : comprendre le retard historique de la sécurité, installer une culture du risque plutôt que de la peur, mener une démarche à la fois technique, organisationnelle, juridique et humaine, situer les mesures dans les couches du système, y compris celles que le modèle OSI ne décrit pas, faire des exigences externes un levier et découper le chantier en projets ordonnés. Le tableau des projets de la partie VI, avec leurs dépendances et un ordre conseillé, sert de fil conducteur au reste de l'ouvrage.

### Pourquoi la sécurité est longtemps restée au dernier rang

Il serait commode d'attribuer le retard de la sécurité hospitalière à l'inconscience des directions. L'explication est plus structurelle, et la comprendre évite de reproduire les mêmes erreurs avec de nouveaux habits.

#### Le soin d'abord, et à juste titre

Un hôpital existe pour soigner. Lorsqu'un directoire arbitre entre un échographe, deux postes d'infirmier de nuit et une sonde de détection d'intrusion, le choix spontané va vers ce qui produit un soin visible. Pendant longtemps, ce choix était rationnel : l'informatique servait d'abord la gestion (paie, admissions, facturation), et tant que prescriptions et résultats circulaient sur papier, une panne retardait des factures sans interrompre une prise en charge. La généralisation du dossier patient informatisé, de la prescription connectée, de l'imagerie numérique et des automates de biologie a inversé la situation en une quinzaine d'années, mais les représentations ont évolué plus lentement que les usages : beaucoup d'établissements sont devenus dépendants du numérique pour soigner avant d'en avoir pris acte dans leurs arbitrages.

#### Un bénéfice invisible, un coût certain

La sécurité souffre du paradoxe de la prévention : lorsqu'elle fonctionne, il ne se passe rien. Le directeur voit des factures, des contraintes pour les équipes (verrouillage de session, double authentification, interdiction des clés USB) et aucun bénéfice tangible. La sécurité incendie a connu la même trajectoire, mais elle a été rendue obligatoire, inspectée et budgétée après des catastrophes : nul ne discute plus le coût d'une porte coupe-feu. La sécurité numérique suit ce chemin avec retard, et c'est souvent l'attaque subie par un établissement voisin, plus que les recommandations, qui a déclenché les premiers budgets.

#### Une informatique morcelée et sous-dotée

La part du budget d'exploitation consacrée au SI dans les hôpitaux français est couramment estimée autour de 1,5 à 2 %, sensiblement moins que dans d'autres pays, et la sécurité n'en représentait qu'une fraction marginale. Les équipes, réduites, étaient composées de généralistes absorbés par l'exploitation quotidienne ; rares étaient les centres hospitaliers qui disposaient d'un RSSI identifié avant les années 2010. Le système lui-même était fragmenté : laboratoire, imagerie, biomédical et services techniques géraient leurs propres équipements, souvent télémaintenus par leurs fournisseurs, en dehors de toute politique commune. Chaque îlot avait sa logique, et personne n'avait la vue d'ensemble nécessaire pour hiérarchiser les risques.

#### Ce qui a fait bouger les lignes

Le tableau suivant résume les déclencheurs qui ont progressivement fait de la sécurité un sujet de direction ; leur histoire détaillée figure au {{ch:histoire-informatique-securite}}.

| Période | Déclencheur | Effet sur la sécurité |
|---|---|---|
| 2012-2017 | Programme Hôpital numérique | Premiers prérequis opposables (confidentialité, disponibilité) |
| 2016 | Obligation de signaler les incidents graves | Les incidents deviennent visibles des tutelles |
| 2017 | WannaCry et NotPetya | Les directions découvrent l'arrêt de soins par un code malveillant |
| 2018 | Application du RGPD | Responsabilité, DPO, sanctions financières |
| 2021 | Attaques de Dax et Villefranche-sur-Saône | Plan national, GHT désignés OSE |
| 2022-2024 | Corbeil-Essonnes, Versailles, Rennes, Armentières, Cannes | Crises longues, forte médiatisation |
| 2023-2027 | Programme CaRE | Financements liés à des objectifs de résilience |

### Installer une culture du risque, pas une culture de la peur

Une stratégie de sécurité qui s'appuie sur la peur obtient un budget une fois. Elle échoue ensuite, parce que la peur s'use, qu'elle produit des comportements défensifs et qu'elle éloigne les soignants de ceux qui devraient les aider.

#### Les impasses de la peur

Les présentations saturées d'images de pirates encagoulés et de rançons à sept chiffres captent l'attention d'un directoire pendant une séance. Leurs effets secondaires sont durables. Elles légitiment des interdictions brutales (blocage de tous les ports USB, fermeture de la messagerie externe) qui poussent les équipes vers des contournements pires que le risque initial : l'interne qui ne peut plus copier un compte rendu l'envoie depuis sa messagerie personnelle. Elles installent une image de sécurité policière, opposée au soin. Surtout, elles dissuadent de signaler : l'agent qui a cliqué sur un lien piégé et craint une sanction se tait, et les heures perdues avant la détection sont celles où l'attaquant progresse.

#### Emprunter à la gestion des risques associés aux soins

L'hôpital possède déjà une culture du risque mature, construite sur deux décennies de démarche qualité : déclaration des événements indésirables, comités de retour d'expérience, revues de morbi-mortalité, analyses de causes approfondies, vigilances sanitaires (pharmacovigilance, hémovigilance, matériovigilance, identitovigilance). La sécurité numérique gagne à s'y insérer plutôt qu'à construire un circuit parallèle. Un message suspect, une erreur de destinataire, un poste resté ouvert ou un accès inhabituel peuvent passer par les mêmes canaux de signalement et être analysés selon les mêmes principes de culture juste : distinguer l'erreur, qui appelle un apprentissage, le comportement à risque, qui appelle un accompagnement, et l'imprudence délibérée, seule à relever d'une sanction. Parler de cybervigilance comme d'une vigilance parmi d'autres n'est pas un artifice : c'est inscrire la sécurité dans un vocabulaire que la communauté médicale et soignante connaît et respecte.

#### Parler le langage des conséquences

Une vulnérabilité notée 9,8 sur l'échelle CVSS ne dit rien à un chef de pôle. « Si ce serveur est compromis, le bloc perd l'accès aux plannings opératoires pendant trois jours » lui parle immédiatement. La culture du risque passe par cette traduction systématique des événements techniques en impacts sur les soins, les personnes et les missions, développée au {{ch:dicp-risque}}. Elle se mesure : taux de signalement lors des campagnes d'hameçonnage simulé (plus révélateur que le taux de clic), délai entre un incident et son signalement, nombre de retours d'expérience partagés, participation des services cliniques aux exercices.

> **ATTENTION** — Une campagne d'hameçonnage simulé qui publie les noms des « cliqueurs » ou déclenche des sanctions détruit en une semaine la confiance construite en deux ans. Mesurez par service, jamais par personne, et valorisez celles et ceux qui signalent.

### Une démarche globale, à plusieurs dimensions

La sécurité échoue rarement par manque de technologie ; elle échoue parce qu'une de ses dimensions a été oubliée. Une démarche globale traite simultanément la technique, l'organisation, le droit et l'humain, et s'assure que chacune est financée dans la durée.

| Dimension | Objet | Porteurs principaux | Livrable type |
|---|---|---|---|
| Technique | Architecture, configurations, outils | DSI, prestataires | Dossier d'architecture, matrice de flux |
| Organisationnelle | Rôles, processus, instances | Direction, RSSI | PSSI, procédures, RACI |
| Juridique | Obligations, contrats, preuves | Juridique, DPO, achats | Registre, clauses, plan d'assurance sécurité |
| Humaine | Compétences, comportements | DRH, encadrement, RSSI | Plan de sensibilisation, charte |
| Économique | Financement pluriannuel | Direction financière | Plan d'investissement et de fonctionnement |

Prenons une mesure en apparence purement technique : imposer une authentification multifacteur pour tous les accès distants. Sur le plan technique, il faut une passerelle compatible, un second facteur (application d'authentification, clé de sécurité physique ou, pour certains usages, carte CPS) et une intégration avec l'annuaire. Sur le plan organisationnel, il faut un processus d'enrôlement, une procédure pour le facteur perdu en pleine nuit et une règle pour les accès des fournisseurs : qui valide, pour combien de temps. Sur le plan juridique, la charte informatique et les contrats de télémaintenance doivent être mis à jour, et les instances représentatives du personnel informées si les modalités de travail changent. Sur le plan humain, trois cents utilisateurs nomades doivent être formés et le support doit absorber le pic d'appels des premières semaines. Sur le plan économique, licences et jetons s'inscrivent dans un budget de fonctionnement récurrent. Qu'une seule de ces dimensions manque, et le dispositif est contourné : une passerelle irréprochable dont la procédure de secours consiste à réactiver un compte générique sans second facteur n'a rien sécurisé.

### Situer la sécurité dans les couches du système, et au-dessus

Le modèle OSI, présenté au {{ch:architecture-technique-osi}}, décompose un échange en sept couches, du câble à l'application. Il fournit une grille utile pour vérifier qu'aucun étage n'est laissé sans protection, à condition de le prolonger : les informaticiens parlent par dérision d'une « couche 8 » pour désigner l'utilisateur et d'une « couche 9 » pour l'organisation et ses décisions. La plaisanterie dit une vérité stratégique : c'est à ces étages que la plupart des attaques réussissent et que la plupart des risques sont décidés.

| Couche | Objets hospitaliers | Porteur principal | Projets concernés |
|---|---|---|---|
| 1 Physique | Salles, câblage, énergie, climatisation | Services techniques, DSI | {{ch:pca-pra}} |
| 2 Liaison | Commutateurs, VLAN, Wi-Fi | Équipe réseau | {{ch:securite-reseau}} |
| 3-4 Réseau, transport | Routage, filtrage, VPN | Équipe réseau | {{ch:bloc-acces}} |
| 5-6 Session, présentation | TLS, formats, certificats | DSI, éditeurs | {{ch:chiffrement}} |
| 7 Application | DPI, PACS, annuaire, messagerie | Éditeurs, DSI, métiers | {{ch:iam}}, {{ch:traces-journalisation}} |
| 8 Humain | Clics, mots de passe, postes ouverts | Encadrement, RSSI | {{ch:authentification-mots-de-passe}} |
| 9 Organisation | Décisions, contrats, budgets | Direction | {{ch:smsi}}, {{ch:audits-conformite}} |

Historiquement, l'essentiel des budgets s'est concentré sur les couches 3 et 4 : le pare-feu périmétrique incarnait la sécurité. Or les attaques qui ont paralysé des hôpitaux ces dernières années ont rarement forcé un pare-feu ; elles ont emprunté des identifiants volés, un accès distant sans second facteur, un compte d'administration partagé, la connexion d'un prestataire ou un serveur exposé et non corrigé. La leçon est double. D'abord, la défense doit être répartie en profondeur : chaque couche suppose que la précédente a cédé. Ensuite, les couches humaine et organisationnelle ne sont pas des annexes de la technique, car c'est là que se décident la séparation des comptes d'administration, le délai de correction accepté ou la tolérance aux accès génériques. Au-delà même de la couche 9 s'étend l'écosystème : fournisseurs, sous-traitants de rang 2, établissements partenaires du GHT et services numériques nationaux, dont la sécurité conditionne la vôtre sans que vous en ayez la maîtrise directe.

### Des exigences qui s'additionnent

Le RSSI hospitalier de 2026 ne manque pas de prescripteurs. Les exigences viennent de sources de plus en plus nombreuses, qui se recouvrent partiellement et demandent chacune leurs preuves.

#### Le législateur et les tutelles

Le RGPD impose une sécurité appropriée au risque et la notification des violations à la CNIL sous 72 heures. Le Code de la santé publique oblige à signaler les incidents graves de sécurité des SI (art. L1111-8-2, décret du 12 septembre 2016) et encadre l'hébergement des données de santé, dont le référentiel HDS a été révisé en 2024 avec une période de transition dont le calendrier doit être vérifié. Les GHT désignés opérateurs de services essentiels depuis 2021 appliquent les règles de sécurité prises en application de la directive NIS. La directive NIS 2 élargit ce périmètre et renforce la responsabilité des dirigeants ; sa transposition française, portée par le projet de loi relatif à la résilience des infrastructures critiques et au renforcement de la cybersécurité, doit être vérifiée à la date de lecture, de même que ses textes d'application. La certification HAS comporte des attentes sur la sécurité du SI et la gestion de crise, et la certification des comptes s'appuie sur des contrôles généraux informatiques. Le détail de ces textes figure au {{ch:cadre-juridique}}.

#### Les financeurs et les assureurs

Les programmes nationaux conditionnent une part de leurs financements à l'atteinte d'objectifs : Hôpital numérique avec ses prérequis, le Ségur du numérique avec ses cibles d'usage, le programme CaRE avec des objectifs de résilience (exposition sur Internet, annuaires, sauvegardes, exercices de crise ; découpage et calendrier à vérifier). Ces conditions orientent les priorités plus efficacement qu'une recommandation. Lorsque l'établissement est assuré contre le risque cyber, le questionnaire de souscription est devenu un audit déguisé : authentification multifacteur, sauvegardes déconnectées, détection sur les terminaux, plan de réponse à incident. Primes et franchises ont nettement augmenté depuis le début des années 2020, et une loi de 2023 conditionne l'indemnisation des pertes consécutives à une cyberattaque au dépôt d'une plainte dans un délai court (72 heures, à vérifier dans la version en vigueur).

#### Les partenaires, les patients et les fournisseurs

Le GHT attend une politique commune ; les services nationaux (DMP, MSSanté, Pro Santé Connect) imposent leurs conditions de raccordement ; les patients exercent leurs droits, y compris sur les traces de consultation de leur dossier depuis l'arrêt de la CJUE du 22 juin 2023 ; le Cyber Resilience Act fera progressivement peser de nouvelles obligations sur les fabricants de produits numériques, ce qui modifiera les clauses d'achat.

| Source | Exigence typique | Preuve attendue |
|---|---|---|
| RGPD, CNIL | Sécurité appropriée, notification | Registre, AIPD, journal des violations |
| Code de la santé publique | Signalement, hébergement HDS | Déclarations, certificats d'hébergeurs |
| NIS, NIS 2 | Règles de sécurité, notification | Politique, audits, homologations |
| HAS, certification des comptes | Sécurité du SI, contrôles généraux | Preuves en visite, tests d'habilitations |
| Programmes nationaux | Objectifs de résilience | Indicateurs déclarés, attestations |
| Assureurs | MFA, sauvegardes hors ligne, EDR | Questionnaire, attestations signées |

### Faire de la contrainte normative un levier

L'empilement des exigences produit une fatigue de conformité : chaque prescripteur envoie son questionnaire, chaque audit réclame ses preuves dans son format, et l'équipe sécurité passe plus de temps à démontrer qu'à protéger. Subir cette pression est une impasse ; l'utiliser est une stratégie.

Le premier levier est l'argumentation. Une exigence externe datée et opposable pèse plus lourd dans un arbitrage budgétaire que la meilleure analyse interne : « l'assureur exigera la double authentification au renouvellement de juin » obtient ce que « la double authentification est une bonne pratique » n'obtenait pas. Le deuxième levier est le calendrier : les échéances réglementaires et les fenêtres de financement donnent un rythme à la feuille de route et protègent les projets de sécurité des reports successifs. Le troisième est la mutualisation des preuves : une exigence, un contrôle, plusieurs preuves. La double authentification des comptes d'administration répond à la fois à une mesure d'authentification sécurisée de l'annexe A d'ISO/IEC 27001, aux règles applicables aux opérateurs régulés, au questionnaire de l'assureur, aux objectifs d'un programme national et aux attentes d'un visiteur de la HAS ; elle doit être décrite une fois, prouvée une fois et citée partout. Le choix d'un référentiel pivot, discuté au {{ch:corpus-normatif}}, organise cette correspondance. Le quatrième levier est l'achat : inscrire les exigences dans les cahiers des charges transfère une partie de l'effort de conformité vers les fournisseurs (voir {{ch:domaines-connexes}}).

Le levier a sa limite, qu'il faut garder en vue : la conformité n'est pas la sécurité. Un auditeur examine des documents et des échantillons ; un attaquant examine des configurations. Un établissement peut cocher toutes les cases d'un questionnaire et conserver un compte de service doté de droits d'administrateur de domaine dont le mot de passe n'a pas changé depuis dix ans. La conformité est un plancher et un instrument de pilotage, non une destination. Une certification ISO/IEC 27001 sur un périmètre restreint, décrite au {{ch:certification-iso27001}}, illustre bien ce bon usage : elle sert moins à afficher un certificat qu'à installer des habitudes de management (revue de direction, audits internes, suivi des actions) que le système de management décrit au {{ch:smsi}} étend ensuite.

> **NOTE** — Tenez un tableau unique de correspondance entre vos mesures de sécurité et les exigences de chaque prescripteur. Il permet de répondre à un nouveau questionnaire en quelques heures, de repérer les exigences orphelines et de montrer à la direction qu'un même investissement satisfait plusieurs obligations.

### Découper le chantier en projets

Une stratégie qui reste au niveau des principes ne protège rien. Elle doit se traduire en projets dotés d'un périmètre, d'un responsable, d'un budget, d'un calendrier et d'un critère d'achèvement, puis en un ordre de réalisation qui tient compte des dépendances, du risque et de la capacité réelle des équipes.

#### Socle, gains rapides et projets structurants

Trois familles de travaux coexistent. Le socle regroupe les mesures d'hygiène sans lesquelles rien ne tient : inventaire du parc et des applications, correctifs, séparation des comptes d'administration, sauvegarde isolée, authentification forte sur les accès exposés. Le guide d'hygiène informatique de l'ANSSI et ses 42 mesures en donnent une bonne liste de départ. Les gains rapides sont des actions de moins de trois mois, peu coûteuses, qui réduisent fortement l'exposition : fermer les services publiés sur Internet sans justification, désactiver les comptes inactifs, retirer les droits d'administration locale des postes, produire une copie de sauvegarde hors ligne, imprimer l'annuaire de crise, tester la restauration du dossier patient. Les projets structurants, enfin, durent de douze à trente-six mois, mobilisent plusieurs directions et des budgets d'investissement : gestion des identités, segmentation du réseau, plan de continuité, centre de détection, hébergement certifié. Les gains rapides achètent du temps ; ils ne remplacent pas les projets structurants, et une feuille de route qui n'en contient que des premiers s'épuise en dix-huit mois.

#### Les projets de la partie VI et leurs dépendances

La partie VI consacre un chapitre à chacun des grands projets de sécurité. Le tableau suivant indique, pour chacun, ses prérequis principaux, la vague dans laquelle il peut démarrer et une durée indicative pour un établissement de taille moyenne. La cartographie applicative (voir {{ch:cartographie-applicative}}) est un prérequis commun à tous et n'est pas répétée.

| Projet | Prérequis principaux | Vague | Durée indicative |
|---|---|---|---|
| Sauvegarde ({{ch:sauvegarde-restauration}}) | Inventaire des applications | 0 | 3 à 9 mois |
| Bloc d'accès ({{ch:bloc-acces}}) | Inventaire des expositions | 0 | 3 à 12 mois |
| Parc ({{ch:securisation-parc}}) | Inventaire du parc | 0 | 12 mois, puis continu |
| Incidents et crise ({{ch:incidents-crise}}) | Annuaire de crise | 0 | 3 à 6 mois, puis exercices |
| Audits ({{ch:audits-conformite}}) | Aucun, transverse | 0 | Programme pluriannuel |
| Identités et accès ({{ch:iam}}) | Parc, annuaire assaini | 1 | 12 à 30 mois |
| Réseau ({{ch:securite-reseau}}) | Bloc d'accès, matrice de flux | 1 | 12 à 36 mois |
| Détection ({{ch:antivirale-detection}}) | Parc maîtrisé | 1 | 6 à 18 mois |
| Archivage ({{ch:archivage}}) | Sauvegarde | 1 | 12 à 24 mois |
| Traces ({{ch:traces-journalisation}}) | Identités, horloges | 2 | 12 à 24 mois |
| Chiffrement ({{ch:chiffrement}}) | Identités, parc | 2 | 6 à 18 mois |
| Hébergement ({{ch:hebergement-hds-cloud}}) | Identités, bloc d'accès | 2 | Selon contrats |
| PCA-PRA ({{ch:pca-pra}}) | Sauvegarde, réseau, bilan d'impact | 2 | 18 à 36 mois |

Ces dépendances se justifient. La gestion des identités suppose un annuaire assaini et des postes maîtrisés, faute de quoi l'on automatise le désordre. Les traces n'ont de valeur probante que si les comptes sont nominatifs et les horloges synchronisées. Le chiffrement des postes et des bases exige une gestion des clés adossée à une infrastructure d'identités fiable. Un plan de reprise ne peut promettre un délai de redémarrage que si les sauvegardes sont restaurables et le réseau capable d'isoler un site sinistré. À l'inverse, la sauvegarde, la réduction de l'exposition sur Internet, l'hygiène du parc et la préparation à la crise n'attendent rien : ce sont elles qui réduisent le plus vite le risque d'un rançongiciel paralysant.

#### Calculer des vagues à partir des dépendances

Lorsque le portefeuille grossit, avec les sous-projets et les projets applicatifs qui ont eux aussi des prérequis de sécurité, l'ordonnancement à la main devient fragile. Un tri topologique, disponible dans la bibliothèque standard de Python, regroupe les projets en vagues dont tous les prérequis sont achevés et détecte les dépendances circulaires.

```python
from graphlib import TopologicalSorter

DEPENDANCES: dict[str, set[str]] = {
    "sauvegarde-restauration": set(),
    "bloc-acces": set(),
    "securisation-parc": set(),
    "incidents-crise": set(),
    "audits-conformite": set(),
    "iam": {"securisation-parc"},
    "securite-reseau": {"bloc-acces"},
    "antivirale-detection": {"securisation-parc"},
    "archivage": {"sauvegarde-restauration"},
    "traces-journalisation": {"iam", "securisation-parc"},
    "chiffrement": {"iam", "securisation-parc"},
    "hebergement-hds-cloud": {"iam", "bloc-acces"},
    "pca-pra": {"sauvegarde-restauration", "securite-reseau"},
}


def vagues(dependances: dict[str, set[str]]) -> list[list[str]]:
    """Regroupe les projets en vagues dont tous les prérequis sont achevés."""
    tri = TopologicalSorter(dependances)
    tri.prepare()  # lève graphlib.CycleError si deux projets s'attendent
    resultat: list[list[str]] = []
    while tri.is_active():
        prets = sorted(tri.get_ready())
        resultat.append(prets)
        tri.done(*prets)
    return resultat


if __name__ == "__main__":
    for numero, projets in enumerate(vagues(DEPENDANCES)):
        print(f"Vague {numero} : {', '.join(projets)}")
```

L'exécution produit trois vagues : la vague 0 réunit les audits, le bloc d'accès, la crise, la sauvegarde et le parc ; la vague 1 la détection, l'archivage, les identités et le réseau ; la vague 2 le chiffrement, l'hébergement, le plan de continuité et les traces. Le résultat est un plancher logique, non un planning : il dit ce qui peut démarrer, pas ce qui doit démarrer.

#### Ajuster l'ordre au risque, au financement et au territoire

Plusieurs considérations corrigent l'ordre purement logique. Le risque d'abord : un établissement dont les postes sont dépourvus de tout outil de détection avancée avancera la détection au tout début de la vague 1, quitte à la déployer en mode d'observation sur un parc imparfaitement inventorié. Les projets ont ensuite une part organisationnelle qui démarre bien avant leur part technique : le bilan d'impact sur l'activité et les procédures dégradées sur papier du plan de continuité commencent en vague 0, même si la réplication entre deux salles relève de la vague 2. Le financement déplace aussi des projets : une fenêtre de financement national justifie d'avancer un chantier éligible si les prérequis sont réunis. Le territoire compte : dans un établissement insulaire exposé aux cyclones et dépendant de câbles sous-marins, la continuité et les liaisons de secours remontent naturellement dans les priorités. Le GHT enfin peut imposer son rythme, par exemple lorsque la convergence des annuaires est conduite au niveau du groupement (voir {{ch:ght}}). Le chiffrage de ces projets est détaillé au {{ch:aspects-financiers-securite}}.

> **ASTUCE** — Limitez le nombre de projets structurants menés de front : deux ou trois pour une équipe d'une dizaine de personnes. Au-delà, tous avancent lentement, aucun ne s'achève et les gains rapides eux-mêmes ne sont plus maintenus.

### Scénario : une stratégie en trois vagues

**Scénario fictif.** Au printemps, un établissement voisin du Centre hospitalier des Alizés (CHA, MCO de 650 lits) subit un rançongiciel qui le contraint à fonctionner en mode dégradé pendant plusieurs semaines. Le directeur du CHA demande au RSSI, en poste depuis un an, « un plan pour que cela ne nous arrive pas », à présenter au directoire sous trois semaines. La tentation est forte de répondre par une liste d'achats ; le RSSI choisit de produire une note stratégique de six pages. Il commence par un diagnostic rapide, conduit en dix jours avec l'équipe d'exploitation : quatorze services publiés sur Internet, dont deux sans authentification forte ; des sauvegardes administrées depuis le même domaine que la production, donc chiffrables par un attaquant devenu administrateur ; un quart des postes encore dotés de droits d'administration locale ; aucun exercice de crise depuis trois ans. Il traduit chaque constat en conséquence pour les soins : perte simultanée du dossier patient, de l'imagerie et de la biologie, sans copie restaurable garantie.

La note propose trois vagues. La vague 0, sur six mois, réunit des gains rapides (fermeture de huit expositions inutiles, double authentification sur les six autres, retrait des droits locaux, copie de sauvegarde hors ligne, test de restauration du dossier patient) et le volet organisationnel du plan de continuité avec les pôles urgences, bloc et psychiatrie. La vague 1, jusqu'au dix-huitième mois, engage la détection sur les terminaux avec une surveillance externalisée, la refonte de l'annuaire selon un modèle d'administration en tiers et la segmentation entre réseaux administratif, clinique et biomédical. La vague 2 porte la gestion des identités, que la refonte de l'annuaire devait précéder, la centralisation des traces et la seconde salle informatique. Le budget est présenté en ordres de grandeur, à recaler sur devis : environ 1,9 M€ d'investissement sur trois ans et un fonctionnement annuel de sécurité porté à environ 450 k€, soit près de 8 % d'un budget SI de l'ordre de 5,5 M€, dans la fourchette de 5 à 10 % couramment recommandée. Le directoire valide la vague 0 sans débat, demande un chiffrage plus fin de la vague 2 et institue un suivi semestriel. Ce qui a emporté la décision n'est pas la peur, mais la lisibilité du plan : chaque euro était rattaché à une conséquence évitée pour les patients.

### Pièges et points de contrôle

#### Erreurs fréquentes

- **Stratégie catalogue** — Une liste de produits à acheter n'est pas une stratégie ; sans objectifs de risque ni dépendances, les outils s'empilent sans se compléter.
- **Peur comme moteur** — Le budget obtenu sous le coup d'une attaque voisine n'est pas reconduit l'année suivante ; seule une trajectoire argumentée tient dans la durée.
- **Dimension oubliée** — Un projet technique sans procédure, sans formation ou sans clause contractuelle est contourné dans les semaines qui suivent sa mise en service.
- **Conformité de façade** — Des preuves produites pour l'auditeur, sans effet sur les configurations réelles, rassurent la direction et laissent intact le risque.
- **Dépendances ignorées** — Centraliser des traces de comptes génériques ou chiffrer sans gestion de clés produit des dispositifs coûteux et inutiles.
- **Plan sans fonctionnement** — Financer l'investissement sans le fonctionnement récurrent (licences, surveillance, personnel) prépare l'abandon silencieux des outils.

#### Liste de contrôle

- [ ] La stratégie est rédigée, validée par la direction et révisée au moins une fois par an.
- [ ] Chaque objectif de sécurité est exprimé en conséquence évitée pour les soins ou les personnes.
- [ ] Les signalements d'incidents passent par un canal connu, sans sanction de l'erreur de bonne foi.
- [ ] Chaque projet couvre les dimensions technique, organisationnelle, juridique, humaine et économique.
- [ ] Un tableau unique relie les mesures aux exigences des différents prescripteurs.
- [ ] Le portefeuille distingue socle, gains rapides et projets structurants.
- [ ] Les dépendances entre projets sont explicites et l'ordre des vagues est justifié.
- [ ] Le budget couvre investissement et fonctionnement sur au moins trois ans.

### En résumé

- La sécurité est arrivée tard à l'hôpital pour des raisons structurelles : priorité légitime au soin, bénéfice invisible, informatique morcelée et sous-dotée.
- Une culture du risque, adossée aux vigilances et à la culture juste déjà présentes à l'hôpital, est plus durable qu'une culture de la peur.
- Toute mesure de sécurité combine des dimensions technique, organisationnelle, juridique, humaine et économique ; en oublier une suffit à la faire contourner.
- Le modèle OSI aide à répartir la défense en profondeur, à condition d'y ajouter l'humain, l'organisation et l'écosystème de fournisseurs.
- Les exigences des législateurs, tutelles, financeurs, assureurs et partenaires s'additionnent ; un référentiel pivot et des preuves mutualisées évitent la fatigue de conformité.
- La conformité est un levier d'argumentation et de calendrier, pas une fin : un attaquant examine des configurations, non des documents.
- Le chantier se découpe en socle, gains rapides et projets structurants, ordonnés en vagues selon leurs dépendances, puis ajustés au risque, au financement et au territoire.
