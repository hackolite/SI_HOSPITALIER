## Brève histoire de l'informatique et de la sécurité hospitalières

L'informatique hospitalière n'est pas née d'un projet d'ensemble. Elle s'est construite par couches successives, chacune portée par une technologie, une préoccupation dominante et une politique publique, et aucune n'a entièrement remplacé la précédente. La sécurité a suivi une trajectoire parallèle : d'abord affaire de salle machine, puis de périmètre réseau, puis de comptes et de correctifs, elle est devenue une question de gouvernance, de chaîne d'approvisionnement et de résilience. Ce chapitre retrace ces strates, parce qu'elles expliquent la plupart des difficultés actuelles : des modèles de sécurité pensés pour des époques différentes coexistent dans le même SIH, et chaque strate garde les hypothèses de confiance de son temps. Les dates sont des repères ; les détails juridiques et techniques sont repris dans les chapitres concernés.

### L'ère centralisée : gérer avant de soigner

Dans les années 1960 et 1970, l'informatique est une ressource rare, chère et centralisée. Un grand système installé dans une salle climatisée exécute des traitements par lots, souvent la nuit, à partir de données saisies sur cartes perforées puis sur des terminaux passifs : un écran et un clavier, sans capacité de calcul propre, reliés à l'ordinateur central. Peu d'hôpitaux peuvent s'offrir une telle installation. La mutualisation s'impose donc très tôt : centres régionaux d'informatique hospitalière, syndicats interhospitaliers et centres de calcul partagés développent des applications communes et les exploitent pour le compte de plusieurs établissements. Cette tradition de mutualisation, aujourd'hui reprise par les groupements hospitaliers de territoire (GHT) et les structures régionales d'appui, est plus ancienne qu'on ne le croit.

Les premières applications sont des applications de gestion, pour des raisons simples : les processus sont répétitifs, volumineux, régis par des règles stables, et leur automatisation produit un gain mesurable. La paie des agents, la comptabilité, les approvisionnements et surtout la gestion administrative des malades — admissions, mouvements, facturation des frais de séjour — sont informatisés les premiers. Le financement au prix de journée impose de compter les journées et de facturer les organismes payeurs ; l'ordinateur est d'abord une machine à compter. Les données médicales restent sur papier, dans des dossiers propres à chaque service, et les rares applications cliniques concernent les domaines qui produisent déjà des nombres, comme la biologie, où les automates poussent à informatiser la production et la transmission des résultats.

L'information médicale entre dans le SI par le pilotage plutôt que par le soin. Le programme de médicalisation des systèmes d'information (PMSI), expérimenté dans les années 1980 et généralisé au cours des années 1990, impose de décrire l'activité par des diagnostics et des actes codés, regroupés en groupes homogènes de malades. Il crée les départements d'information médicale et installe un lien durable entre codage, financement et système d'information, que la tarification à l'activité (T2A), introduite à partir de 2004, renforcera encore. Beaucoup de conventions actuelles — codes de structure, identifiants de séjour, traitements nocturnes, découpage des unités fonctionnelles — sont des héritages directs de cette période.

La sécurité de l'ère centralisée est d'abord physique et organisationnelle. Les données sont concentrées dans un lieu unique ; protéger ce lieu, c'est protéger l'essentiel. Le contrôle d'accès à la salle machine, la séparation entre les opérateurs et les développeurs, les sauvegardes sur bandes conservées hors site et la reprise après panne forment le cœur du dispositif. Les menaces redoutées sont l'incendie, la panne, l'erreur de manipulation et la fraude interne. La confidentialité tient largement à l'isolement : peu de personnes accèdent au système, et aucune connexion ne le relie à l'extérieur. C'est pourtant la crainte des grands fichiers centralisés qui donne naissance au cadre français de protection des données : la révélation, en 1974, d'un projet d'interconnexion de fichiers administratifs conduit à la loi n° 78-17 du 6 janvier 1978 et à la création de la CNIL. Le risque perçu n'était pas l'attaque, mais le pouvoir que donne la concentration de l'information.

### L'informatique ouverte : micro-ordinateurs, réseaux, Web et mobilité

Le micro-ordinateur, qui se diffuse au début des années 1980, décentralise la capacité de calcul. Les services se dotent de traitements de texte et de tableurs, et quelques médecins développent leurs propres bases de données pour un registre, une consultation spécialisée ou une recherche. Ces outils locaux répondent à des besoins que l'informatique centrale ne couvre pas ; ils inaugurent aussi l'informatique de l'ombre, dont les tableurs critiques d'aujourd'hui sont les descendants.

À la fin des années 1980 et au cours des années 1990, l'architecture client-serveur s'impose : une interface graphique sur le poste de travail, une base de données sur un serveur départemental. Les applications de spécialité se multiplient — laboratoire, imagerie, pharmacie, bloc opératoire, urgences, anesthésie — choisies service par service, souvent auprès d'éditeurs différents. Les réseaux locaux Ethernet et le protocole TCP/IP deviennent la norme et relient ces îlots. La question de l'échange entre applications devient centrale, et les standards apparaissent : HL7 est fondé en 1987 pour les messages cliniques et administratifs, DICOM est publié en 1993 pour l'imagerie médicale, le format HPRIM structure en France l'échange des résultats de biologie, et l'initiative IHE, lancée en 1998, définit des profils d'intégration qui précisent comment combiner ces standards. Les moteurs d'intégration des années 2000 tenteront de mettre de l'ordre dans les liaisons point à point accumulées, et FHIR, publié en premières versions à partir de 2014, apportera la logique des API web (le {{ch:sih-fondamentaux}} en a montré l'effet sur le nombre de liaisons).

Le passage à l'an 2000 joue un rôle méconnu. Pour vérifier que les dates à deux chiffres ne provoqueraient pas de pannes, les établissements dressent, pour beaucoup, leur premier inventaire exhaustif des applications, des serveurs et des équipements à logiciel embarqué. Ils découvrent à cette occasion des systèmes dont personne ne connaissait l'existence ni le responsable, notamment dans les équipements biomédicaux et techniques. L'exercice a montré qu'un SI non inventorié n'est pas maîtrisable ; la leçon a souvent été oubliée une fois l'échéance passée.

Le Web, conçu au CERN entre 1989 et 1991 et ouvert au grand public au milieu des années 1990, transforme ensuite l'hôpital en organisation connectée. La messagerie électronique, la consultation de sites, puis les accès distants des éditeurs pour la télémaintenance, les échanges avec l'assurance maladie et les tutelles imposent une connexion permanente à Internet. Au cours des années 2000, les applications migrent vers des interfaces web, la virtualisation regroupe les serveurs dans des salles consolidées, et le dossier patient informatisé commence à se généraliser. La mobilité suit : la norme IEEE 802.11 de 1997, popularisée sous le nom de Wi-Fi, permet les chariots informatiques et les postes au lit du patient, les smartphones se généralisent à partir de 2007, puis les tablettes, la télémédecine et le télétravail, que la crise sanitaire de 2020 généralise brutalement.

| Dimension | Ère centralisée | Ère ouverte | Ère fragmentée |
|---|---|---|---|
| Période indicative | Années 1960-1980 | Années 1980-2010 | Depuis les années 2010 |
| Architecture | Grand système, terminaux | Client-serveur, Web, réseau local | Nuage, SaaS, mobiles, objets |
| Utilisateurs | Services administratifs | Tous les professionnels | Professionnels, patients, tiers |
| Localisation des données | Un site, une salle | Serveurs de l'établissement | Établissement, hébergeurs, éditeurs |
| Menace dominante | Panne, incendie, fraude | Virus, intrusion réseau | Rançongiciel, chaîne d'approvisionnement |
| Modèle de sécurité | Protection physique | Périmètre et comptes | Identité, détection, résilience |

Chaque transition a élargi le SI sans supprimer ce qui existait. Le tableau ne décrit donc pas une succession, mais un empilement : la plupart des établissements portent simultanément les trois colonnes.

### Les principes cardinaux de la sécurité

#### Disponibilité, intégrité, confidentialité

La sécurité informatique s'est formalisée dans les années 1970, largement à partir des besoins militaires et gouvernementaux. Un article de 1975 de Saltzer et Schroeder énonce des principes de conception qui restent d'actualité : simplicité des mécanismes, refus par défaut, contrôle systématique de chaque accès, conception ouverte qui ne repose pas sur le secret de l'algorithme, séparation des privilèges, moindre privilège. Le modèle de Bell et LaPadula, publié en 1973, formalise la confidentialité dans un monde de niveaux de classification ; le modèle de Clark et Wilson, en 1987, rappelle que les organisations civiles se soucient d'abord de l'intégrité : qu'aucune écriture comptable ne soit modifiée hors d'une transaction contrôlée et séparée entre plusieurs personnes.

De ces travaux naît la triade disponibilité, intégrité, confidentialité (DIC), qui structure encore toutes les analyses de risques. Sa hiérarchie dépend du contexte. Le monde militaire place la confidentialité en tête ; l'hôpital, lui, ne peut pas soigner sans disponibilité, et une donnée altérée — une allergie supprimée, un résultat attribué au mauvais patient — peut tuer. La confidentialité, protégée par le secret professionnel, n'en est pas moins impérative. Cette tension explique une partie des débats hospitaliers : un mécanisme qui protège la confidentialité au prix de la disponibilité, comme un verrouillage de session trop agressif au poste de soins, peut être rejeté par les équipes et contourné.

#### De la traçabilité à la preuve

Les systèmes partagés ont rapidement ajouté un quatrième besoin : savoir qui a fait quoi. L'imputabilité suppose des comptes nominatifs, une authentification fiable et des journaux conservés ; la non-répudiation, qu'un auteur ne puisse nier un acte, conduit aux signatures électroniques, encadrées en Europe par une directive de 1999 puis par le règlement eIDAS de 2014. En France, la pratique a consacré l'acronyme DICP, où le P désigne la preuve, ou DICT, pour la traçabilité. À l'hôpital, ce besoin est central : le dossier est une pièce de preuve en cas de contentieux, la traçabilité des accès permet de détecter les consultations injustifiées, et la jurisprudence européenne reconnaît désormais à la personne le droit de connaître les dates et les finalités des consultations de ses données. Le {{ch:dicp-risque}} précise ces notions et la manière de les coter.

#### Des produits évalués aux systèmes de management

La première réponse institutionnelle a consisté à évaluer des produits. Les critères américains TCSEC, connus sous le nom d'*Orange Book* et publiés en 1983, classent les systèmes d'exploitation selon leur niveau de confiance ; l'Europe adopte les critères ITSEC en 1991, puis les deux approches convergent dans les Critères communs, normalisés en 1999 sous la référence ISO/IEC 15408. L'expérience montre toutefois qu'un produit évalué peut être mal configuré, mal exploité ou utilisé hors du périmètre prévu. Le centre de gravité se déplace alors vers l'organisation : la norme britannique BS 7799 de 1995 devient l'ISO/IEC 17799 en 2000, puis la famille ISO/IEC 27000, dont la norme de certification ISO/IEC 27001 paraît en 2005 et connaît des révisions en 2013 et en 2022. Des méthodes d'analyse de risques se diffusent en parallèle, comme EBIOS, portée par l'agence nationale de la sécurité des systèmes d'information (ANSSI), et MEHARI, portée par le CLUSIF. La dernière étape, en cours, est celle de la résilience : on admet qu'un incident surviendra et l'on organise la détection, la réponse et le rétablissement, comme le montrent la norme ISO 22301 ou le cadre NIST CSF 2.0 de 2024, qui ajoute une fonction « gouverner » aux cinq fonctions historiques.

### Deux écoles : la sécurité par le réseau et par le système

#### Le périmètre : un château fort et ses portes

Lorsque les réseaux internes se connectent à Internet, au cours des années 1990, la réponse naturelle est de tracer une frontière. Les pare-feu, apparus à la fin des années 1980 et diffusés au début des années 1990, filtrent les flux entre l'intérieur, réputé sûr, et l'extérieur, réputé hostile. Les services qui doivent être joignables depuis Internet — messagerie, site web, accès distants — sont placés dans une zone intermédiaire, la DMZ, afin qu'une compromission ne donne pas directement accès au réseau interne. Les relais applicatifs, les réseaux privés virtuels pour les accès distants et les sondes de détection d'intrusion complètent le dispositif à la fin des années 1990.

Ce modèle du château fort a rendu de grands services, et un filtrage rigoureux reste indispensable. Il repose cependant sur une hypothèse que l'expérience a démentie : que l'intérieur soit digne de confiance. Dans de nombreux hôpitaux, le réseau interne est resté plat pendant des années : postes administratifs, serveurs du dossier patient, équipements biomédicaux, caméras et automates de bâtiment communiquent librement. Il suffit alors qu'un attaquant franchisse la muraille — par une pièce jointe piégée, un compte d'accès distant dérobé, une vulnérabilité d'un équipement exposé — pour qu'il se déplace sans obstacle. La segmentation interne, le filtrage est-ouest et la surveillance des flux internes sont les réponses tardives à ce constat ({{ch:architecture-technique-osi}}).

#### Le système : comptes, droits, correctifs, durcissement

L'autre école part de la machine. Les systèmes d'exploitation multi-utilisateurs, dès les années 1970, introduisent les comptes, les mots de passe et les droits sur les fichiers ; les annuaires centralisés des années 1990 et 2000 permettent de gérer des milliers de comptes et de groupes, et deviennent du même coup la cible privilégiée des attaquants, puisque celui qui contrôle l'annuaire contrôle tout le parc. La gestion des correctifs se structure au début des années 2000, lorsque les grands éditeurs de systèmes d'exploitation adoptent des publications régulières, mensuelles pour le plus répandu d'entre eux à partir de 2003. Le durcissement consiste à réduire la surface d'attaque : désactiver les services inutiles, supprimer les comptes et mots de passe par défaut, retirer les droits d'administration locale, appliquer des configurations de référence.

L'hôpital applique ces principes avec difficulté. Un éditeur doit souvent valider un correctif avant qu'on l'installe sur un serveur applicatif ; un dispositif médical est certifié avec une version précise de son système d'exploitation et ne peut être modifié par l'établissement ; les postes partagés des unités de soins incitent aux comptes génériques ; la continuité de service limite les redémarrages. L'antivirus à signatures, apparu à la fin des années 1980, a longtemps tenu lieu de politique de sécurité du poste de travail ; les outils de détection et de réponse sur les terminaux, qui observent les comportements plutôt que des signatures, l'ont progressivement remplacé dans les années 2010 ({{ch:securisation-parc}}).

| Angle | Question centrale | Mesures typiques | Limite à l'hôpital |
|---|---|---|---|
| Physique | Qui accède aux machines ? | Salles fermées, énergie, sauvegardes | Équipements dispersés dans les unités |
| Réseau | Quels flux sont autorisés ? | Pare-feu, DMZ, VPN, segmentation | Réseau plat, biomédical mélangé |
| Système | Qui a quels droits sur quoi ? | Comptes, correctifs, durcissement | Postes partagés, DM non modifiables |
| Organisation | Qui décide et qui contrôle ? | Politique, risques, audits, SMSI | Ressources rares, sujet délégué |
| Résilience | Comment continuer et reprendre ? | Mode dégradé, restauration, crise | Procédures papier oubliées |

Les cinq angles ne s'excluent pas : chacun a été dominant à une époque, aucun ne suffit seul. Une politique de sécurité hospitalière mûre les combine et vérifie leur cohérence.

### Les nouveaux enjeux : interconnexion, patients, objets, dépendance

Le premier enjeu est l'interconnexion. L'hôpital échange désormais avec les médecins de ville, les laboratoires et cabinets d'imagerie privés, les autres établissements du GHT, les services nationaux — dossier médical partagé, messagerie sécurisée de santé, identité nationale de santé — et une multitude de prestataires. Chaque liaison suppose une relation de confiance : on accepte des messages, on ouvre des flux, on accorde des comptes. La convergence des SI au sein d'un GHT, voulue pour simplifier le parcours, crée aussi un domaine de risque partagé : un annuaire commun ou un réseau unique signifie qu'une compromission dans un établissement peut se propager aux autres.

Le deuxième enjeu est l'arrivée du patient comme utilisateur. Prise de rendez-vous en ligne, portail de documents, téléconsultation, Mon espace santé, messagerie avec l'équipe soignante : le SIH s'ouvre à un public nombreux, non formé, qui n'appartient pas à l'organisation et dont il faut vérifier l'identité à distance. Les risques changent de nature : usurpation d'identité, hameçonnage se faisant passer pour l'hôpital, fraude, mais aussi exercice légitime du droit d'accès qu'il faut savoir traiter dans les délais.

Le troisième enjeu est celui des objets connectés, qu'on regroupe sous le sigle IoMT pour l'internet des objets médicaux. Pompes à perfusion, moniteurs, échographes, automates de laboratoire, armoires à pharmacie sécurisées, mais aussi équipements du bâtiment — gestion technique, climatisation, ascenseurs, contrôle d'accès, vidéoprotection — et dispositifs de télésurveillance au domicile se comptent par centaines ou par milliers. Leur durée de vie dépasse souvent dix ans, bien au-delà de celle du système d'exploitation qu'ils embarquent ; leur mise à jour dépend du fabricant ; leur inventaire est rarement complet. Le règlement européen sur les dispositifs médicaux de 2017 impose désormais aux fabricants des exigences de sécurité informatique, mais le parc installé reste largement hérité.

Le quatrième enjeu, le plus profond, est la dépendance totale. Il y a vingt ans, une panne informatique ralentissait l'hôpital ; aujourd'hui, elle l'arrête. La téléphonie passe par le réseau informatique, les badges et les armoires à médicaments dépendent d'un serveur, les résultats et les images n'existent plus sur papier, les formulaires de secours ont disparu des armoires et une partie des professionnels n'a jamais travaillé sans dossier informatisé. Le mode dégradé n'est plus un retour à une pratique connue : c'est une organisation à construire, à documenter et à exercer.

> **ATTENTION** — Un établissement qui n'a pas exercé son mode dégradé depuis plus d'un an ne dispose pas d'un mode dégradé, mais d'une procédure théorique. Les cyberattaques récentes ont montré que le retour au papier dure souvent des semaines, et non quelques heures.

### Depuis 2012 : espionnage, industrialisation, fractionnement

#### L'espionnage à grande échelle et la question de la souveraineté

Les révélations de 2013 sur les programmes de surveillance de masse des services de renseignement américains, publiées à partir des documents transmis par Edward Snowden, ont changé la perception du risque numérique. Elles ont montré l'ampleur de la collecte possible : interception sur les câbles, accès aux données détenues par les grands fournisseurs de services, affaiblissement délibéré de certains produits. Deux conséquences touchent directement l'hôpital. La première est la généralisation du chiffrement des échanges, y compris sur les réseaux internes. La seconde est la question de la souveraineté : le Cloud Act américain de 2018 permet aux autorités des États-Unis d'exiger des données détenues par des fournisseurs soumis à leur droit, même stockées à l'étranger, et la Cour de justice de l'Union européenne a invalidé en 2020 le dispositif de transfert de données vers les États-Unis alors en vigueur ; le cadre adopté en 2023 pour le remplacer reste juridiquement discuté.

En France, ces débats ont pris un tour concret avec le choix d'hébergement de la plateforme nationale des données de santé, puis avec la doctrine « cloud au centre » de l'État, la qualification SecNumCloud de l'ANSSI, la loi SREN de 2024 et le nouveau référentiel de certification des hébergeurs de données de santé publié en 2024, qui introduit des exigences de localisation dans l'Espace économique européen. Pour un établissement, choisir un service hébergé n'est plus seulement une décision technique et financière : c'est une décision juridique et de souveraineté ({{ch:hebergement-hds-cloud}}). Le contexte insulaire ajoute une dimension physique : la connectivité d'un territoire comme la Martinique dépend de quelques câbles sous-marins, dont la coupure isole les services hébergés à distance.

#### L'industrialisation des rançongiciels

Les menaces actuelles ont des ancêtres lointains. En 1988, l'année même où la loi Godfrain du 5 janvier crée en France le délit d'atteinte aux systèmes de traitement automatisé de données, le ver Morris perturbe en novembre plusieurs milliers de machines de l'Internet naissant et révèle la vitesse de propagation d'un code autonome. L'année suivante, un cheval de Troie distribué sur disquettes à des destinataires d'un prétendu questionnaire d'information sur le sida chiffre les noms des fichiers et réclame un paiement par courrier : il est généralement considéré comme le premier rançongiciel documenté, et il visait déjà le monde de la santé. Mais ce n'est qu'avec la cryptographie moderne et les cryptomonnaies, au début des années 2010, que l'extorsion par chiffrement devient un modèle économique.

L'année 2017 marque un tournant. En mai, WannaCry se propage de lui-même en exploitant, au moyen d'un outil dérobé à un service de renseignement, une vulnérabilité d'un protocole de partage de fichiers corrigée par l'éditeur deux mois plus tôt : de nombreux établissements du service national de santé britannique doivent annuler des rendez-vous et détourner des ambulances. En juin, NotPetya, diffusé par la mise à jour compromise d'un logiciel de comptabilité ukrainien, se présente comme un rançongiciel mais détruit les données sans possibilité de restauration ; de grands groupes internationaux, dont un laboratoire pharmaceutique, subissent des pertes considérables. Ces deux épisodes montrent que les hôpitaux peuvent être des victimes collatérales d'opérations qui ne les visent pas, et que la chaîne de mise à jour d'un fournisseur est un vecteur d'attaque.

À partir de la fin des années 2010, le crime s'organise en filière. Dans le modèle du rançongiciel en tant que service (RaaS), des développeurs louent leur logiciel et leur infrastructure à des affiliés, qui mènent les intrusions et reversent une part des rançons ; des courtiers vendent des accès initiaux déjà obtenus. La double extorsion — voler les données avant de les chiffrer, puis menacer de les publier — rend la sauvegarde insuffisante à elle seule, puisque la restauration ne supprime pas la fuite. Les hôpitaux sont des cibles attractives : forte pression à reprendre vite, parcs vieillissants, réseaux peu segmentés, équipes réduites. En France, les attaques contre les centres hospitaliers de Dax et de Villefranche-sur-Saône en février 2021, contre le centre hospitalier Sud Francilien à Corbeil-Essonnes en août 2022, contre celui de Versailles en décembre 2022, contre le CHU de Rennes en 2023, puis contre les centres hospitaliers d'Armentières en février 2024 et de Cannes en avril 2024, ont entraîné selon les cas le déclenchement de plans blancs, des transferts de patients, des déprogrammations, des semaines de fonctionnement sur papier et, dans certains cas, la publication de données dérobées. Des opérations policières internationales ont depuis démantelé partiellement certaines infrastructures criminelles, sans tarir le phénomène.

> **NOTE** — Les autorités françaises recommandent de ne pas payer de rançon : le paiement ne garantit ni la restitution des données ni l'absence de publication, et il finance les attaques suivantes. La décision, en cas de crise, relève de la direction, éclairée par l'ANSSI, le CERT Santé et les forces de l'ordre ({{ch:incidents-crise}}).

#### Le fractionnement à l'infini

La troisième évolution est moins spectaculaire mais plus profonde : le SI se fragmente. Les applications en mode SaaS, les services hébergés, les terminaux mobiles et les objets connectés déplacent les données et les traitements hors de l'établissement. La sous-traitance s'organise en cascade : l'éditeur du dossier patient s'appuie sur un hébergeur, qui recourt à un infogéreur, qui fait appel à un prestataire de support, chacun disposant d'un accès plus ou moins large. Les fabricants d'équipements biomédicaux maintiennent leurs appareils à distance. La compromission, révélée fin 2020, d'un logiciel de supervision réseau largement diffusé, puis celle, début 2024, de deux opérateurs français de tiers payant, ont rappelé qu'une organisation peut être atteinte par un fournisseur qu'elle n'a pas choisi directement.

Le périmètre se dissout : il n'y a plus d'intérieur sûr à défendre, mais des identités, des terminaux et des données à protéger où qu'ils se trouvent. C'est l'idée de l'architecture « zéro confiance », formalisée notamment par une publication du NIST de 2020 : ne jamais accorder un accès sur la seule base de la position dans le réseau, vérifier à chaque requête l'identité, l'état du terminal et le contexte. Le fractionnement crée aussi des dépendances concentrées. Les fins de support des systèmes d'exploitation de poste — avril 2014, janvier 2020 et octobre 2025 pour trois versions successives très répandues du principal d'entre eux — laissent à chaque fois des centaines de postes et d'équipements hospitaliers sans correctifs. En juillet 2024, une mise à jour défectueuse d'un logiciel de sécurité largement déployé a bloqué des millions de postes dans le monde, hôpitaux compris : l'outil de protection lui-même était devenu un point de défaillance unique.

### Les jalons des politiques publiques

Les politiques publiques ont accompagné, et souvent provoqué, ces évolutions. Dans les années 1990 et 2000, elles portent d'abord sur les infrastructures nationales et l'investissement : carte de professionnel de santé, carte Vitale, loi du 4 mars 2002 sur les droits des malades et l'hébergement des données de santé, dossier médical personnel créé par une loi de 2004 et devenu dossier médical partagé en 2016, plans d'investissement Hôpital 2007 puis Hôpital 2012, ce dernier comportant un volet consacré aux systèmes d'information. La loi HPST de 2009 crée les agences régionales de santé et l'agence nationale d'appui à la performance ; la même année naît l'agence des systèmes d'information partagés de santé (ASIP Santé), devenue l'Agence du numérique en santé (ANS) en 2019-2020. La loi HPST prévoit aussi la certification des comptes des établissements publics, qui fait entrer les contrôles généraux informatiques dans le périmètre des commissaires aux comptes. L'ANSSI est créée la même année.

Le programme Hôpital numérique, de 2012 à 2017, change de logique : il conditionne les financements à l'atteinte de prérequis — identités et mouvements, fiabilité et disponibilité, confidentialité — et de cibles d'usage dans cinq domaines prioritaires (résultats d'examens, dossier patient, prescription électronique, programmation des ressources, pilotage médico-économique). La sécurité entre ainsi dans les politiques numériques par la porte des prérequis. La loi de modernisation de notre système de santé de 2016 crée les GHT, impose un système d'information convergent et instaure l'obligation de signaler les incidents graves de sécurité des SI ; la transposition de la directive NIS en 2018 crée le statut d'opérateur de services essentiels (OSE), et les GHT sont progressivement désignés comme OSE à partir de 2021. La stratégie Ma santé 2022, la feuille de route du numérique en santé de 2019 et le programme HOP'EN (2019-2023) prolongent la logique de financement à l'usage.

Les années 2020 voient l'accélération. Le Ségur du numérique en santé, à partir de 2021, mobilise environ 2 Md€ pour généraliser le partage des données à travers des logiciels référencés ; l'INS devient obligatoire en 2021 et Mon espace santé est généralisé début 2022. La vague d'attaques conduit à un plan de renforcement de la cybersécurité en février 2021, puis au programme CaRE, lancé fin 2023 pour 2023-2027, qui finance notamment les exercices de crise, les sauvegardes et la résilience des établissements, avec une enveloppe annoncée de l'ordre de 750 M€ (montant et phases à vérifier). Le droit européen prend le relais : directive NIS 2 de 2022, dont la transposition française était encore en cours d'achèvement à la date de rédaction (statut à vérifier), règlements sur l'intelligence artificielle et sur la cyberrésilience des produits en 2024, espace européen des données de santé en 2025. Le {{ch:cadre-juridique}} détaille ces textes.

| Année | Repère | Portée |
|---|---|---|
| 1975 | Principes de Saltzer et Schroeder | Fondements de la conception sûre |
| 1978 | Loi Informatique et Libertés, CNIL | Protection des données personnelles |
| 1983 | Critères TCSEC (*Orange Book*) | Évaluation des produits |
| 1987 | Fondation de HL7 | Messagerie entre applications |
| 1988 | Loi Godfrain, ver Morris | Délit informatique, premier ver majeur |
| 1989 | Cheval de Troie du « sida » | Premier rançongiciel documenté |
| 1993 | Norme DICOM | Échange d'images médicales |
| 1998 | Lancement d'IHE | Profils d'intégration |
| 2002 | Loi sur les droits des malades | Accès au dossier, hébergement |
| 2004 | DMP, tarification à l'activité | Partage, codage et financement |
| 2005 | ISO/IEC 27001 | Système de management de la sécurité |
| 2009 | Loi HPST, ASIP Santé, ANSSI | Régulation et agences |
| 2012 | Programme Hôpital numérique | Prérequis et usages financés |
| 2013 | Révélations sur la surveillance | Chiffrement, souveraineté |
| 2016 | GHT, signalement des incidents | Convergence et déclaration |
| 2017 | WannaCry, NotPetya | Rançongiciels et attaques destructrices |
| 2018 | RGPD, transposition de NIS | Responsabilité, statut d'OSE |
| 2019 | Ma santé 2022, HOP'EN | Feuille de route numérique |
| 2021 | Ségur numérique, INS, GHT OSE | Partage, identité, cybersécurité |
| 2022 | Mon espace santé, directive NIS 2 | Patient acteur, régulation élargie |
| 2023 | Programme CaRE | Exercices, sauvegardes, résilience |
| 2024 | Référentiel HDS, règlements IA et CRA | Souveraineté et produits |

> **NOTE** — Les années indiquées sont celles de l'adoption ou du lancement ; l'entrée en application est souvent décalée de plusieurs mois ou années. Pour un texte juridique, vérifiez toujours la version en vigueur et son calendrier d'application.

### Scénario fictif : l'archéologie d'un système d'information

**Scénario fictif — Mangot-Vulcin.** Dans un établissement de santé mentale imaginé pour ce livre, un nouveau responsable de la sécurité des SI prend ses fonctions. Plutôt que de commencer par un audit technique, il dresse avec la DSI un inventaire « par strates », en datant chaque composant et en notant pour chacun le modèle de confiance de son époque. Il découvre six couches. La plus ancienne est une application de gestion administrative héritée d'un développement mutualisé, qui fonctionne encore par lots nocturnes et échange des fichiers non chiffrés avec la paie et la facturation. Vient ensuite une application de pharmacie client-serveur installée en 2009, sur un serveur dont le système d'exploitation n'est plus maintenu, parce que l'éditeur n'a jamais validé de version plus récente ; tous les préparateurs utilisent un compte générique dont le mot de passe n'a pas changé depuis l'installation.

La troisième strate est le dossier patient web, déployé dans le cadre des programmes nationaux, adossé à l'annuaire et correctement suivi. La quatrième rassemble la messagerie et la visioconférence en mode SaaS adoptées en urgence en 2020 : l'authentification multifacteur y est disponible mais n'a jamais été activée. La cinquième regroupe les objets du bâtiment — caméras, contrôle d'accès des unités fermées, gestion technique — installés par des prestataires différents, souvent avec leurs mots de passe d'usine, sur le même réseau que les postes de soins. La sixième, la plus récente, est le portail patient, exposé sur Internet. Pour objectiver l'état du parc, l'équipe classe les principaux composants selon leur date de fin de support, à une date de référence.

```python
from datetime import date

REFERENCE = date(2026, 12, 1)

# Inventaire fictif : composant, année de mise en service, fin de support éditeur
inventaire = [
    ("Gestion administrative (lots nocturnes)", 1998, date(2027, 6, 30)),
    ("Pharmacie client-serveur", 2009, date(2020, 1, 14)),
    ("Serveur de fichiers médicaux", 2012, date(2023, 10, 10)),
    ("Dossier patient web", 2016, date(2030, 6, 30)),
    ("Caméras et contrôle d'accès", 2014, date(2019, 6, 30)),
]


def statut(fin_support: date, reference: date = REFERENCE) -> str:
    """Qualifie un composant selon sa date de fin de support."""
    jours = (fin_support - reference).days
    if jours < 0:
        return f"hors support depuis {-jours // 365} an(s)"
    if jours < 365:
        return "fin de support dans l'année"
    return "supporté"


for nom, annee, fin in sorted(inventaire, key=lambda ligne: ligne[2]):
    print(f"{annee}  {nom:<40} {statut(fin)}")
```

```text
2014  Caméras et contrôle d'accès              hors support depuis 7 an(s)
2009  Pharmacie client-serveur                 hors support depuis 6 an(s)
2012  Serveur de fichiers médicaux             hors support depuis 3 an(s)
1998  Gestion administrative (lots nocturnes)  fin de support dans l'année
2016  Dossier patient web                      supporté
```

Le résultat surprend la direction : les composants les plus anciens ne sont pas les plus exposés, puisque l'application de gestion de 1998 est encore maintenue, alors que les caméras et le contrôle d'accès installés en 2014 sont hors support depuis sept ans. Le plan retenu ne cherche pas à tout remplacer, ce qui serait hors de portée budgétaire. Les composants hors support sont isolés dans des segments réseau dédiés, avec des flux limités au strict nécessaire et une surveillance renforcée ; leur remplacement est inscrit et chiffré dans le schéma directeur. Le compte générique de la pharmacie est remplacé par des comptes nominatifs, l'authentification multifacteur est activée sur la messagerie, les mots de passe d'usine sont changés et la vidéoprotection quitte le réseau des soins. Les contrats des prestataires du bâtiment reçoivent des clauses de sécurité et d'accès distant. La leçon dépasse l'établissement : chaque strate d'un SI garde les hypothèses de sécurité de son époque, et c'est en les rendant visibles qu'on peut décider où compenser, où remplacer et où accepter un risque.

> **ASTUCE** — Ajoutez à votre inventaire applicatif deux colonnes simples : l'année de mise en service et la date de fin de support du composant le plus ancien dont dépend le service. Trié par cette date, l'inventaire devient un plan de renouvellement et un argument budgétaire.

### Erreurs fréquentes

Les erreurs suivantes sont des héritages de l'histoire : chacune applique à aujourd'hui une conception de la sécurité adaptée à une époque révolue.

- **Croire que le périmètre suffit** — Un pare-feu bien réglé ne protège pas contre une pièce jointe ouverte à l'intérieur ni contre un compte distant dérobé ; sans segmentation interne ni détection, l'attaquant circule librement.
- **Laisser vieillir sans compenser** — Un système hors support est parfois inévitable, mais il doit être connu, isolé, surveillé et assorti d'une date de remplacement ; l'ignorer revient à accepter un risque sans décision.
- **Confondre conformité et sécurité** — Avoir obtenu un financement, coché les prérequis d'un programme ou une certification ne prouve pas qu'on sait restaurer le dossier patient en moins de 48 heures.
- **Oublier la chaîne d'approvisionnement** — Les éditeurs, hébergeurs, infogéreurs et mainteneurs biomédicaux disposent d'accès et de données ; leurs propres fournisseurs aussi.
- **Traiter le rançongiciel comme un sujet informatique** — Une attaque majeure est une crise de l'établissement entier : direction, soins, communication, juridique et tutelles sont concernés dès la première heure.
- **Perdre la mémoire du papier** — Les formulaires de secours, les circuits manuels et les compétences correspondantes disparaissent si personne ne les entretient.
- **Piloter au rythme des programmes nationaux** — Les financements ponctuels sont précieux, mais une trajectoire construite uniquement sur leurs cibles laisse de côté ce qu'ils ne financent pas, comme le renouvellement des infrastructures.

La liste de contrôle suivante permet de situer rapidement un établissement au regard de son histoire.

- [ ] L'inventaire applicatif et technique est daté et indique les fins de support.
- [ ] Les composants hors support sont isolés, surveillés et ont une date de remplacement.
- [ ] Le réseau interne est segmenté, et les équipements biomédicaux et du bâtiment sont séparés des postes.
- [ ] Les comptes génériques et les mots de passe d'usine ont été recensés et traités.
- [ ] Les accès distants des fournisseurs sont nominatifs, protégés par une authentification forte et tracés.
- [ ] Les contrats précisent la localisation des données, la sous-traitance et la réversibilité.
- [ ] Le mode dégradé a été exercé dans l'année, formulaires papier compris.
- [ ] La trajectoire du SI distingue ce qui relève des programmes nationaux et ce qui relève du socle.

Le {{ch:securite-a-travers-le-temps}} reprend ce regard historique pour en tirer des perspectives à dix ans.

### En résumé

- Le SIH s'est construit par strates — centralisée, ouverte, fragmentée — qui coexistent aujourd'hui dans le même établissement et gardent chacune les hypothèses de confiance de leur époque.
- L'informatique hospitalière a commencé par la gestion ; l'information médicale y est entrée par le pilotage et le financement avant de devenir le cœur du soin.
- La triade disponibilité, intégrité, confidentialité s'est enrichie de la traçabilité et de la preuve, avec à l'hôpital une priorité marquée pour la disponibilité et l'intégrité.
- La sécurité est passée de l'évaluation des produits aux systèmes de management, puis à la résilience : on organise désormais la détection, la réponse et le rétablissement.
- Le périmètre réseau et l'hygiène des systèmes restent nécessaires, mais ni l'un ni l'autre ne suffit face à un SI interconnecté, ouvert aux patients et peuplé d'objets connectés.
- Depuis 2012, l'espionnage à grande échelle a posé la question de la souveraineté, et les rançongiciels industrialisés ont fait des hôpitaux des cibles de choix.
- Le fractionnement du SI — nuage, SaaS, mobiles, sous-traitance en cascade — dissout le périmètre et crée des dépendances concentrées.
- Les politiques publiques sont passées du financement de l'équipement au financement de l'usage, puis à des programmes et obligations propres à la cybersécurité.
