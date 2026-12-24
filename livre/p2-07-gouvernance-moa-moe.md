## Gouvernance du SIH, maîtrise d'ouvrage et maîtrise d'œuvre

Un système d'information hospitalier se dégrade rarement faute de technologie ; il se dégrade faute de décisions. Une interface que personne ne surveille, un module acheté mais jamais déployé, un risque connu que personne n'a formellement accepté, un projet lancé parce qu'un éditeur proposait une remise de fin d'exercice : chacun de ces symptômes trahit une question de gouvernance restée sans réponse. Ce chapitre décrit les instances qui décident et leur rythme, clarifie les notions de maîtrise d'ouvrage et de maîtrise d'œuvre et la manière dont elles se brouillent à l'hôpital, présente l'organisation de la DSI et la place du DSI, du RSSI, du médecin DIM et du DPO dans l'organigramme, situe la sécurité du SI dans ce couple, montre en quoi le schéma directeur engage l'établissement, propose une méthode de priorisation fondée sur la valeur, le risque et la capacité, puis une matrice de responsabilités détaillée. Un scénario fictif et une revue des erreurs les plus fréquentes complètent l'ensemble. Le financement est approfondi au {{ch:financement-cout-complet}} et l'évaluation de la maturité au {{ch:modeles-maturite}}.

### Gouverner : décider, arbitrer, rendre compte

La gouvernance du SIH organise les décisions relatives au système d'information : qui peut proposer, qui instruit, qui arbitre, qui finance, qui accepte le risque et qui vérifie le résultat. Elle ne se confond pas avec la direction des systèmes d'information. La DSI conçoit, construit et exploite ; la gouvernance détermine ce qui mérite d'être construit, dans quel ordre, avec quelles ressources et sous quelles conditions. Peter Weill et Jeanne Ross en ont donné en 2004 une définition devenue classique : spécifier les droits de décision et le cadre de responsabilité qui encouragent les comportements souhaitables dans l'usage de l'informatique. Les deux mots importants sont « droits » et « responsabilité » : une gouvernance qui ne dit pas qui tranche, ni qui rend compte, n'est qu'un calendrier de réunions.

La norme ISO/IEC 38500 résume le rôle de l'organe de gouvernance en trois verbes : évaluer les besoins, les propositions et les risques ; diriger, c'est-à-dire fixer des orientations, attribuer des responsabilités et approuver des plans ; surveiller la performance et la conformité. COBIT 2019, présenté au chapitre suivant, reprend cette séparation entre la gouvernance, qui fixe le cap, et le management, qui planifie, construit, exploite et mesure. À l'hôpital, la distinction a une traduction concrète : le directoire ne choisit pas un format d'échange ni une version de système d'exploitation, et la DSI ne décide pas seule si la prescription connectée aux urgences passe avant le dossier de soins infirmiers en psychiatrie.

Weill et Ross distinguent cinq domaines de décision, qui forment une bonne grille de lecture pour un établissement de santé : les principes (le rôle attendu du numérique dans le projet d'établissement), l'architecture (règles de cohérence, référentiels, standards d'échange), l'infrastructure (services partagés : réseau, hébergement, annuaire, poste de travail), les besoins applicatifs des métiers et, enfin, l'investissement et la priorisation. Pour chaque domaine, la question n'est pas « qui est compétent ? » mais « qui a le droit de trancher, après avoir consulté qui ? ». Un établissement peut confier l'architecture à la DSI sous le contrôle d'un comité, laisser l'expression des besoins aux pôles et réserver la priorisation à la direction : l'essentiel est que la répartition soit connue, écrite et respectée.

Cette gouvernance s'insère dans celle de l'établissement, présentée au {{ch:hopital-acteurs}} : directeur, directoire, conseil de surveillance, commission médicale d'établissement (CME), commission des soins infirmiers, de rééducation et médico-techniques (CSIRMT), pôles, département d'information médicale (DIM). Elle doit être proportionnée. Un centre hospitalier de 650 lits, un établissement de santé mentale organisé en secteurs et un hôpital de proximité n'ont ni les mêmes ressources ni le même volume d'arbitrages ; la même chaîne de décision peut tenir dans trois instances ou dans une seule, pourvu que chaque étape existe.

### Les instances : qui décide quoi, et à quel rythme

Une gouvernance efficace repose sur peu d'instances, chacune dotée d'un mandat écrit, d'une composition stable, d'un rythme connu et d'un livrable vérifiable. Le tableau suivant présente une configuration type pour un établissement de taille moyenne ; elle se resserre dans un petit établissement et se dédouble à l'échelle d'un groupement hospitalier de territoire (GHT).

| Instance | Composition type | Rythme | Décisions et livrables |
|---|---|---|---|
| Comité stratégique du SI | Direction, CME, soins, DAF, DSI, DIM | 2 à 4 fois par an | Priorités, budget, risques majeurs |
| Comité de portefeuille | DSI, chefs de projet, référents de pôle | Mensuel | Arbitrages courants, dépendances |
| Comité de projet | MOA, MOE, éditeur, référents | Hebdomadaire à mensuel | Avancement, recette, bascule |
| Instance d'identitovigilance | Direction, DIM, soins, admissions, DSI | Trimestriel | Règles d'identité, indicateurs |
| Comité de sécurité du SI | Direction, RSSI, DSI, DPO, qualité | Trimestriel | Risques, incidents, dérogations |
| Comité des changements | DSI, exploitants, éditeurs | Hebdomadaire | Mises en production, fenêtres |

#### Le comité stratégique du SI

Le comité stratégique relie le portefeuille numérique au projet d'établissement. Présidé par le directeur ou son adjoint, il réunit au minimum le président de la CME ou son représentant, le coordonnateur général des soins, le directeur des finances, le DSI, le médecin DIM et, à titre consultatif, le RSSI et le délégué à la protection des données (DPO). Il valide le schéma directeur et ses révisions, fixe les enveloppes, tranche entre des demandes concurrentes de pôles différents, accepte ou refuse les risques majeurs et décide des arrêts de projets. Son livrable est un relevé de décisions daté, et non un compte rendu narratif : chaque ligne indique la décision, ses motifs, le responsable, l'échéance et la condition de réexamen. Deux à quatre séances par an suffisent si le comité de portefeuille fonctionne ; un rythme plus soutenu signale en général qu'il traite des sujets qui devraient être instruits en dessous.

#### Le comité de portefeuille et les comités de projet

Le comité de portefeuille, souvent appelé comité de pilotage du SI, est l'instance de travail. Mensuel, animé par le DSI ou un responsable de portefeuille, il suit l'avancement des projets, la consommation des ressources, les dépendances et les décisions en attente, instruit les nouvelles demandes et prépare les arbitrages qui remonteront au comité stratégique. Les comités de projet, un par projet significatif, réunissent la maîtrise d'ouvrage, la maîtrise d'œuvre, l'éditeur et les référents métier ; ils pilotent le planning, la recette, la formation et la bascule, selon les principes détaillés au {{ch:conduite-projet-adoption}}. La règle de subsidiarité est simple : une décision se prend au niveau le plus bas qui dispose de l'information et de l'autorité nécessaires, et seules remontent les décisions qui engagent plusieurs pôles, dépassent une enveloppe ou modifient un risque majeur.

#### Les instances de vigilance

Deux sujets transversaux justifient des instances dédiées, parce qu'ils engagent la sécurité des patients au-delà de tout projet particulier. L'identitovigilance d'abord : le référentiel national d'identitovigilance (RNIV) demande de formaliser une instance de pilotage et une structure opérationnelle, souvent nommée cellule d'identitovigilance, qui définit les règles de création et de modification des identités, surveille doublons et collisions, valide les fusions et suit des indicateurs. Ces instances gouvernent un référentiel de données critique : elles décident, le SI applique, comme le détaille le {{ch:identite-admissions}}. La sécurité du SI ensuite : le comité de sécurité suit la cartographie des risques, les incidents, l'avancement du plan d'action, les résultats d'audit et les demandes de dérogation ; sa composition et son articulation avec la gestion des risques de l'établissement sont traitées au {{ch:rssi-organisation}}. Le comité des changements, plus technique, relève de l'exploitation mais exerce une gouvernance du quotidien : aucune mise en production n'y passe sans analyse d'impact, plan de retour arrière et accord du métier concerné.

#### S'appuyer sur les instances existantes

La tentation de créer une instance par sujet produit l'effet inverse de celui recherché : les mêmes personnes siègent partout, les ordres du jour se recouvrent, les décisions se diluent. Le comité stratégique peut être une séance périodique du directoire consacrée au numérique ; la CME peut se doter d'une sous-commission du numérique et des données qui porte la voix médicale ; la commission des usagers mérite d'être informée des services numériques destinés aux patients. À l'échelle du GHT, le comité stratégique du groupement et la direction du SI de territoire forment un étage supplémentaire, dont l'articulation avec les instances locales doit être écrite dans la convention constitutive et les règlements intérieurs, faute de quoi chaque établissement croit que l'autre décide.

> **ASTUCE** — Testez votre gouvernance avec trois décisions récentes : pour chacune, retrouvez en moins de dix minutes qui l'a prise, sur quelle instruction, avec quel risque résiduel et quelle date de réexamen. Si l'exercice échoue, le problème n'est pas l'absence d'instance mais l'absence de traçabilité.

### Maîtrise d'ouvrage et maîtrise d'œuvre

#### Origine et définitions

Les notions de maîtrise d'ouvrage et de maîtrise d'œuvre viennent du bâtiment et des travaux publics, où la loi relative à la maîtrise d'ouvrage publique de 1985, dite loi MOP, en a fixé le sens. Le maître d'ouvrage est la personne pour le compte de laquelle l'ouvrage est réalisé : il en définit le programme et l'enveloppe, le finance, le réceptionne et en devient propriétaire. Le maître d'œuvre conçoit l'ouvrage et dirige sa réalisation dans le respect du programme ; il engage sa compétence technique, pas les choix de finalité. Transposées à l'informatique, ces notions donnent une maîtrise d'ouvrage (MOA) qui exprime le besoin, fixe les objectifs et les priorités, finance, prononce la recette et assume l'usage du système, et une maîtrise d'œuvre (MOE) qui conçoit la solution, la construit ou l'intègre, la livre conforme et en garantit le fonctionnement technique.

> **NOTE** — Le couple MOA-MOE est une spécificité du vocabulaire français. Les référentiels anglophones parlent plutôt de *business owner*, de *service owner* ou de *product owner* d'un côté, d'équipe de réalisation ou de *delivery* de l'autre. Les méthodes agiles déplacent la frontière sans la supprimer : le *product owner* exerce une maîtrise d'ouvrage au quotidien, au plus près de l'équipe de réalisation.

Le couple fonctionne parce que les responsabilités sont asymétriques. La MOA répond de la pertinence : le système fait-il ce dont l'établissement a besoin ? La MOE répond de la conformité : le système fait-il ce qui a été demandé, correctement et durablement ? Lorsque l'une s'empare du rôle de l'autre, le contrôle mutuel disparaît. Une MOE qui définit le besoin livre ce qu'elle sait faire ; une MOA qui impose l'architecture ne peut plus reprocher à la MOE les défauts qui en découlent.

#### MOA stratégique, MOA opérationnelle et assistance

La MOA se décline en deux niveaux. La MOA stratégique, incarnée par un sponsor de direction, donne le mandat, garantit les moyens, arbitre les conflits et prononce les décisions irréversibles : lancement, choix de la solution, bascule, arrêt. La MOA opérationnelle, parfois dite déléguée, est portée par un chef de projet métier et des référents : elle rédige l'expression des besoins, décrit les règles de gestion, prépare et exécute la recette, organise la formation et accompagne le changement. Un pharmacien chef de projet pour la prescription connectée, une cadre de santé pour le dossier de soins, un responsable des admissions pour la gestion administrative du malade sont des MOA opérationnelles typiques. Leur temps doit être dégagé et inscrit au budget du projet ; à défaut, il est prélevé sur le soin, et c'est le projet qui cède le premier.

L'assistance à maîtrise d'ouvrage (AMOA) aide la MOA à formaliser, sans décider à sa place. Elle peut être interne, sous la forme d'une cellule de chefs de projet fonctionnels rattachée à la direction ou à la DSI, ou externe, confiée à un cabinet pour une mission ponctuelle : rédaction du cahier des charges, analyse des offres, stratégie de recette, conduite du changement. Le risque classique est la substitution : l'AMOA écrit le besoin qu'elle imagine, la MOA valide sans lire, et l'établissement découvre en recette qu'il a acheté la vision d'un consultant. Un bon contrat d'AMOA prévoit des livrables validés en atelier avec les utilisateurs et un transfert de compétences explicite vers les équipes internes.

#### Pourquoi le couple se brouille à l'hôpital

Trois particularités hospitalières compliquent ce schéma. La MOA est d'abord dispersée : un dossier patient sert des médecins, des infirmiers, des pharmaciens, des rééducateurs, des secrétaires médicales, le DIM, les admissions et la facturation, chacun avec sa logique, ses contraintes horaires et sa légitimité propre. Aucun n'est propriétaire de l'ensemble, et les arbitrages entre eux relèvent de la CME, de la direction des soins ou de la direction générale. Il faut alors une MOA plurielle, avec un chef de file désigné et un mécanisme d'arbitrage explicite, plutôt qu'une MOA fictive représentée par la seule DSI.

La MOE est ensuite fragmentée. Dans un établissement qui achète des progiciels, le véritable concepteur du produit est l'éditeur ; l'intégrateur paramètre et interface, la DSI héberge, exploite et assure le support, un hébergeur certifié opère parfois l'infrastructure. Chacun maîtrise une partie de l'œuvre, personne ne garantit l'ensemble si l'établissement n'a pas désigné un ensemblier. La DSI joue ce rôle d'intégrateur de dernier ressort, ce qui suppose des compétences d'architecture, de pilotage de fournisseurs et de recette davantage que de développement.

Il existe enfin une MOE interne souvent invisible : requêtes de restitution, interfaces maison, macros de tableurs, petits développements qui comblent un manque du progiciel. Elle rend des services réels mais concentre le risque sur une ou deux personnes et échappe aux règles de recette et de documentation. Le symptôme le plus courant de ce brouillage reste la DSI devenue MOA par défaut : faute d'interlocuteur métier disponible, elle rédige le besoin, choisit la solution, organise la recette avec quelques volontaires, puis se voit reprocher un outil inadapté. Le tableau suivant résume les configurations rencontrées.

| Configuration | MOA | MOE | Point de vigilance |
|---|---|---|---|
| Progiciel d'éditeur | Pôle ou direction métier | Éditeur, intégrateur, DSI | Ensemblier non désigné |
| Développement interne | Service demandeur | DSI | Dépendance à une personne |
| Solution en SaaS | Direction métier | Éditeur-hébergeur | Réversibilité, données |
| SI convergent de GHT | Instances du GHT | DSI de territoire | Usages locaux oubliés |
| Dispositif médical connecté | Service clinique | Biomédical, DSI, fabricant | Correctifs, réseau |
| Service numérique national | Établissement utilisateur | Opérateur national, éditeur | Intégration locale |

### Organiser la DSI et positionner les fonctions clés

La gouvernance ne se confond pas avec la DSI, mais elle dépend de la manière dont celle-ci est organisée et placée dans l'établissement. Une DSI rattachée à la seule direction financière sera jugée sur ses dépenses ; une DSI absente du comité de direction découvrira les projets médicaux au moment de les déployer. De même, un RSSI subordonné à ceux qu'il contrôle, un DIM placé sous l'autorité des services qui exploitent ses chiffres ou un DPO qui cumule des fonctions de décision affaiblissent les contre-pouvoirs que la gouvernance suppose. Le positionnement de ces fonctions est une décision de gouvernance à part entière.

#### Le rattachement du directeur des systèmes d'information

Selon la taille de l'établissement, la fonction de DSI est tenue par un membre de l'équipe de direction, un ingénieur hospitalier ou un cadre contractuel ; dans un petit établissement, par un responsable informatique qui cumule pilotage et exploitation. Le statut compte moins que deux conditions : un rattachement direct au directeur général, ou à un directeur adjoint qui en a reçu la délégation explicite, et une place au comité de direction, où se préparent les décisions qui engagent le numérique sans le dire — réorganisation d'un pôle, ouverture d'une activité, regroupement de sites. Le rattachement aux finances ou aux services techniques reste fréquent par tradition ; il réduit le SI à une ligne de dépenses ou à une infrastructure, et prive la direction d'un regard sur la faisabilité et les risques de ses propres projets.

Le DSI n'est pas pour autant membre de droit du directoire ni des instances médicales. Il y est invité lorsqu'un point le concerne, présente le schéma directeur et son bilan annuel, et rend compte des incidents majeurs. Son interlocuteur médical naturel est le président de la CME ou, de plus en plus souvent, un médecin référent du numérique désigné par la CME, parfois associé à un soignant référent désigné par la direction des soins. Ces fonctions, que les établissements anglo-saxons nomment *chief medical information officer* et *chief nursing information officer*, portent la maîtrise d'ouvrage clinique transversale : elles arbitrent entre spécialités, animent la sous-commission du numérique de la CME et défendent l'ergonomie des outils auprès de la DSI et des éditeurs.

#### L'organisation interne de la DSI

Une DSI hospitalière exerce six métiers, que les grandes structures confient à des équipes distinctes et que les petites réunissent sur quelques personnes. L'organigramme importe moins que l'existence, pour chaque métier, d'un responsable nommé et d'un suppléant.

| Métier | Missions principales | Risque s'il n'est tenu par personne |
|---|---|---|
| Projets et applications | Maîtrise d'œuvre, paramétrage, relation avec les éditeurs, maintien en condition opérationnelle | Paramétrage abandonné aux éditeurs, dépendance totale |
| Architecture, intégration et données | Cohérence d'ensemble, référentiels, moteur d'intégration, flux, entrepôts | Interfaces point à point non documentées, données incohérentes |
| Infrastructures et exploitation | Réseau, serveurs, stockage, sauvegarde, supervision, astreinte | Pannes découvertes par les utilisateurs, restaurations jamais testées |
| Support et proximité | Centre de services, techniciens de site, postes, mobilité, impression | Demandes sans réponse, contournements dans les unités |
| Sécurité opérationnelle | Correctifs, durcissement, comptes à privilèges, détection, application de la politique | Mesures décidées mais jamais appliquées |
| Pilotage et ressources | Portefeuille, budget, contrats, achats, indicateurs, compétences | Coûts récurrents ignorés, échéances contractuelles subies |

La sécurité opérationnelle relève de la DSI, qui met en œuvre les mesures ; le pilotage de la sécurité relève du RSSI, qui fixe le cadre et contrôle. Confondre les deux revient à demander au RSSI d'administrer les pare-feu qu'il doit auditer. À titre d'ordre de grandeur, le CHA fictif de ce livre fonctionne avec une trentaine d'équivalents temps plein à la DSI ({{ch:aspects-financiers-securite}}) ; un établissement de santé mentale de taille moyenne en compte souvent moins de dix, ce qui rend la mutualisation de certains métiers — architecture, sécurité, astreinte — plus réaliste que leur duplication.

#### La DSI de territoire

Depuis la loi de modernisation de notre système de santé de 2016, l'établissement support d'un GHT assure, pour le compte des établissements parties, la stratégie, l'optimisation et la gestion commune d'un système d'information hospitalier convergent (article L6132-3 du Code de la santé publique, version en vigueur à vérifier). La plupart des groupements ont donc constitué une DSI de territoire, dirigée depuis l'établissement support, qui pilote le schéma directeur commun, les marchés et les infrastructures partagées. Les équipes de proximité restent pourtant indispensables : un groupement qui centralise le support sans garder de technicien sur chaque site découvre, à la première panne de nuit, que la connaissance du réseau local, des automates et des habitudes des services est partie avec le poste supprimé. L'organisation la plus robuste distingue ce qui est mutualisé — stratégie, architecture, achats, infrastructures communes, sécurité — de ce qui reste local — proximité, connaissance des usages, premier niveau de crise —, et l'écrit dans la convention constitutive (voir {{ch:ght}}).

**Scénario fictif — GHT des Alizés.** À la création de la DSI de territoire, les deux techniciens de l'établissement de santé mentale du groupement sont rattachés à l'établissement support, et toutes les demandes transitent par le centre de services commun installé au CHA. En six mois, le délai de résolution des demandes du site double, et trois incidents de nuit restent sans réponse faute de connaissance du câblage local. La revue annuelle de la convention conduit à trois décisions : un technicien reste affecté au site et participe à l'astreinte commune ; un comité de portefeuille local, mensuel, priorise les demandes de l'établissement dans l'enveloppe commune ; le délai de résolution par site entre dans le tableau de bord de la DSI de territoire. La mutualisation est conservée ; ses angles morts sont devenus visibles.

#### Positionner le RSSI, le DIM et le DPO

Trois fonctions exercent, chacune dans son domaine, un rôle de conseil et de contrôle qui suppose une indépendance réelle vis-à-vis de ceux qu'elles conseillent. Le RSSI anime la politique de sécurité et contrôle son application ; son rattachement à la direction générale ou à la direction de la qualité et des risques, avec un lien fonctionnel fort vers la DSI, est discuté au {{ch:rssi-organisation}}. Le médecin responsable du DIM est désigné par le directeur après avis de la CME ; il traite des données nominatives couvertes par le secret médical et n'en communique à la direction que des résultats agrégés ou dépourvus de caractère identifiant. À l'échelle du groupement, la loi prévoit un département de l'information médicale de territoire, dont le médecin responsable reçoit les données nécessaires à l'analyse de l'activité des établissements parties (même article L6132-3). Le DPO, enfin, est désigné par le responsable de traitement, rend compte au plus haut niveau de la direction, ne reçoit aucune instruction pour l'exercice de ses missions et ne peut être sanctionné pour les avoir exercées (articles 37 et 38 du RGPD) ; un même délégué peut être désigné pour plusieurs organismes publics, ce qui facilite la mutualisation au sein d'un groupement.

| Fonction | Rattachement recommandé | À éviter | Instances où elle intervient |
|---|---|---|---|
| DSI | Directeur général, membre du comité de direction | Rattachement exclusif aux finances ou aux services techniques | Comité stratégique, directoire sur invitation |
| RSSI | Directeur général ou direction qualité et risques, lien fonctionnel avec la DSI | Subordination au DSI sans accès direct à la direction | Comité de sécurité, comité stratégique |
| Médecin DIM | Désigné par le directeur après avis de la CME | Dépendance envers les services qui exploitent ses données | CME, comité stratégique, identitovigilance |
| DPO | Plus haut niveau de direction | Cumul avec la direction informatique | Comité de sécurité, comité stratégique à titre consultatif |
| Médecin et soignant référents du numérique | CME et direction des soins | Référents sans temps dédié ni mandat écrit | Sous-commission numérique de la CME, comité de portefeuille |

> **ATTENTION** — Confier la fonction de DPO au DSI paraît économe ; c'est une source de conflit d'intérêts, car le DSI détermine une partie des moyens des traitements que le DPO doit contrôler en toute indépendance. Les lignes directrices européennes relatives aux délégués à la protection des données citent d'ailleurs la direction informatique parmi les fonctions en principe incompatibles. Un cumul avec la fonction de RSSI s'examine au cas par cas, en vérifiant que la même personne n'a pas à contrôler ses propres choix.

### La sécurité du SI dans le couple MOA-MOE

La sécurité ne forme pas une troisième maîtrise à côté des deux autres ; elle traverse le couple. Les besoins de sécurité d'un traitement — disponibilité, intégrité, confidentialité, preuve — sont des exigences métier : c'est la pharmacie qui sait combien de temps elle peut dispenser sans son logiciel de gestion, c'est le psychiatre qui sait quelles informations ne doivent pas circuler au-delà de l'équipe de soins. La MOA exprime ces besoins ; la MOE les traduit en mesures techniques et organisationnelles, les met en œuvre et en apporte la preuve par des tests. Le risque résiduel, une fois les mesures choisies, appartient au propriétaire du processus ou du traitement, c'est-à-dire à la MOA, sous l'autorité de la direction.

Le RSSI n'est donc ni MOA ni MOE des risques métier. S'il était MOA, les métiers lui délégueraient leurs risques et cesseraient de s'en sentir responsables : une fuite d'informations depuis un centre médico-psychologique deviendrait « un problème informatique ». S'il était MOE, il concevrait les mesures puis contrôlerait leur efficacité, ce qui ferait de lui juge et partie. Son rôle est de fournir la méthode et le cadre (politique de sécurité, échelles d'appréciation, exigences types), de conseiller la MOA et la MOE dans l'analyse, de coordonner les acteurs, de contrôler l'application et d'alerter la direction lorsqu'un risque dépasse le niveau acceptable. Le DPO occupe une position symétrique pour la protection des données : le RGPD lui confie des missions d'information, de conseil et de contrôle, exercées en toute indépendance, et non la décision de mettre en œuvre un traitement.

Le modèle dit des trois lignes, issu de l'audit interne, éclaire cette répartition. La première ligne — les métiers et la DSI — opère et maîtrise ses risques au quotidien. La deuxième — RSSI, DPO, gestion des risques, qualité — fixe le cadre, conseille et surveille. La troisième — audit interne ou externe — apporte une assurance indépendante à la direction. L'acceptation formelle du risque résiduel, que la démarche d'homologation issue du référentiel général de sécurité a diffusée dans la sphère publique, revient à une autorité de direction éclairée par la deuxième ligne, jamais à la deuxième ligne elle-même. La méthode d'appréciation et la tenue du registre des risques sont décrites au {{ch:appreciation-risques}}.

Le bris de glace dans le dossier patient illustre ce partage. La règle — qui peut accéder en urgence au dossier d'un patient hors de son équipe de soins, avec quelle justification et quel contrôle — relève de la MOA médicale, c'est-à-dire de la CME et du DIM, en lien avec la direction. Le RSSI propose les modalités de traçabilité, le circuit des contrôles a posteriori et les indicateurs ; le DPO vérifie la proportionnalité et l'information des patients et des professionnels ; la DSI et l'éditeur paramètrent et testent ; le comité de sécurité suit le résultat des contrôles. Personne ne décide seul, mais chacun sait ce qu'il décide.

> **ATTENTION** — Une fiche d'acceptation de risque signée par le RSSI ou par le DSI est un contresens : elle donne l'apparence d'une décision sans engager celui qui en subira les conséquences. L'acceptation porte la signature du propriétaire métier et, au-delà d'un seuil fixé par la politique de sécurité, celle du directeur.

### Le schéma directeur, acte de gouvernance

Le schéma directeur du système d'information est souvent présenté comme un document technique. C'est d'abord un acte de gouvernance : il engage l'établissement sur des priorités, une trajectoire et une enveloppe pour trois à cinq ans, et il rend ces engagements opposables aux demandes ultérieures. Son contenu type — diagnostic de l'existant, architecture cible, portefeuille de projets, trajectoire par vagues, ressources et budget — est détaillé au {{ch:trajectoire-schema-directeur}}. Sous l'angle de la gouvernance, quatre questions comptent davantage que le contenu lui-même.

La première est le portage : le schéma directeur est commandé par le directeur et construit avec la CME et la direction des soins, et non rédigé par la DSI pour être validé par d'autres. La deuxième est la cohérence : il décline le projet d'établissement, le projet médical et, le cas échéant, le projet médical partagé du groupement et la stratégie du SI convergent du GHT ; il intègre les programmes nationaux sans s'y réduire. La troisième est la validation : un passage en directoire, une présentation à la CME et à la CSIRMT, l'information du conseil de surveillance et le dialogue avec les représentants du personnel lorsque l'organisation du travail est touchée lui donnent une légitimité que ne confère pas une simple diffusion. La quatrième est la révision : une revue annuelle en comité stratégique réexamine les hypothèses, les coûts et les priorités ; un schéma directeur jamais révisé devient un alibi pour refuser ou pour imposer.

### Prioriser par valeur, risque et capacité

#### Trois familles de demandes

Une demande n'est pas prioritaire parce qu'elle émane d'un chef de pôle influent, d'une tutelle ou d'un éditeur pressé. La première discipline consiste à séparer trois familles. Les obligations — exigence réglementaire, fin de support d'un composant critique, correction d'une vulnérabilité grave, prérequis d'un programme national — ne se discutent pas sur le fond, seulement sur le calendrier et les moyens. Le maintien en condition opérationnelle — montées de version, renouvellement du parc, contrats de maintenance — protège l'existant. Les projets de transformation créent une valeur nouvelle. Comparer ces familles sur une même échelle de rentabilité conduit à sacrifier le socle au profit des projets visibles ; il est plus sain de réserver une enveloppe à chacune, puis de prioriser à l'intérieur de chaque enveloppe.

#### Une grille explicite

À l'intérieur d'une famille, une grille multicritère rend les arbitrages discutables, au sens noble du terme. Le tableau suivant propose des critères et des poids indicatifs ; chaque établissement les ajuste, mais il les publie avant de les appliquer.

| Critère | Question posée | Poids indicatif |
|---|---|---|
| Valeur pour les parcours | Quel effet sur la prise en charge, pour combien de patients ? | 25 % |
| Réduction de risque | Quel risque patient, de continuité ou de conformité diminue ? | 25 % |
| Valeur pour les professionnels | Quel temps, quelle double saisie évités ? | 15 % |
| Coût complet | Quel coût sur cinq ans, quelle part récurrente ? | 15 % |
| Faisabilité et prérequis | Les fondations nécessaires sont-elles en place ? | 10 % |
| Alignement stratégique | Quel lien avec le projet d'établissement ou de GHT ? | 10 % |

La note n'est qu'un support de discussion : les écarts de cotation entre évaluateurs, les désaccords et les hypothèses sont consignés avec elle. Une note élevée appuyée sur des hypothèses invérifiables vaut moins qu'une note moyenne fondée sur une mesure. Le critère de coût complet suppose que chaque demande arrive avec une estimation sur cinq ans incluant l'exploitation et la sortie, condition d'entrée au portefeuille plutôt que formalité tardive.

#### La capacité, critère oublié

Le critère le plus souvent négligé est la capacité, celle de la DSI et surtout celle des métiers. Une DSI hospitalière consacre l'essentiel de ses ressources au fonctionnement courant — support, exploitation, maintenance, sécurité — et ne dispose souvent que d'une fraction de l'ordre d'un quart à un tiers de son temps pour les projets ; cette proportion est indicative et se mesure à partir des temps réellement passés. Les référents métier sont encore plus contraints : un pharmacien, une cadre de santé ou un médecin DIM ne peuvent pas porter trois projets à la fois pendant une épidémie, une période estivale ou une visite de certification. Lancer plus de projets que la capacité ne le permet n'accélère rien : chaque projet avance plus lentement, les changements de contexte se multiplient et les mises en service arrivent sans formation. Limiter le nombre de projets actifs, à la manière des limites d'en-cours des méthodes de flux, est l'une des décisions de gouvernance les plus rentables.

#### Exemple de priorisation

**Scénario fictif.** Le comité de portefeuille du Centre hospitalier des Alizés (CHA) instruit cinq demandes pour le second semestre, avec une capacité projet estimée à 1 800 jours-homme de DSI et une contrainte forte sur la disponibilité des pharmaciens. Les notes résultent de la grille précédente, sur 100 ; les demandes des enveloppes réservées ne sont pas notées.

| Demande | Famille | Note | Charge DSI | Décision |
|---|---|---|---|---|
| Sauvegardes hors ligne | Obligation | — | 250 j | Engagée |
| Montée de version du DPI | Maintien | — | 400 j | Engagée |
| Prescription aux urgences | Transformation | 78 | 600 j | Engagée |
| Tableau de bord des lits | Transformation | 71 | 300 j | Engagée sur un pôle |
| Portail de rendez-vous | Transformation | 64 | 450 j | Reportée |

Le portail de rendez-vous est reporté non pour sa note, honorable, mais parce que la qualité des coordonnées des patients, prérequis identifié lors de l'instruction, n'est pas assurée ; le tableau de bord des lits est engagé sur un seul pôle pour tenir dans la capacité restante. Le comité motive chaque décision, en particulier le report, et fixe une date de réexamen.

#### Tracer la décision

Une décision non tracée n'existe pas : elle sera rejouée à la prochaine réunion, contestée par celui qui l'a perdue ou oubliée par celui qui l'a gagnée. Un relevé structuré, tenu dans un registre partagé, suffit à l'éviter.

```yaml
decision: DEC-2026-041
date: 2026-10-14
instance: comite-strategique-si
objet: Report du portail de rendez-vous au premier semestre 2027
motifs:
  - Taux de coordonnées patient vérifiées inférieur au seuil fixé (80 %)
  - Capacité DSI du semestre engagée sur la prescription aux urgences
responsable: directeur-adjoint-parcours
risque_residuel: Délai d'obtention des rendez-vous inchangé en consultation
condition_reexamen: Taux de coordonnées vérifiées supérieur à 80 % ou mars 2027
diffusion: [chefs-de-pole, cme, dsi]
```

### Répartir les responsabilités : une matrice RACI

La matrice RACI attribue, pour chaque activité, celui qui réalise (R), celui qui répond du résultat et tranche (A, pour *accountable*), ceux qui sont consultés avant la décision (C) et ceux qui sont informés après (I). Sa règle d'or tient en une phrase : un seul A par ligne. Deux A signifient qu'aucun ne décidera ; aucun A signifie que la décision reviendra par défaut à celui qui insiste le plus, ou à la DSI. Le tableau suivant propose une répartition type pour un projet applicatif dans un établissement public de santé ; les intitulés varient, les principes demeurent.

| Activité | R | A | C | I |
|---|---|---|---|---|
| Exprimer le besoin | Référents métier | MOA opérationnelle | DSI, RSSI, DPO | Comité de portefeuille |
| Prioriser la demande | Comité de portefeuille | Comité stratégique | Pôles, DAF | Demandeur |
| Fixer les besoins DICP | MOA opérationnelle | MOA stratégique | RSSI, DSI | Comité de sécurité |
| Choisir la solution | Groupe de projet | MOA stratégique | DSI, RSSI, DPO, achats | Instances |
| Concevoir l'architecture | DSI | DSI | Éditeur, RSSI | MOA |
| Analyser les risques | MOA et DSI | MOA stratégique | RSSI, DPO | Comité de sécurité |
| Accepter le risque résiduel | MOA stratégique | Directeur | RSSI, DPO | Comité de sécurité |
| Conduire l'AIPD | MOA opérationnelle | Responsable de traitement | DPO, RSSI | CME si concernée |
| Recetter | Référents métier | MOA opérationnelle | DSI, éditeur | Comité de projet |
| Décider la bascule | Comité de projet | MOA stratégique | DSI, soins, RSSI | Établissement |
| Exploiter le service | DSI | DSI | Éditeur | MOA |
| Attribuer les habilitations | Encadrement, DSI | Propriétaire métier | RSSI | Utilisateurs |
| Retirer l'application | DSI, archives | MOA stratégique | DPO, DIM | Utilisateurs |

Deux lignes méritent un commentaire. Le A de l'acceptation du risque résiduel est le directeur, qui représente l'établissement responsable du traitement ; le RSSI et le DPO sont consultés, leur avis est joint à la décision, mais ils ne signent pas à sa place. Le A de l'attribution des habilitations est le propriétaire métier, chef de service ou cadre, parce que lui seul sait qui doit accéder à quoi ; la DSI exécute et contrôle la cohérence, elle ne décide pas des droits d'un interne ou d'un intérimaire.

Pour chaque application critique, une fiche de gouvernance d'une page rend la matrice opérationnelle. Elle est vérifiée lors de la revue annuelle du portefeuille et à chaque changement majeur.

- [ ] Sponsor de direction et propriétaire métier nommés (des personnes, pas des services)
- [ ] Responsable technique à la DSI et suppléant désignés
- [ ] Contact fournisseur, référence du contrat, échéances de maintenance et de fin de support
- [ ] Besoins DICP validés par le propriétaire, avec date de validation
- [ ] Risques résiduels acceptés, signataire et date de réexamen
- [ ] Traitement inscrit au registre, AIPD réalisée lorsque nécessaire
- [ ] Règles d'habilitation écrites et date de la dernière revue des droits
- [ ] Mode dégradé décrit et date du dernier test
- [ ] Coût annuel connu et ligne budgétaire identifiée
- [ ] Instance d'escalade et circuit de décision en cas de crise

### Une gouvernance à la mesure d'un établissement de santé mentale

**Scénario fictif — Mangot-Vulcin.** Dans cette situation imaginée pour l'exercice, la direction d'un établissement de santé mentale constate que les demandes informatiques arrivent par toutes les voies : courriels au technicien de proximité, remarques en réunion de pôle, appels directs d'éditeurs aux médecins, achats de logiciels sur crédits de service. La petite équipe informatique traite une quarantaine de demandes ouvertes dont personne ne connaît l'ordre de priorité. Une équipe d'un centre médico-psychologique coordonne ses visites à domicile par une messagerie grand public ; une demande d'évolution du module de suivi des soins sans consentement attend depuis huit mois faute de référent médical désigné. Aucun de ces problèmes n'est technique.

La direction choisit une gouvernance légère plutôt qu'un empilement de comités. Le comité stratégique du SI devient une séance semestrielle du directoire, élargie au DIM, au responsable informatique et au RSSI mutualisé à l'échelle du territoire. Un comité de portefeuille mensuel d'une heure trente, animé par le responsable informatique avec un cadre de santé et un psychiatre désigné par la CME, instruit toutes les demandes, qui passent désormais par une fiche unique d'une page : besoin, bénéficiaires, risque, urgence, référent. Chaque secteur nomme un référent numérique, déchargé d'une demi-journée par mois. Le comité de sécurité, trimestriel, est fusionné avec la revue des risques de la direction qualité pour éviter les doublons et inscrire le risque numérique dans la cartographie générale des risques.

Six mois plus tard, toujours dans ce scénario, le portefeuille compte douze demandes actives au lieu de quarante ; les autres ont été réalisées, regroupées, refusées avec motif ou différées avec une date. L'atelier mené avec l'équipe du centre médico-psychologique a révélé que son besoin réel portait sur les alertes de planning et le partage de consignes, non sur la messagerie elle-même : la solution retenue s'appuie sur les outils sécurisés déjà disponibles et sur un ajustement du planning. L'évolution du module de soins sans consentement est engagée, avec un psychiatre comme MOA opérationnelle et le DIM consulté sur les règles de traçabilité. Le premier bénéfice mesuré n'est pas technique : c'est le délai de réponse à une demande, qui passe de plusieurs mois sans réponse à un mois au plus pour une décision motivée.

### Erreurs de gouvernance fréquentes

- **La réunionite sans décision** — des comités nombreux, des comptes rendus longs, aucune décision datée ni responsable. Le remède est le relevé de décisions et la suppression des instances qui n'en produisent pas.
- **La DSI maîtrise d'ouvrage par défaut** — faute de référent métier disponible, la DSI exprime le besoin et choisit la solution, puis porte seule l'échec d'usage. Aucun projet ne devrait démarrer sans MOA opérationnelle nommée et dotée de temps.
- **Le sponsor fantôme** — un directeur signe la lettre de mission puis disparaît ; au premier conflit entre pôles, personne n'arbitre. Le sponsor s'engage sur des points de passage précis : lancement, choix, bascule, bilan.
- **La priorité au plus influent** — l'ordre du portefeuille reflète l'accès au directeur plutôt qu'une grille publiée. Critères et poids doivent être connus avant les demandes, pas construits après pour justifier un choix.
- **Le risque accepté par personne** — une vulnérabilité connue reste ouverte des mois sans décision, ou le RSSI « accepte » à la place du métier. Tout risque résiduel a un signataire légitime et une date de réexamen.
- **Le projet sans exploitation** — le budget couvre l'achat et le déploiement, pas la maintenance, les habilitations, les montées de version ni la sortie. L'analyse en coût complet doit précéder la décision, pas la suivre.
- **La convergence décrétée** — un SI de groupement est imposé sans instance commune capable d'arbitrer entre les usages des établissements ; chacun contourne localement. La gouvernance du GHT précède la convergence technique.
- **La gouvernance de papier** — un organigramme d'instances impeccable, une charte validée, et des décisions qui continuent de se prendre dans les couloirs. Le test des trois décisions récentes révèle vite cet écart.
- **La DSI cantonnée au budget** — rattachée à la seule direction financière et absente du comité de direction, la DSI découvre les projets de l'établissement au moment de les déployer. Le DSI rend compte au directeur général et participe aux décisions qui engagent le numérique.

### En résumé

- La gouvernance du SIH attribue des droits de décision et des responsabilités : qui propose, instruit, arbitre, finance, accepte le risque et vérifie. Elle ne se confond pas avec la DSI.
- Quelques instances suffisent — comité stratégique, comité de portefeuille, comités de projet, identitovigilance, sécurité, changements — à condition d'avoir un mandat, un rythme et un relevé de décisions.
- La MOA répond de la pertinence, la MOE de la conformité ; à l'hôpital, la MOA est dispersée entre de nombreux métiers et la MOE fragmentée entre éditeur, intégrateur, DSI et hébergeur, ce qui impose un chef de file et un ensemblier désignés.
- Le DSI rend compte au directeur général et siège au comité de direction ; la DSI tient six métiers, dont la sécurité opérationnelle, distincte du pilotage de la sécurité confié au RSSI. Le médecin DIM et le DPO exercent des missions qui supposent une indépendance réelle, à préserver dans l'organigramme comme dans la DSI de territoire.
- Le RSSI n'est ni MOA ni MOE des risques métier : il fournit la méthode, conseille, coordonne et contrôle ; le risque résiduel est accepté par le propriétaire métier et, au-delà d'un seuil, par le directeur.
- Le schéma directeur est un acte de gouvernance : porté par la direction, construit avec la communauté médicale et soignante, validé par les instances et révisé chaque année.
- La priorisation sépare obligations, maintien et transformation, applique une grille publiée et respecte la capacité réelle de la DSI et des métiers.
- Une matrice RACI n'a qu'un A par ligne ; la fiche de gouvernance d'application la rend opérationnelle pour chaque service critique.
- Les erreurs les plus coûteuses sont organisationnelles : DSI maîtrise d'ouvrage par défaut, sponsor fantôme, risque accepté par personne, projet sans budget d'exploitation.
