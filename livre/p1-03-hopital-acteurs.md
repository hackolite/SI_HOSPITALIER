## L'hôpital, ses acteurs et ses décisions

Un système d'information hospitalier (SIH) ne se comprend pas en commençant par son organigramme ni par son catalogue d'applications. Il faut d'abord comprendre l'hôpital — ce qu'il doit faire, pour qui, dans quelles conditions et sous quels contrôles —, puis relier ses missions aux décisions qui organisent les soins et aux équipes qui les mettent en œuvre. Le {{ch:sih-fondamentaux}} a montré ce qui distingue un SIH du système d'information (SI) d'une entreprise ; ce chapitre en tire les conséquences pratiques. Il traite successivement des missions et statuts, de la délimitation de l'établissement, des spécificités hospitalières, des acteurs et de leurs attentes, des acteurs du numérique, des instances et de la santé mentale, avant d'illustrer un arbitrage entre attentes concurrentes.

### Les missions de l'hôpital

Le Code de la santé publique (CSP) assigne des missions communes aux établissements de santé, quel que soit leur statut (article L6111-1) : diagnostic, surveillance et traitement, prévention et éducation à la santé, coordination avec la ville et le médico-social. Les champs d'activité structurent aussi les autorisations, les financements et les recueils de données : médecine, chirurgie et obstétrique (MCO) pour le court séjour ; soins médicaux et de réadaptation (SMR), qui ont remplacé les soins de suite et de réadaptation ; psychiatrie, largement ambulatoire ; hospitalisation à domicile (HAD), y compris en établissement médico-social ; soins de longue durée, pour des personnes très dépendantes nécessitant une surveillance médicale constante.

S'y ajoutent des missions transversales : accueil des urgences à toute heure dans les établissements autorisés, en lien avec le service d'aide médicale urgente (SAMU) et les structures mobiles d'urgence et de réanimation (SMUR), et participation à la permanence des soins ; formation des médecins, pharmaciens, sages-femmes et paramédicaux avec les universités et les instituts de formation, notamment dans les centres hospitaliers universitaires (CHU), qui portent aussi une grande part de la recherche clinique ; coordination, enfin, avec la ville, les autres établissements et le médico-social. L'hôpital est un nœud d'échanges, non un système fermé.

Trois familles de statuts coexistent. Les établissements publics de santé comprennent notamment les CHU et les centres hospitaliers, dont certains sont spécialisés en psychiatrie. Le secteur privé à but non lucratif (associations, fondations, mutuelles) comprend notamment les établissements de santé privés d'intérêt collectif (ESPIC), catégorie créée par la loi « hôpital, patients, santé et territoires » (HPST) du 21 juillet 2009. Dans les cliniques privées à but lucratif, les outils de l'établissement côtoient souvent ceux des cabinets libéraux. Le statut influe sur les achats, la comptabilité, la gestion des personnels et les instances. Pour comparer deux établissements à partir du panorama annuel de la direction de la recherche, des études, de l'évaluation et des statistiques (DREES), il faut en outre vérifier ce que l'on compte : sites géographiques ou entités juridiques, lits d'hospitalisation complète ou places à temps partiel.

La loi du 26 janvier 2016 de modernisation de notre système de santé a rétabli le service public hospitalier (articles L6112-1 et suivants du CSP, à vérifier), assuré par les établissements publics, les hôpitaux des armées et les établissements privés habilités, dont les ESPIC. Il garantit notamment un accueil adapté, la permanence de l'accueil et de la prise en charge ou l'orientation vers un autre établissement, l'égal accès à des soins de qualité et l'absence de dépassement des tarifs. Pour le SIH, cela suppose de créer un dossier pour une personne sans pièce d'identité ou incapable de communiquer ({{ch:identite-admissions}}), de fonctionner la nuit comme le jour et de ne pas faire d'un service en ligne la seule porte d'entrée.

| Mission | Ce qu'elle attend du SI | Exemple |
|---|---|---|
| Court séjour (MCO) | Information immédiate, prescription sécurisée | Résultat critique signalé au prescripteur |
| SMR, longue durée | Suivi au long cours | Grille d'autonomie reprise d'une évaluation à l'autre |
| Psychiatrie | Continuité hôpital-ambulatoire, échéances légales | Certificats d'une mesure sans consentement |
| HAD | Accès hors les murs, mode déconnecté | Plan de soins consultable sans réseau |
| Urgences, permanence des soins | Disponibilité permanente, identités provisoires | Dossier d'un patient inconscient non identifié |
| Prévention, éducation | Programmes suivis, rappels | Relance en éducation thérapeutique |
| Enseignement, recherche | Droits encadrés, données réutilisables | Saisie d'un étudiant validée par son tuteur |
| Coordination | Échanges sécurisés, documents normalisés | Lettre de liaison reçue par le médecin traitant |

### Délimiter l'établissement avant de cartographier

Le terme « hôpital » recouvre des réalités différentes. Un établissement public de santé a une personnalité juridique, une direction et des instances propres. Il peut exploiter plusieurs sites et exercer des activités soumises à autorisation. Un groupement hospitalier de territoire (GHT) organise une coopération entre établissements, sans les fondre en une seule entité juridique. L'établissement support assure certaines fonctions mutualisées prévues par les textes et la convention constitutive ; chaque établissement conserve les responsabilités qui ne lui ont pas été transférées (voir {{ch:ght}}). Un groupement de coopération sanitaire, un prestataire ou une structure médico-sociale relèvent encore d'autres cadres.

Avant un projet, noter séparément : le responsable de l'activité, le responsable du traitement de données, l'exploitant de l'application, l'hébergeur, les établissements concernés et les partenaires destinataires. Le nom figurant sur un écran ou un contrat ne suffit pas à établir ces rôles. Les conventions, délégations, autorisations, contrats et textes applicables doivent être examinés par les fonctions compétentes ({{ch:cadre-juridique}}).

| Niveau | Question de cadrage | Exemple de preuve |
|---|---|---|
| Établissement juridique | Qui porte l'activité et décide ? | Statuts, délégations, autorisations |
| Site ou unité | Où le processus est-il réalisé ? | Organisation, procédures locales |
| Groupement | Quelles fonctions sont mutualisées ? | Convention constitutive, décisions |
| Partenaire | Quelles informations et quels services sont échangés ? | Convention, contrat, fiche de flux |
| Fournisseur | Qui exploite, maintient ou héberge ? | Contrat, annexes de sécurité, certification applicable |

Une carte d'organisation est donc une hypothèse de travail à valider, et non une preuve de responsabilité. Dans le cas Mangot-Vulcin, le livre emploie le Centre Hospitalier Maurice Despinoy comme contexte pédagogique ; il ne décrit pas l'organisation réelle de l'établissement.

### Ce que les spécificités hospitalières imposent au SI

Le {{ch:sih-fondamentaux}} a comparé l'hôpital à une entreprise de services ; le tableau suivant traduit ces différences en règles de conception, d'exploitation et de support.

| Spécificité | Conséquence pour la conception | Conséquence pour l'exploitation et le support |
|---|---|---|
| Criticité vitale | Auteur, heure et statut visibles ; alertes hiérarchisées | Règles cliniques modifiées sous validation médicale ; incidents qualifiés selon l'effet sur le patient |
| Continuité 24 h sur 24 | Redondance des fonctions critiques, mode dégradé | Interventions hors relèves, astreinte, support fournisseur la nuit |
| Diversité des métiers | Vues par métier, référents en recette | Formation par métier, support qui connaît le soin |
| Mobilité, postes partagés | Terminaux mobiles, codes-barres, session rapide | Réseau sans fil supervisé, parc mobile géré |
| Rotation des personnels | Prise en main rapide, aide contextuelle | Comptes prêts avant l'arrivée, droits à échéance |
| Multisites, territoire | Référentiels communs, fonctionnement local en cas de coupure | Supervision par site, pièces de proximité |
| Soin, enseignement, recherche | Usages distingués dans les droits et les traces | Comptes d'étudiants encadrés, extractions instruites |
| Densité réglementaire | Traçabilité, durées de conservation, formats nationaux | Preuves conservées, documentation prête pour les contrôles |

La criticité vitale change la nature de l'erreur : une allergie non affichée ou un résultat rattaché au mauvais dossier exposent le patient autant qu'un geste mal exécuté. D'où trois réflexes : réserver les alertes bloquantes aux situations graves, sous peine de les voir ignorées ; traiter toute modification d'une règle clinique comme un changement à impact patient, validé par le responsable médical et testé sur des cas connus ; déclarer comme événement indésirable tout dysfonctionnement qui a causé ou aurait pu causer un dommage.

Il n'existe pas de fenêtre de maintenance naturelle, et la continuité ne se résume pas à la disponibilité des serveurs. Les relèves concentrent transmissions et consultations de dossiers ; la nuit et le week-end, les effectifs sont réduits, sans secrétariat ni encadrement de proximité, et reposent sur des astreintes. La question décisive pour le support est donc : qui répond à 4 h 10 un samedi, avec quels accès, quelle documentation et quelle escalade ? Une astreinte informatique sans support fournisseur la nuit ne fait que déplacer l'attente, et une procédure dégradée rangée dans le système en panne ne sert à rien ({{ch:pca-pra}}).

Mobilité et rotation se combinent. Saisir au lit plutôt qu'en fin de poste supprime bien des erreurs de retranscription, si l'équipement suit : terminaux en nombre suffisant, batteries qui tiennent une garde, couverture radio, matériel compatible avec le bionettoyage ; un poste partagé exige un changement de session en quelques secondes ({{ch:iam}}). Or les internes changent de stage chaque semestre, en mai et en novembre, et intérimaires et étudiants se succèdent : un outil qui exige deux jours de formation est inutilisable pour une part notable des utilisateurs. Les comptes se créent donc avant l'arrivée, à partir des listes des affaires médicales, des ressources humaines et des instituts de formation ({{ch:conduite-projet-adoption}}).

Un établissement multisite, a fortiori un GHT, doit reconnaître le même patient partout et laisser chaque site travailler si le réseau tombe ; en Martinique, la saison cyclonique et les délais d'approvisionnement pèsent en outre sur les liaisons et les pièces. Dans un CHU, l'usage de recherche passe par une gouvernance des données ({{ch:donnees-pilotage}}).

> **ASTUCE** — Tenez un calendrier des périodes sensibles — changements de semestre, congés d'été, épidémies hivernales, saison cyclonique, visite de certification — et confrontez-y chaque mise en production importante.

### Les acteurs de l'établissement et leurs attentes

L'hôpital rassemble des communautés professionnelles qui n'ont ni la même formation, ni le même statut, ni le même rapport au numérique. Pour constituer un groupe de projet, le répertoire des métiers de la fonction publique hospitalière est un point de départ. Il ne remplace pas l'observation du travail décrite au {{ch:parcours-travail-reel}} : deux infirmiers d'une même unité peuvent avoir des besoins différents selon qu'ils assurent les entrées de jour ou la surveillance de nuit.

#### Le corps médical

Les praticiens hospitaliers, recrutés par concours national, forment le socle des équipes médicales publiques. Les hospitalo-universitaires soignent, enseignent et cherchent, entre hôpital et université. Des praticiens contractuels complètent les effectifs. Les internes exercent par délégation et sous la responsabilité d'un praticien ; en fin de cursus, la réforme du troisième cycle leur a donné le statut de docteur junior, plus autonome mais encadré. Des médecins libéraux interviennent à l'hôpital public sous contrat et forment l'essentiel du corps médical des cliniques. Le CSP range aussi parmi les professions médicales les sages-femmes et les chirurgiens-dentistes, les pharmaciens relevant des professions de la pharmacie ; la commission médicale d'établissement (CME) les représente tous.

Leurs attentes : une information synthétique et fiable, antériorités comprises ; une prescription rapide et sûre, avec une aide qui n'interrompt qu'à bon escient ; des courriers sans ressaisie ; un accès en mobilité, y compris en astreinte ; une aide au codage plutôt que des relances ; un accès encadré aux données pour la recherche. Le pharmacien attend des prescriptions structurées ; la sage-femme, un dossier qui suive la grossesse jusqu'au post-partum.

#### Les professions paramédicales et de soins

Les auxiliaires médicaux, au sens du livre III de la quatrième partie du CSP, comprennent notamment les infirmiers — y compris de bloc opératoire, anesthésistes, puériculteurs et en pratique avancée —, masseurs-kinésithérapeutes, ergothérapeutes, psychomotriciens, orthophonistes, diététiciens, manipulateurs d'électroradiologie médicale et techniciens de laboratoire médical. Les aides-soignants et les auxiliaires de puériculture relèvent du même livre sans être des auxiliaires médicaux. Les préparateurs en pharmacie hospitalière relèvent des professions de la pharmacie. Les psychologues, dont le titre est protégé par la loi, ne sont ni des auxiliaires médicaux ni une profession de santé au sens de cette quatrième partie, pas plus que les assistants de service social ou les éducateurs ; leur rôle, central en psychiatrie, appelle des droits d'accès conformes à leur fonction réelle. Les cadres de santé encadrent unités et pôles, sous l'autorité de la direction des soins.

Au plus près du patient et en continu, ces professionnels attendent un plan de soins à jour, des transmissions lisibles, une traçabilité au lit par lecture du bracelet et du médicament, un terminal mobile disponible, des alertes rares mais pertinentes et un temps de saisie qui ne prélève pas sur le soin. La nuit, une équipe réduite doit retrouver sans aide ce que le jour a organisé. Les cadres y ajoutent la gestion des lits, des plannings et des événements indésirables.

#### Les fonctions administratives

Les admissions et la facturation créent l'identité et la venue, vérifient la couverture sociale et facturent ; les secrétariats médicaux tiennent agendas et courriers. Les ressources humaines et les affaires médicales savent qui arrive, part ou change de fonction, ce dont dépendent les habilitations. Finances, achats, qualité et gestion des risques complètent l'ensemble. Le département d'information médicale (DIM) et ses techniciens de l'information médicale organisent le programme de médicalisation des systèmes d'information (PMSI) et le recueil d'informations médicalisé en psychiatrie (RIM-P). Toutes attendent des référentiels fiables, des flux automatisés et des contrôles à la source ; leur irritant typique est de corriger en aval une erreur commise en amont, comme une facture rejetée pour une identité mal saisie.

#### Les fonctions techniques et logistiques

L'ingénierie biomédicale gère les dispositifs médicaux : inventaire, maintenance, contribution à la matériovigilance, télémaintenance des fabricants. Les services techniques exploitent bâtiments, énergie et gestion technique du bâtiment (GTB) ; logistique, restauration et sécurité dépendent elles aussi d'informations issues du soin, comme les régimes prescrits. La direction des systèmes d'information (DSI) appartient à cette famille. Tous attendent des inventaires fiables, une gestion de maintenance assistée par ordinateur (GMAO), une supervision, une télémaintenance encadrée et des interventions planifiées avec les unités ; leur irritant est de découvrir trop tard un projet qui les touche ({{ch:infrastructures-dm}}).

#### Les patients, les partenaires et les tutelles

Le patient attend une information claire, des services en ligne fiables, l'accès à ses documents, l'exercice simple de ses droits ({{ch:cadre-juridique}}) et une accessibilité adaptée au handicap, à la langue et à l'aisance numérique. Un proche qui l'aide dans ses démarches n'a pas pour autant accès à son dossier. Même un simple rappel de rendez-vous peut révéler une hospitalisation : il faut vérifier avec le patient le destinataire et le canal. Les partenaires — médecins et infirmiers libéraux, établissements, structures médico-sociales — attendent des documents normalisés et transmis à temps, par messagerie sécurisée de santé ou dans le dossier médical partagé ({{ch:interoperabilite}}). Les tutelles attendent des données complètes, exactes et vérifiables.

| Organisme | Rôle vis-à-vis de l'établissement | Ce qu'il attend du SI |
|---|---|---|
| Agence régionale de santé (ARS) | Planification, autorisations, contractualisation, gestion de crise | Indicateurs, remontées d'activité et de capacités |
| Assurance maladie | Financement, contrôle de la facturation | Factures conformes, dossier médical partagé alimenté |
| Agence technique de l'information sur l'hospitalisation (ATIH) | Recueils d'activité, nomenclatures | PMSI et RIM-P complets, transmis à temps |
| Haute Autorité de santé (HAS) | Certification, indicateurs de qualité | Traçabilité, indicateurs calculés |

Le tableau suivant récapitule ces attentes ; ses indicateurs, à adapter, ne mesurent jamais la performance individuelle.

| Acteur | Attentes principales | Irritants fréquents | Indicateur de satisfaction ou d'usage |
|---|---|---|---|
| Praticien senior | Synthèse immédiate, prescription sûre | Clics, alertes non pertinentes | Délai d'envoi des courriers de sortie |
| Interne, docteur junior | Accès opérationnel dès le premier jour | Compte non prêt, droits incomplets | Comptes actifs le premier jour du semestre |
| Pharmacien | Prescriptions structurées | Texte libre, ruptures d'interface | Prescriptions analysées sous 24 h |
| Infirmier, aide-soignant | Plan de soins à jour, traçabilité au lit | Double saisie, terminal indisponible | Soins tracés au lit en temps réel |
| Cadre de santé | État des lits fiable | Exports manuels | Délai de mise à jour de l'état des lits |
| Admissions, facturation | Identités fiables, factures sans rejet | Doublons, corrections en aval | Taux de rejet des factures |
| DIM | Dossiers complets à la sortie | Documents manquants | Exhaustivité du codage le mois suivant |
| Ingénierie biomédicale | Inventaire, télémaintenance encadrée | Équipement connecté sans concertation | Dispositifs connectés inventoriés |
| Patient, proches | Information, documents, discrétion | Messages ambigus, documents absents | Réclamations liées au numérique |
| Médecin de ville | Courrier rapide et lisible | Courrier tardif | Délai entre sortie et réception du courrier |

#### Des attentes qui se contredisent

Ces attentes ne sont pas toutes compatibles. Rapidité et sécurité s'opposent : une confirmation ou une authentification renforcée protègent, mais chaque seconde ajoutée se multiplie par des milliers de gestes quotidiens, et une mesure trop coûteuse finit contournée. Structuration et texte libre s'opposent : codage, pilotage, recherche et aide à la décision réclament des données structurées, quand le clinicien a besoin du récit et de la nuance. Partage et confidentialité s'opposent : la continuité des soins exige que l'information circule, le secret qu'elle ne parvienne qu'à ceux qui participent à la prise en charge. S'y ajoutent l'harmonisation du groupement face aux pratiques locales, et le pilotage face au temps soignant.

Ni le paramétrage par défaut ni la voix la plus forte ne doivent trancher ces tensions. On commence par les mesurer : temps de saisie, risque évité, qualité des données. On distingue ensuite l'avis de la décision. La CME éclaire le choix d'une règle clinique ; la commission des soins infirmiers, de rééducation et médico-techniques (CSIRMT) donne son avis sur l'organisation des soins ; le comité de portefeuille arbitre les moyens dans les limites de son mandat. Enfin, on teste une solution qui réponde aux deux besoins : un changement rapide de session par badge personnel peut, par exemple, éviter de laisser une session ouverte au nom d'un collègue. La décision est consignée avec une date de réexamen.

### Les acteurs du numérique et le partage des décisions

Au-delà des attentes de chacun, le SIH fonctionne grâce à une chaîne de responsabilités. La direction générale porte les missions, arbitre les moyens et accepte les risques relevant de sa responsabilité. Les directions fonctionnelles organisent les ressources humaines, les finances, les achats, la qualité, la logistique et les fonctions administratives. La communauté médicale et la direction des soins contribuent aux choix qui touchent aux prises en charge. Les cadres et professionnels décrivent le travail réel, les exceptions et les conséquences d'une panne.

La DSI conçoit ou fait concevoir les services numériques, organise leur intégration et leur exploitation, et pilote les fournisseurs techniques. Le responsable de la sécurité des systèmes d'information (RSSI) anime la politique de sécurité, conseille sur les risques et suit les contrôles ; il ne se substitue pas à la direction qui décide du risque résiduel. Le délégué à la protection des données (DPO) conseille et contrôle les obligations relatives aux données personnelles, sans devenir propriétaire des traitements. Le DIM apporte son expertise sur le codage, les données d'activité et leur qualité. La pharmacie, les laboratoires, l'imagerie, le biomédical, les archives et les admissions portent des responsabilités spécialisées. L'organisation de la DSI et le positionnement de ces fonctions dans l'organigramme sont traités au {{ch:gouvernance-moa-moe}}, le rôle du RSSI au {{ch:rssi-organisation}}.

| Acteur | Contribution attendue | Décision qu'il ne doit pas porter seul |
|---|---|---|
| Direction | Priorités, ressources, arbitrages et acceptation du risque | Choix clinique sans avis médical |
| Responsables médicaux et soignants | Règles de prise en charge, sécurité et validation d'usage | Arbitrage technique hors expertise |
| DSI | Architecture, intégration, exploitation et support | Acceptation durable d'un risque majeur |
| RSSI | Conseil, analyse, contrôles et suivi des incidents | Acceptation du risque à la place de la direction |
| DPO | Conseil et contrôle indépendant sur la protection des données | Décision métier ou autorisation juridique générale |
| DIM et responsables de données | Sens, qualité, codage et usages autorisés | Réutilisation sans finalité ni gouvernance |
| Fournisseur | Engagements contractuels et opérations convenues | Décision de traitement réservée au responsable compétent |

Ces fonctions peuvent être mutualisées, regroupées ou exercées à temps partiel. L'important est que les responsabilités soient attribuées, connues et soutenues par un temps et des moyens réalistes.

### Les instances de l'établissement et la place du numérique

Dans un établissement public de santé, le pouvoir de décision suit un schéma fixé par le CSP et plusieurs fois remanié : la loi HPST a créé le directoire et le conseil de surveillance ; une ordonnance du 17 mars 2021 et la loi du 26 avril 2021 visant à améliorer le système de santé par la confiance et la simplification ont renforcé la CME et le service (version en vigueur à vérifier). Le directeur conduit la politique générale, représente l'établissement, ordonne les dépenses et exerce son autorité sur le personnel, dans le respect de l'indépendance professionnelle des praticiens ; c'est à lui, ou à son délégataire, d'accepter les risques résiduels, numériques compris.

Le directoire, présidé par le directeur, associe notamment les présidents de la CME et de la CSIRMT. Il approuve le projet médical, prépare le projet d'établissement et conseille le directeur. Le conseil de surveillance, qui associe élus, représentants des personnels, personnalités qualifiées et représentants des usagers, se prononce sur la stratégie et contrôle la gestion. La CME contribue à la politique de qualité et de sécurité des soins et au projet médical, avec des sous-commissions dédiées, par exemple, au médicament ou au numérique. La CSIRMT est consultée sur l'organisation et la qualité des soins. La commission des usagers (CDU) veille au respect des droits des usagers et examine les réclamations.

La loi du 6 août 2019 de transformation de la fonction publique a refondu les instances représentatives du personnel. Le comité social d'établissement (CSE) et, lorsqu'elle existe, sa formation spécialisée en matière de santé, de sécurité et de conditions de travail ont repris les attributions du comité technique d'établissement (CTE) et du comité d'hygiène, de sécurité et des conditions de travail (CHSCT). Lorsqu'une nouvelle technologie modifie l'organisation ou les conditions de travail, le chef de projet vérifie avec les ressources humaines quelle instance consulter, sur quel dossier et à quel moment. Les pôles d'activité portent les priorités de leurs services ; le groupement ajoute ses propres instances ({{ch:ght}}).

| Instance | Ce qu'on lui soumet en matière de numérique | Nature |
|---|---|---|
| Directoire | Schéma directeur, investissements, arbitrages entre pôles, risques majeurs | Concertation avant décision du directeur |
| Conseil de surveillance | Volet numérique du projet d'établissement, risque numérique | Délibération, information |
| CME et sous-commission du numérique | Dossier patient, règles d'accès, paramétrages à impact clinique | Avis, validation médicale |
| CSIRMT | Dossier de soins, transmissions, équipement mobile, charge de saisie | Avis |
| CDU | Services en ligne, réclamations et incidents touchant des patients | Information, recommandations |
| CSE et formation spécialisée | Nouvelles technologies, charte informatique, contrôle de l'activité | Consultation |
| Pôles | Priorités, référents, calendrier de déploiement | Contrat et revue de pôle |

Saisie au cadrage, une instance oriente le projet ; saisie à la veille du déploiement, elle ne peut qu'approuver ou bloquer. L'information du conseil de surveillance sur le risque numérique et la consultation sur la charte informatique sont détaillées au {{ch:rssi-organisation}} et au {{ch:cadre-juridique}}.

#### Des instances pour décider, pas seulement informer

La gouvernance numérique ajoute ses propres comités, dont la composition et le rythme sont détaillés au {{ch:gouvernance-moa-moe}}. Une instance stratégique relie les objectifs de l'établissement au portefeuille numérique, arbitre les priorités et suit les risques importants. Un comité opérationnel coordonne les projets, changements, dépendances et incidents récurrents. Des groupes métier précisent les besoins et les critères de recette. Les modalités exactes dépendent de la taille et de la gouvernance locale ; multiplier les comités sans mandat clair ralentit les décisions au lieu de les améliorer.

Chaque instance devrait avoir un mandat écrit, un responsable, des membres représentatifs, un calendrier, des décisions attendues et un registre d'actions. Un compte rendu utile distingue décision, responsable, échéance, condition et point à réexaminer. Les sujets urgents ont une voie d'escalade qui n'attend pas la prochaine réunion.

**Scénario fictif.** Un projet propose de rendre accessibles des documents de sortie à plusieurs équipes. Le comité métier confirme les informations nécessaires et les situations d'exception ; le DPO conseille sur la finalité, l'information des personnes et les règles de partage ; la DSI étudie les flux et les habilitations ; le RSSI examine les risques et contrôles ; la direction tranche le financement et les risques résiduels. Le fournisseur démontre les fonctions, mais ne décide ni des destinataires légitimes ni des règles de conservation.

La gouvernance numérique se relie aux autres instances sans les remplacer. Un changement de procédure de soin peut relever des instances médicales et de soins ; une analyse de risques implique le RSSI et les responsables métier ; un traitement de données doit être inscrit et encadré par les personnes compétentes. Les décisions qui dépassent le mandat d'un comité sont remontées au bon niveau.

### Particularités d'un établissement de santé mentale

La psychiatrie publique est organisée depuis les années 1960 en secteurs : chacun dessert une aire géographique et assure, avec une même équipe, prévention, soins et suivi, à l'hôpital comme en ambulatoire ; des intersecteurs font de même pour les enfants et les adolescents. Un établissement spécialisé gère ainsi des unités d'hospitalisation, des hôpitaux de jour, des centres médico-psychologiques (CMP), pivots du secteur, des centres d'accueil thérapeutique à temps partiel (CATTP) et des équipes mobiles, en coopération avec le médico-social dans le cadre du projet territorial de santé mentale (PTSM). Professionnels, dossiers et outils ne relèvent pas toujours d'une même entité, et la dispersion des sites comme le travail à domicile imposent des outils mobiles, parfois hors connexion.

Les soins sans consentement ajoutent une dimension juridique propre. L'admission à la demande d'un tiers, en cas de péril imminent ou sur décision du représentant de l'État entraîne des certificats médicaux à échéances fixes, des décisions du directeur ou des arrêtés préfectoraux et la notification de ses droits au patient. Le maintien de l'hospitalisation complète est soumis au contrôle d'un magistrat du siège du tribunal judiciaire (article L3211-12-1 du CSP). L'isolement et la contention sont encadrés et tracés dans un registre. Le SIH doit relier ces pièces à la mesure, calculer les échéances et alerter avant leur dépassement, qui peut entraîner la mainlevée ({{ch:dossier-patient-medicament}}), et distinguer tiers demandeur, personne de confiance, personne à prévenir et représentant légal ({{ch:identite-admissions}}).

Le partage d'informations dépend de la finalité, de la participation à la prise en charge, de la nécessité des données et des règles applicables à la situation. Il n'est pas automatique du seul fait qu'un professionnel travaille dans l'établissement ou dans un GHT. Les responsables médicaux, le DPO et le service juridique examinent les cas complexes, notamment les échanges avec des intervenants extérieurs, les situations de mineurs et les mesures de soins sans consentement. Les règles détaillées figurent au {{ch:cadre-juridique}} et, pour les droits d'accès, au {{ch:iam}}.

> **ATTENTION** — Un organigramme ne crée pas à lui seul un droit d'accès. Les habilitations doivent suivre les fonctions réellement exercées, être limitées au besoin d'en connaître et faire l'objet d'une revue.

### Quand le pilotage alourdit le soin : un arbitrage

**Scénario fictif.** Au Centre hospitalier des Alizés (CHA), les directions des soins et des finances veulent répartir chaque matin la suppléance selon un indicateur de charge en soins. Le projet ajoute au dossier de soins un formulaire de 38 items par patient et par poste, obligatoire pour clôturer les transmissions. Trois semaines plus tard, les cadres de nuit alertent : en médecine, où deux infirmiers prennent en charge vingt-huit patients, chacun saisit environ 25 minutes de plus par nuit. Certains notent leurs transmissions sur papier pour les ressaisir avant la relève de 6 h 45 ; une observation sur un patient agité, restée sur une feuille, échappe à l'équipe du matin : un événement indésirable est déclaré.

Le coordonnateur général des soins saisit la CSIRMT. Deux cadres et un référent de la DSI observent d'abord trois nuits ({{ch:parcours-travail-reel}}) : sur les 38 items, 17 existent déjà dans le dossier et 9 seulement entrent dans le calcul de l'indicateur. La CSIRMT juge la charge disproportionnée et le contournement dangereux ; la direction des finances rappelle l'utilité de l'indicateur. Le comité de portefeuille, compétent pour les paramétrages, arbitre le mois suivant.

La décision DEC-2026-058, consignée au registre, retient quatre mesures : seuls les 9 items utiles restent obligatoires ; ceux que le dossier connaît déjà sont préremplis ; le formulaire ne bloque plus la clôture des transmissions ; contrôle de gestion, direction des soins et DSI étudient le calcul automatique de l'indicateur. Un réexamen est prévu si la complétude de l'indicateur passe sous 85 %. Trois mois plus tard, le surcroît de saisie est ramené à environ 5 minutes par nuit, les notes papier ont disparu et l'indicateur est complet à 93 %, ce que la direction des finances juge suffisant.

Les deux attentes étaient légitimes ; l'erreur était d'imposer l'indicateur sans en mesurer le coût la nuit. L'arbitrage a suivi les règles énoncées plus haut : mesurer, recueillir l'avis de ceux qui supportent le coût, faire décider l'instance qui détient le mandat, réutiliser plutôt que ressaisir.

### Erreurs fréquentes

- **Partir de l'organigramme** — Déduire responsabilités et droits d'accès de la hiérarchie, sans vérifier fonctions réelles et délégations.
- **Confondre établissement, site et groupement** — Contractualiser ou déclarer un traitement pour la mauvaise entité.
- **Concevoir pour « l'utilisateur »** — Imaginer un utilisateur moyen, alors que médecin, aide-soignant, secrétaire et patient ont des attentes différentes.
- **Tester aux heures ouvrées** — Oublier la relève, la nuit et le week-end.
- **Mal classer les professions** — Assimiler psychologues ou travailleurs sociaux à des auxiliaires médicaux, ou donner aux aides-soignants les droits des infirmiers.
- **Saisir les instances trop tard** — Découvrir à la veille du déploiement qu'il fallait l'avis de la CME, de la CSIRMT ou du CSE.
- **Imposer une saisie au nom du pilotage** — Ajouter des champs obligatoires au soin sans mesurer le temps consommé ni chercher les données existantes.

### Liste de contrôle

- [ ] Le périmètre distingue établissement juridique, sites, groupement, partenaires et fournisseurs, preuves à l'appui.
- [ ] Chaque famille d'acteurs concernée participe aux ateliers et à la recette.
- [ ] La relève, la nuit et le week-end sont couverts par la conception, la recette et le support.
- [ ] Internes, intérimaires et étudiants ont un compte et une formation avant leur premier jour.
- [ ] Les instances à saisir figurent dans le planning dès le cadrage.
- [ ] Chaque tension entre attentes est mesurée, arbitrée par l'instance compétente et datée pour réexamen.
- [ ] Les rôles de la DSI, du RSSI, du DPO, du DIM et des fournisseurs sont attribués, et aucun ne décide seul hors de son mandat.
- [ ] En santé mentale, le partage avec les partenaires et le suivi des échéances des soins sans consentement sont validés.

### En résumé

L'hôpital soigne, accueille à toute heure, prévient, forme, cherche et coordonne, sous des statuts différents et, pour le service public hospitalier, avec des obligations d'accueil, de permanence et d'égal accès. Avant de cartographier, il faut délimiter l'établissement, ses sites, son groupement, ses partenaires et ses fournisseurs, puis traduire les spécificités hospitalières en exigences : support qui répond la nuit, sessions rapides, comptes prêts avant l'arrivée des internes.

Les acteurs ont des attentes légitimes et souvent contradictoires. Le SIH est gouverné par une chaîne de responsabilités, pas par la seule DSI : chaque tension se mesure, s'arbitre dans l'instance compétente — directoire, CME, CSIRMT, CDU, CSE, pôles ou comités du numérique — et se trace avec une date de réexamen. La santé mentale y ajoute sectorisation, mobilité des équipes et soins sans consentement.
