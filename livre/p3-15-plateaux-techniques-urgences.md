## Urgences, bloc opératoire, biologie et imagerie

Les urgences, le bloc opératoire, la réanimation, le laboratoire et l'imagerie sont les secteurs où le temps compte le plus et où les flux informatiques sont les plus denses. Chacun dispose d'applications spécialisées, souvent reliées à des équipements biomédicaux, et échange en permanence avec le dossier patient. Une interface arrêtée, une file de messages bloquée ou une identité mal propagée s'y traduisent en minutes perdues ou en résultat attribué au mauvais patient. Ce chapitre prend ses exemples au CHA, établissement fictif de médecine, chirurgie et obstétrique ; un établissement exclusivement psychiatrique n'héberge en général ni bloc ni plateau lourd, mais il en consomme les résultats et en partage les règles. Il décrit la chaîne commune à ces secteurs et leurs particularités, y compris celles de l'anatomie et de la cytologie pathologiques, moins visibles mais tout aussi dépendantes de la traçabilité, puis la gestion des corrections, la criticité et les modes dégradés.

### Une chaîne commune : demander, réaliser, valider, restituer

Derrière la diversité des plateaux techniques se retrouve la même chaîne. Un prescripteur demande un examen ou une intervention ; le plateau le planifie, le réalise, le valide, puis restitue un résultat ou un compte rendu au dossier. Chaque étape produit un statut, et chaque transition franchit souvent une frontière entre applications, donc une interface (voir {{ch:interoperabilite}}).

| Statut | Sens pour le clinicien | Point de contrôle |
|---|---|---|
| Demandé | La prescription existe | Identité, motif, urgence |
| Programmé | Un créneau est attribué | Ressource, préparation du patient |
| Réalisé | L'acte ou le prélèvement est fait | Horodatage, opérateur, appareil |
| Validé | Le résultat engage le professionnel | Signature, version |
| Corrigé ou annulé | La version précédente ne vaut plus | Notification, historique |

Trois exigences traversent tous les secteurs. L'identité du patient doit être celle du référentiel, propagée par les flux et non ressaisie (voir {{ch:identite-admissions}}). Les horodatages doivent provenir d'horloges synchronisées, faute de quoi la reconstitution d'un parcours devient impossible. Enfin, le statut affiché dans le DPI doit refléter fidèlement celui du système producteur, y compris lorsqu'un résultat est corrigé.

### Les urgences

#### Le temps : des événements bien définis

Le logiciel des urgences suit le patient de son arrivée à sa sortie : enregistrement, tri, installation, premier contact médical, demandes d'examens, avis spécialisés, décision d'orientation, sortie ou hospitalisation. Ces événements horodatés servent à piloter la file d'attente en temps réel, à mesurer les délais et à repérer les patients en attente de lit. Le tableau de bord du service affiche, par zone, les patients présents, leur niveau de tri, le temps écoulé et les examens en attente ; il doit rester lisible de loin et à toute heure.

Arrivée physique, enregistrement administratif, première évaluation, décision médicale et départ ne sont pas interchangeables, et chaque indicateur de délai doit préciser les deux événements qu'il sépare. La qualité des horodatages dépend du travail réel : une heure de premier contact médical saisie après coup, ou une sortie enregistrée en fin de garde, fausse les indicateurs sans que personne ne le voie. Les saisies doivent être rapides, proches du geste et, lorsque c'est possible, déduites d'événements techniques (prélèvement scanné, examen réalisé) ; une saisie rétroactive ou un horodatage modifié doit rester identifiable comme tel.

#### Incertitude et coordination

Aux urgences, on décide avec une information incomplète : patient inconscient ou confus, antécédents inconnus, traitement en cours incertain, entourage absent. Le SI aide en rendant accessibles, sous les habilitations prévues, les venues antérieures, les derniers comptes rendus, le DMP et la liste des traitements, en indiquant leur source et leur date, et en distinguant ce qui est confirmé de ce qui est déclaré. Il ne doit pas créer une fausse certitude : un traitement importé d'un historique de remboursements n'est pas un traitement vérifié.

La coordination mobilise de nombreux acteurs : régulation du SAMU et équipes du SMUR, radiologie et laboratoire, avis des spécialistes, gestion des lits d'aval, transporteurs. Le statut de chaque demande (avis sollicité, rendu, lit demandé, accordé) doit être visible sans téléphoner. Les modalités de priorisation relèvent des professionnels et des protocoles validés ; un score calculé par le logiciel peut éclairer, il ne remplace pas l'évaluation clinique.

#### Tri, résumé de passage et veille sanitaire

L'infirmier organisateur de l'accueil évalue la gravité à l'aide d'une échelle de tri ; la Société française de médecine d'urgence a proposé une échelle de référence à plusieurs niveaux, dite FRENCH, que les logiciels intègrent de plus en plus. La classification clinique des malades aux urgences (CCMU) qualifie l'état du patient après examen médical. Ces données structurées alimentent le résumé de passage aux urgences (RPU), transmis quotidiennement aux observatoires régionaux et exploité par Santé publique France dans le réseau de surveillance OSCOUR ; le format et les règles de transmission sont à vérifier auprès de l'observatoire régional. Un RPU incomplet ou tardif prive la veille sanitaire de signaux précoces, par exemple lors d'une épidémie saisonnière ou d'une vague de chaleur.

Les patients maintenus sous surveillance quelques heures relèvent de l'unité d'hospitalisation de courte durée (UHCD), qui suit ses propres règles de séjour et de codage : la frontière entre passage aux urgences et hospitalisation doit être explicite dans le SI, car elle conditionne la facturation et les statistiques (voir {{ch:activite-facturation-supports}}).

#### Afflux massif de victimes

En situation sanitaire exceptionnelle, les urgences reçoivent en peu de temps de nombreuses victimes, parfois sans identité connue. Le SI doit permettre la création rapide d'identités provisoires, leur suivi jusqu'au rapprochement avec l'identité réelle et le dénombrement des victimes dans SI-VIC, le système national de suivi des victimes. Ces procédures, décrites dans le plan blanc, ne se découvrent pas le jour de l'événement : des lots d'identités provisoires préparés, des bracelets et des formulaires papier se testent lors des exercices (voir {{ch:incidents-crise}}).

### Bloc opératoire et soins critiques

#### Programmer et sécuriser l'intervention

Le logiciel de bloc gère la programmation des salles, des équipes et du matériel, puis le suivi de l'intervention en temps réel : entrée en salle, induction, incision, fermeture, sortie. Ces horodatages mesurent l'occupation des salles, un enjeu économique majeur, mais aussi les dépassements et les retards en cascade. La check-list « Sécurité du patient au bloc opératoire » de la HAS, exigée dans le cadre de la certification depuis 2010, comporte des vérifications avant l'induction, avant l'incision et après l'intervention ; son intégration au logiciel permet d'en tracer la réalisation, mais une case cochée ne prouve pas à elle seule que la vérification collective a eu lieu.

La valeur du logiciel de bloc tient à la cohérence entre le prévu et le constaté : une plage réservée n'est pas une intervention réalisée, et un changement de salle ou d'horaire doit être répercuté aux équipes et aux systèmes concernés. Une intervention reportée illustre la difficulté : il faut distinguer la décision, la modification du planning, l'information de l'unité, de la pharmacie et de la stérilisation, et la réaffectation des ressources. La recette vérifie aussi le cas où une notification est rejetée par le système destinataire : qui le voit, qui appelle, et comment l'état final est confirmé.

#### Traçabilité des implants et de la stérilisation

La réglementation impose de tracer chaque dispositif médical implantable du fournisseur jusqu'au patient, afin de pouvoir retrouver les porteurs en cas de rappel. Le règlement européen (UE) 2017/745 relatif aux dispositifs médicaux généralise l'identifiant unique des dispositifs (IUD), lisible par code-barres ou code matriciel. Le SI de bloc ou de pharmacie doit lire cet identifiant au moment de la pose, l'associer au patient et à l'intervention, et le reporter dans le compte rendu opératoire. La stérilisation trace de son côté la composition des boîtes, les cycles de lavage et de stérilisation et leur libération ; le lien entre une boîte et le patient opéré permet de répondre à une alerte sur un cycle défaillant.

#### Anesthésie, réanimation et données des moniteurs

En anesthésie et en réanimation, les logiciels de dossier de soins critiques recueillent automatiquement les paramètres des moniteurs, respirateurs et pousse-seringues, puis présentent courbes, bilans et prescriptions horaires. Les profils IHE du domaine des dispositifs médicaux décrivent ces échanges ; dans la pratique, une passerelle par fabricant reste fréquente. Les valeurs recueillies automatiquement doivent être validées par un soignant avant d'être considérées comme fiables : un artefact (capteur débranché, patient mobilisé) ne doit pas devenir une donnée clinique. La multiplication des alarmes, souvent non pertinentes, crée une fatigue comparable à celle des alertes de prescription ; leur paramétrage relève d'une décision clinique, pas d'un réglage par défaut. Un tableau de bord secondaire, qui reprend les valeurs des moniteurs sur un écran de bureau, ne doit pas être assimilé à un système d'alarme clinique validé pour cet usage. Ces équipements sont aussi des dispositifs médicaux connectés, dont l'intégration réunit soignants, ingénierie biomédicale, DSI et fabricant, et dont la sécurité est traitée au {{ch:infrastructures-dm}}.

### Le laboratoire de biologie médicale

#### Du prélèvement à la validation biologique

Le système de gestion du laboratoire (SGL) reçoit les demandes, édite les étiquettes de prélèvement, pilote les automates par l'intermédiaire d'un middleware, puis gère la validation et la diffusion des résultats. Il faut distinguer la validation analytique, qui vérifie la qualité technique de la mesure, et la validation biologique, qui engage le biologiste sur la cohérence du résultat avec le contexte clinique et les antériorités. Depuis la réforme de la biologie médicale de 2010, les laboratoires doivent être accrédités selon la norme ISO 15189, par le COFRAC en France ; l'accréditation porte aussi sur la maîtrise du système informatique : paramétrage des règles d'autovalidation, gestion des versions, sauvegarde et traçabilité.

Les résultats sont transmis au DPI par messages HPRIM ou HL7 version 2, et de plus en plus codés en LOINC, dont l'ANS diffuse une version adaptée au contexte français. La codification permet d'afficher les antériorités d'un même examen réalisé par plusieurs laboratoires et d'alimenter les alertes de prescription, par exemple la surveillance de la kaliémie ou de la fonction rénale.

#### Résultats critiques et biologie délocalisée

Un résultat critique, qui menace le pronostic vital à court terme, ne peut pas attendre que le clinicien ouvre le dossier : le laboratoire le communique sans délai à un professionnel identifié, en général par téléphone, et trace l'appel, le destinataire et l'heure. Le SI aide en repérant ces résultats et en tenant la liste des appels à passer, il ne remplace pas la communication directe.

Les examens de biologie médicale délocalisés, réalisés hors du laboratoire avec des analyseurs installés dans les services (gaz du sang, glycémie capillaire), restent sous la responsabilité du laboratoire. Ils exigent l'identification de l'opérateur et du patient sur l'appareil, la connexion de celui-ci au SGL et un contrôle qualité tracé ; un analyseur non connecté produit des résultats sur papier qui échappent au dossier et à l'accréditation.

### L'anatomie et la cytologie pathologiques

#### Une spécialité distincte, une chaîne longue

L'anatomie et la cytologie pathologiques (ACP) posent un diagnostic à partir de l'examen morphologique de tissus et de cellules : biopsies, pièces opératoires, frottis, liquides. Le compte rendu du pathologiste fonde souvent le diagnostic de cancer et le choix du traitement. Voisine du laboratoire, cette spécialité médicale ne relève pas, en règle générale, du régime de la biologie médicale issu de la réforme de 2010, ni donc de l'accréditation obligatoire selon la norme ISO 15189 (périmètre à vérifier, notamment pour les analyses moléculaires) ; nombre de structures s'engagent néanmoins dans une démarche qualité, voire une accréditation volontaire. Elle dispose en général de son propre système de gestion, distinct du SGL, car ses objets et ses délais diffèrent : un cas compte parfois plusieurs prélèvements, chacun plusieurs blocs, chaque bloc plusieurs lames, et le rendu prend des jours plutôt que des heures.

Le système doit conserver les liens entre la demande clinique, le numéro d'examen attribué à réception et chaque objet produit. Si deux flacons donnent lieu à cinq blocs et à douze lames, le pathologiste doit pouvoir remonter de n'importe quelle lame au prélèvement d'origine. Le dossier conserve les horodatages pertinents et rattache les avis extérieurs ou les résultats complémentaires au bon examen. Le pathologiste valide et signe le compte rendu ; tout complément ultérieur crée une version liée. Pour un examen extemporané, le résultat communiqué au bloc pendant l'intervention est tracé avec l'heure et le destinataire. Une discordance avec le compte rendu définitif se signale comme une correction, selon les règles exposées plus loin.

| Étape | Donnée tracée | Risque | Contrôle |
|---|---|---|---|
| Demande et prélèvement | Identité, renseignements cliniques, heures d'exérèse et de fixation | Flacon non identifié, contexte absent | Demande connectée, étiquette éditée au bloc |
| Réception | Numéro d'examen, flacons reçus | Flacon manquant ou rattaché au mauvais cas | Rapprochement demande-flacons |
| Macroscopie | Description, cassettes | Fragment égaré, cassette mal numérotée | Cassettes imprimées par le système |
| Inclusion, coupe, coloration | Blocs, lames, techniques | Inversion de blocs ou de lames | Lecture du code à chaque poste |
| Lecture et compte rendu | Diagnostic, version, signataire | Mauvais patient, addendum non vu | Validation, notification des compléments |
| Archivage et prêt | Emplacement des blocs et lames | Bloc introuvable pour une analyse ultérieure | Inventaire, registre des prêts |

La traçabilité repose sur un identifiant imprimé, en code-barres ou en code matriciel, lu à chaque étape du flacon à la lame. Une erreur de transcription peut inverser deux dossiers : un patient risque d'être traité à tort, l'autre privé du traitement dont il a besoin. La gestion de l'archive physique prolonge cette traçabilité : emplacement de chaque bloc et de chaque lame, prêts, retours et durée de conservation validée avec les responsables du service.

#### Pathologie numérique et télépathologie

La pathologie numérique permet de lire des lames numérisées sur des stations dédiées. Les volumes changent d'échelle : à raison de 60 000 lames par an et d'un gigaoctet par lame, l'archive croît de 60 téraoctets par an avant réplication et sauvegarde (hypothèses à recaler sur les données locales). La norme DICOM (*Digital Imaging and Communications in Medicine*), présentée plus loin avec l'imagerie, couvre ces images de lames entières (*whole slide imaging*, WSI), mais les formats propres aux scanners de lames restent courants : l'export en DICOM se vérifie à l'achat. La durée de conservation des images se décide avec les pathologistes, le département d'information médicale (DIM) et l'archiviste, sans la déduire automatiquement de celle des lames (voir {{ch:archivage}}).

La numérisation ouvre la télépathologie. Un pathologiste peut par exemple demander à distance un second avis à un spécialiste d'une tumeur rare : c'est une téléexpertise (voir {{ch:ia-innovation}}). En territoire insulaire, le délai de réponse attendu tient compte du décalage horaire avec l'expert. Un visualiseur qui ne transmet que les zones consultées limite le volume à transférer.

#### Cancérologie, délais et mode dégradé

En cancérologie, l'Institut national du cancer (INCa) et les sociétés savantes définissent des données minimales par localisation tumorale. Un compte rendu structuré facilite la préparation de la réunion de concertation pluridisciplinaire (RCP), qui propose une stratégie de traitement. Le thésaurus de l'ADICAP, utilisé historiquement en France, décrit notamment le mode de prélèvement, la technique, l'organe et la lésion. Pour alimenter le dossier communicant de cancérologie (DCC), l'équipe vérifie les codes attendus, la version du modèle de compte rendu et les règles de partage avec le DMP (voir {{ch:interoperabilite}}). La réutilisation pour la recherche suit ses propres formalités ({{ch:donnees-pilotage}}).

Le délai de rendu, de la réception à la signature, est l'indicateur que suivent d'abord cliniciens et patients ; il se mesure par type d'examen et se décompose par étape pour situer les goulets. En cas de panne, le mode dégradé repose sur un registre papier, des étiquettes prénumérotées, la transmission téléphonique des extemporanés et des résultats urgents, puis une double vérification à la ressaisie.

> **ATTENTION** — Une panne du serveur de lames numérisées ne doit pas suspendre les diagnostics. Même après le passage au numérique, conservez des microscopes en état, des pathologistes entraînés à la lecture sur verre et un classement des lames retrouvable sans le logiciel.

### L'imagerie médicale

#### RIS, PACS et DICOM

Le système d'information radiologique (RIS) gère les demandes, les rendez-vous, la réalisation et les comptes rendus ; le PACS archive et diffuse les images. Les deux reposent sur la norme DICOM, publiée dans sa version 3.0 en 1993 et enrichie depuis en continu. La liste de travail des modalités (Modality Worklist) transmet aux appareils l'identité du patient et l'examen à réaliser, ce qui évite la saisie manuelle sur la console ; le message MPPS signale ensuite que l'examen a été effectué. Le profil IHE Scheduled Workflow organise cet enchaînement, et le profil XDS-I permet le partage des images entre établissements.

Les volumes sont considérables : un examen de scanner représente couramment de quelques dizaines à plusieurs centaines de mégaoctets, et l'archive d'un établissement de la taille du CHA croît de plusieurs dizaines de téraoctets par an, ordre de grandeur indicatif à calculer sur les volumes réels. Les règles de compression, de hiérarchisation du stockage et de durée de conservation doivent être décidées avec les radiologues et le DIM, pas découvertes à la saturation.

#### Partage, téléradiologie et équipements anciens

Le PACS est souvent mutualisé à l'échelle d'un territoire ou d'une région, ce qui facilite la téléradiologie, l'interprétation à distance la nuit et l'accès aux examens antérieurs. Le programme Ségur numérique promeut en outre un dispositif de partage des images avec les professionnels de ville et le patient, dit DRIMbox, dont le cadre et le calendrier sont à vérifier. Le partage étend la surface d'exposition : l'hébergement des images et des comptes rendus relève des règles applicables aux données de santé, et l'accès doit reposer sur l'identité du patient et l'authentification du professionnel.

Les modalités d'imagerie embarquent fréquemment un système d'exploitation ancien que l'établissement ne peut ni mettre à jour ni équiper d'un antivirus sans l'accord du fabricant, sous peine de perdre le marquage ou la garantie. Elles sont souvent télémaintenues par le constructeur. La réponse passe par un inventaire précis, un réseau segmenté, des flux limités au strict nécessaire et des accès de télémaintenance ouverts à la demande et tracés (voir {{ch:securite-reseau}}).

### Corrections, versions et annulations

Un résultat validé peut être corrigé : erreur de saisie d'un résultat rendu manuellement, échantillon mal attribué, compte rendu amendé après relecture. La correction est un événement normal du système, mais elle est dangereuse si elle passe inaperçue. L'exemple suivant, simplifié et fictif, montre deux messages HL7 de résultat pour un même examen de potassium : le premier porte le statut final (F), le second une correction (C).

```text
MSH|^~\&|SGL|CHA|DPI|CHA|202503121015||ORU^R01^ORU_R01|M0001|P|2.5
PID|1||900001^^^CHA^PI||FICTIF^PATIENT||19700101|F
OBR|1|P42|L7781|2823-3^Potassium^LN|||202503120740|||||||||||||||202503121014||CH|F
OBX|1|NM|2823-3^Potassium^LN||6.8|mmol/L|3.5-5.0|HH|||F

MSH|^~\&|SGL|CHA|DPI|CHA|202503121141||ORU^R01^ORU_R01|M0002|P|2.5
PID|1||900001^^^CHA^PI||FICTIF^PATIENT||19700101|F
OBR|1|P42|L7781|2823-3^Potassium^LN|||202503120740|||||||||||||||202503121140||CH|C
OBX|1|NM|2823-3^Potassium^LN||4.1|mmol/L|3.5-5.0|N|||C
```

Le DPI doit remplacer l'affichage de la valeur, conserver la première version consultable, signaler la correction de façon visible et, idéalement, notifier les professionnels qui ont consulté la première version : entre 10 h 15 et 11 h 41, un traitement de l'hyperkaliémie a pu être prescrit. Les mêmes règles valent pour un compte rendu d'imagerie amendé ou une annulation. La recette des interfaces doit inclure ces cas, et pas seulement le message nominal.

> **ATTENTION** — Un DPI qui écrase silencieusement un résultat corrigé, ou qui affiche côte à côte deux versions sans indiquer laquelle est valide, transforme une correction en source d'erreur. Vérifiez le comportement réel de chaque interface sur les statuts de correction et d'annulation.

### Criticité et modes dégradés

Tous les plateaux techniques ne tolèrent pas la même durée d'interruption, et leurs dépendances sont plus nombreuses qu'il n'y paraît : référentiel d'identité, moteur d'interfaces, annuaire, impression d'étiquettes, réseau, stockage. Le tableau suivant donne des ordres de grandeur indicatifs, que chaque établissement doit établir avec les responsables de secteur lors de l'analyse d'impact (voir {{ch:pca-pra}}).

| Secteur | Dépendances clés | Tolérance indicative | Mode dégradé |
|---|---|---|---|
| Urgences | Identité, DPI, laboratoire, imagerie | Moins d'une heure | Dossiers papier, tableau mural |
| Bloc | Planning, traçabilité, anesthésie | Quelques heures | Feuilles d'anesthésie papier |
| Réanimation | Moniteurs, passerelle, DPI | Très faible | Surveillance au moniteur, papier |
| Laboratoire | SGL, middleware, étiquettes | Moins d'une heure | Bons papier, résultats téléphonés |
| Anatomie pathologique | Système de gestion, étiquetage, serveur de lames | Quelques heures | Registre papier, étiquettes prénumérotées, extemporanés téléphonés |
| Imagerie | RIS, PACS, worklist | Quelques heures | Saisie console, lecture en salle |

Le mode dégradé ne se limite pas à la période de panne. Le retour à la normale impose de ressaisir ou de rapprocher ce qui a été produit sur papier, de rejouer les files de messages dans l'ordre et de contrôler les doublons créés pendant l'incident ; cette phase dure souvent plus longtemps que la panne elle-même.

> **ASTUCE** — Supervisez les files d'attente du moteur d'interfaces comme un indicateur clinique : nombre de messages en attente et âge du plus ancien, par flux. Une alerte au-delà de quelques minutes sur le flux des résultats de biologie détecte une panne avant que les urgences ne la signalent.

### Deux cas au CHA

**Scénario fictif.** Un vendredi soir, le canal qui transmet les résultats de biologie au DPI du CHA s'arrête après une mise à jour de certificat sur le moteur d'interfaces. Le laboratoire valide normalement, mais les résultats n'arrivent plus dans les dossiers. Aux urgences, un médecin attend une troponine qui ne vient pas et appelle le laboratoire après quarante minutes. L'astreinte informatique relance le canal, et plusieurs centaines de messages sont rejoués. L'analyse retient trois actions : une supervision des files avec seuil d'alerte, une procédure d'astreinte pour les certificats des interfaces et un message affiché dans le DPI lorsque le flux est interrompu.

**Scénario fictif.** Pendant une panne de la liste de travail des modalités, un manipulateur du CHA saisit manuellement l'identité d'un patient sur la console du scanner et inverse deux chiffres de l'identifiant. Les images rejoignent dans le PACS un autre patient, de même nom. Le radiologue détecte l'incohérence à la lecture. La correction impose de déplacer les images, d'informer les éventuels consultants et de déclarer l'événement. La procédure dégradée est révisée : saisie par lecture du code-barres de l'étiquette et double vérification de l'identité avant l'envoi au PACS.

### Erreurs fréquentes

- **Ressaisir l'identité** — Laisser les plateaux techniques créer ou modifier des identités localement au lieu de consommer celles du référentiel.
- **Tester le seul cas nominal** — Recetter les interfaces sans résultats corrigés, annulés, hors norme ou rejoués après panne.
- **Ignorer les horloges** — Accepter des équipements et serveurs non synchronisés, qui rendent les horodatages contradictoires.
- **Oublier les appareils déconnectés** — Laisser des analyseurs ou des modalités hors du SI, dont les résultats échappent au dossier.
- **Confondre interface active et flux réel** — Superviser l'état du service sans contrôler que les messages circulent effectivement.
- **Assimiler l'anatomie pathologique à la biologie** — Lui appliquer les outils et les contrôles du laboratoire, sans traçabilité du flacon à la lame ni suivi des blocs archivés.

### Liste de contrôle

- [ ] La chaîne demander-réaliser-valider-restituer est décrite pour chaque secteur, avec ses statuts.
- [ ] Les identités des plateaux techniques proviennent du référentiel, sans saisie locale.
- [ ] Les messages de correction et d'annulation sont testés et visibles dans le DPI.
- [ ] Les résultats critiques font l'objet d'une communication directe tracée.
- [ ] En anatomie pathologique, flacons, cassettes et lames portent un code lu à chaque étape, et l'emplacement des blocs archivés est connu.
- [ ] Les files du moteur d'interfaces sont supervisées avec des seuils d'alerte.
- [ ] Chaque secteur dispose d'un mode dégradé testé et d'une procédure de reprise.

### En résumé

- Urgences, bloc, réanimation, laboratoire et imagerie partagent une chaîne demander-réaliser-valider-restituer dont chaque statut doit être fidèlement restitué au DPI.
- Aux urgences, des événements horodatés au plus près du geste alimentent le pilotage, le RPU et la veille sanitaire ; le SI indique la source et le statut de chaque information pour décider dans l'incertitude.
- Le bloc trace la check-list, les implants par leur identifiant unique et le lien avec la stérilisation.
- Les données des moniteurs sont validées par un soignant avant de devenir des données cliniques.
- Le laboratoire distingue validation analytique et biologique, téléphone les résultats critiques et garde la biologie délocalisée sous son contrôle.
- L'anatomie et la cytologie pathologiques, spécialité distincte de la biologie, tracent chaque cas du flacon à la lame, conservent blocs et lames et structurent les comptes rendus de cancérologie ; leur numérisation impose de dimensionner le stockage.
- En imagerie, la liste de travail évite la ressaisie d'identité ; les modalités anciennes exigent segmentation et télémaintenance tracée.
- Une correction de résultat doit être visible, versionnée et notifiée.
- La criticité, les modes dégradés et la reprise se définissent secteur par secteur avec les équipes.
