## Le système de management de la sécurité de l'information

Un hôpital peut aligner pare-feu de nouvelle génération, EDR sur tous les postes et sauvegardes immuables, et rester exposé : parce que personne n'a décidé quels risques étaient acceptables, parce que les mesures se dégradent sans que quiconque le mesure, parce que le départ d'un administrateur emporte la moitié du savoir-faire. Le système de management de la sécurité de l'information (SMSI) répond à ce problème d'organisation, et non de technique : c'est l'ensemble des rôles, des règles, des processus et des preuves qui permet de diriger la sécurité comme une activité permanente plutôt que comme une suite de projets et de crises. Ce chapitre précise ce que le SMSI apporte et ce qu'il ne garantit pas, la manière dont il s'articule avec la culture qualité déjà installée à l'hôpital, les enjeux et les pièges récurrents, les normes mobilisées, puis décrit pièce par pièce une démarche applicable à un centre hospitalier comme à un GHT : organisation, socle, moteur d'amélioration, exigences extérieures, indicateurs, actions et documentation. La certification fait l'objet du {{ch:certification-iso27001}} ; la méthode d'appréciation des risques, du {{ch:appreciation-risques}}.

### Ce qu'un SMSI apporte, et ce qu'il ne garantit pas

#### Une définition opérationnelle

La famille ISO/IEC 27000 définit un système de management comme un ensemble d'éléments corrélés qui permettent d'établir une politique et des objectifs, puis les processus nécessaires pour les atteindre. Appliqué à la sécurité de l'information, cela se traduit par trois boucles imbriquées. Une boucle de décision détermine qui décide de quel risque, selon quels critères, et qui accepte ce qui reste. Une boucle de mesure vérifie que les dispositifs décidés existent, fonctionnent et produisent l'effet attendu. Une mémoire documentée — politique, registre des risques, déclaration d'applicabilité, comptes rendus, preuves — permet à l'ensemble de survivre aux personnes. Un SMSI n'est donc ni un logiciel, ni un classeur, ni un service : c'est une manière de gouverner, dont les supports ne sont que des instruments.

Depuis 2013, ISO/IEC 27001 suit la structure harmonisée commune aux normes de système de management (clauses 4 à 10 : contexte, leadership, planification, support, fonctionnement, évaluation des performances, amélioration). Cette parenté avec ISO 9001 ou ISO 22301 n'est pas un détail : elle permet d'adosser le SMSI aux dispositifs de management de la qualité et de la continuité qui existent déjà dans l'établissement, au lieu de construire une bureaucratie parallèle.

#### Ce que l'établissement y gagne

Le premier bénéfice est l'explicitation des arbitrages. Dans un hôpital sans SMSI, les risques sont acceptés par défaut : un serveur non corrigé parce que l'éditeur ne valide pas la mise à jour, un accès de télémaintenance permanent parce que « c'est plus simple », un compte générique aux urgences parce que le changement d'utilisateur est trop lent. Ces décisions existent, mais personne ne les a prises ; le SMSI oblige à les nommer, à les attribuer et à les réexaminer. Le deuxième bénéfice est la continuité : la sécurité d'un établissement de 600 lits repose souvent sur trois ou quatre personnes, et un départ non préparé fait disparaître des années de pratique. Le troisième est la priorisation : avec un budget sécurité qui pèse quelques pourcents d'un budget SI lui-même modeste, l'appréciation des risques fournit un critère défendable pour choisir. Le quatrième est la preuve : face à l'ARS, aux commissaires aux comptes, à l'assureur ou à un contrôle lié à NIS 2, un SMSI en fonctionnement produit les éléments demandés au lieu de les reconstituer dans l'urgence. Le dernier est un langage commun avec la direction — risque, objectif, écart, décision, revue — que le directoire pratique déjà pour la qualité des soins.

#### Ce qu'il ne fait pas

Un SMSI atteste un processus, pas un niveau de protection. ISO/IEC 27001 laisse à l'organisme le soin de fixer ses propres critères d'acceptation des risques : un établissement complaisant peut accepter beaucoup, documenter correctement cette acceptation et rester conforme. Le SMSI ne remplace pas non plus la compétence technique : il décide qu'il faut durcir l'annuaire, il ne le durcit pas. Il a un coût en temps, réel et récurrent, qui se paie d'abord sur les équipes les plus sollicitées. Enfin, mal conduit, il produit de l'inertie : chaque changement passe par trois comités et la documentation devient une fin en soi. Le tableau suivant confronte les attentes fréquentes à ce qu'il est raisonnable d'en espérer.

| Attente | Ce que le SMSI permet réellement | Condition |
|---|---|---|
| « Être sécurisé » | Des risques connus, traités ou acceptés en connaissance de cause | Appréciation honnête, critères exigeants |
| « Passer les audits » | Des preuves produites au fil de l'eau | Enregistrements tenus dans la durée |
| « Obtenir des moyens » | Des demandes argumentées par le risque | Direction impliquée dans les arbitrages |
| « Moins dépendre des personnes » | Des pratiques écrites et transmissibles | Procédures courtes et réellement utilisées |
| « Réduire les incidents » | Des incidents mieux détectés, analysés, corrigés | Boucle d'amélioration effective |

> **NOTE** — Un SMSI peut exister sans certification, et c'est le cas de la plupart des établissements qui en ont un. La norme sert alors de grille de conception ; la certification reste une option, à décider pour un périmètre précis et pour des raisons précises.

### Qualiticiens et ingénieurs : faire travailler deux cultures

L'hôpital n'a pas attendu la sécurité de l'information pour découvrir le management par la qualité. Depuis l'accréditation de la fin des années 1990, puis les itérations successives de la certification par la HAS, les établissements ont construit une direction ou une cellule qualité, une gestion documentaire, un dispositif de signalement des événements indésirables, des comités de retour d'expérience (CREX), des revues de morbidité et de mortalité, des audits internes et des méthodes d'évaluation centrées sur le patient (patient traceur, parcours traceur). Les équipes de sécurité du SI viennent majoritairement de l'ingénierie : réseaux, systèmes, développement. Le SMSI oblige ces deux mondes à travailler ensemble, et les malentendus sont prévisibles.

Pour l'ingénieur, le document est souvent une charge sans valeur ; pour le qualiticien, une mesure non décrite n'existe pas. Les deux ont raison. La qualité apporte la discipline du processus, de la preuve et de l'amélioration ; la sécurité apporte la notion d'adversaire. Un événement indésirable associé aux soins est le plus souvent accidentel, et la culture juste invite à en analyser les causes systémiques sans chercher de coupable. Un incident de sécurité peut résulter d'un acte intentionnel, commis par un attaquant qui s'adapte aux défenses, et son analyse doit parfois rester confidentielle pour ne pas documenter une vulnérabilité exploitable. Les rythmes diffèrent aussi : un plan d'amélioration de la qualité se déploie sur des mois, une vulnérabilité critique exposée sur Internet se corrige en jours.

| Dimension | Culture qualité | Culture sécurité du SI | Convergence |
|---|---|---|---|
| Origine du risque | Erreur, défaillance, aléa | Erreur, panne, adversaire | Scénarios mixtes |
| Transparence | Partage large des retours | Diffusion restreinte des failles | Deux niveaux de diffusion |
| Rythme | Cycles annuels | Alertes en heures, correctifs en jours | Circuit d'urgence défini |
| Preuve | Documents, traçabilité, audit | Journaux, configurations, tests | Registre unique des preuves |
| Pilotage | Indicateurs qualité des soins | Tableau de bord sécurité | Revue commune en directoire |

La bonne pratique consiste à réutiliser l'infrastructure qualité sans lui transférer la responsabilité des risques numériques. La gestion documentaire électronique de l'établissement peut héberger les politiques et procédures de sécurité, avec un espace à diffusion restreinte pour les documents sensibles (architecture, plans d'adressage, résultats de tests d'intrusion). Le circuit de signalement des événements indésirables peut comporter une catégorie « système d'information » qui alimente la gestion des incidents de sécurité, à condition que les signalements soient relevés chaque jour ouvré et non chaque mois. Les auditeurs internes qualité, formés aux techniques d'entretien et d'échantillonnage, peuvent participer aux audits internes du SMSI en binôme avec un technicien. Enfin, les risques numériques majeurs ont leur place dans la cartographie des risques institutionnels présentée à la direction : un rançongiciel qui paralyse le dossier patient est un risque pour la sécurité des soins, pas un sujet réservé à la DSI.

Le vocabulaire normatif mérite enfin une traduction pour les équipes techniques : les « parties intéressées » sont ceux qui attendent quelque chose du SI, les « informations documentées » ce qu'il faut écrire pour ne pas dépendre de la mémoire d'une personne, la « revue de direction » le moment où la direction décide en connaissance de cause. Le RSSI qui sait faire ces traductions dans les deux sens devient l'interlocuteur naturel des deux mondes.

### Ce qui se joue réellement

Derrière la mécanique normative, cinq enjeux justifient l'effort ; ce sont aussi les arguments à présenter à une direction qui juge le sujet trop technique.

- **La sécurité des soins** — Le dossier patient, la prescription, la biologie, l'imagerie, la pharmacie et les dispositifs médicaux connectés dépendent du SI. Les cyberattaques qui ont frappé des hôpitaux français entre 2021 et 2024 ont montré qu'une attaque se mesure en déprogrammations, en transferts de patients et en semaines de fonctionnement dégradé. Le SMSI est le lieu où ces impacts sont examinés avant qu'ils ne surviennent (voir {{ch:dicp-risque}}).
- **La légitimité des arbitrages** — Le RSSI conseille, alerte et propose ; il n'accepte pas les risques à la place des métiers et de la direction. Sans SMSI, il est soit ignoré, soit transformé en censeur qui bloque des projets sans mandat. Le système clarifie qui décide, sur quelle base et avec quelle trace.
- **La redevabilité** — Les demandes externes se multiplient : tutelles, programmes nationaux, certification des comptes, certification HAS, hébergeurs, assureurs, transposition de NIS 2. Un dispositif unique, qui contrôle une fois et prouve plusieurs fois, coûte moins cher que des réponses au coup par coup.
- **Le passage à l'échelle du territoire** — Dans un GHT, les annuaires, les réseaux, le dossier patient et parfois l'hébergement deviennent communs. La sécurité de chaque établissement dépend des pratiques des autres ; une politique commune et des revues partagées en sont la condition.
- **La durée** — Les attaques réussies exploitent rarement une faille inédite ; elles exploitent une mesure qui a existé puis s'est dégradée : un compte de service dont le mot de passe n'a pas changé depuis des années, une sauvegarde « hors ligne » qui n'est plus déconnectée, une règle de pare-feu temporaire devenue permanente. La valeur d'un SMSI tient à sa capacité à détecter cette érosion.

### Les pièges qui font échouer un SMSI

Les échecs se ressemblent d'un établissement à l'autre et tiennent moins à la norme qu'à la manière de l'appliquer.

- **Le périmètre démesuré** — Vouloir couvrir d'emblée tout le SI de tous les sites, y compris le biomédical, la gestion technique du bâtiment et les applications de recherche, garantit un SMSI théorique. Un périmètre réduit qui fonctionne réellement, élargi chaque année, produit plus de sécurité.
- **La documentation écrite pour l'auditeur** — Des procédures de trente pages, rédigées par un consultant dans un vocabulaire normatif, que personne ne lit et qui décrivent une organisation idéale. Le jour d'un incident, l'astreinte ne les ouvre pas ; le jour de l'audit, l'écart entre l'écrit et le réel saute aux yeux.
- **La direction absente** — Une politique signée puis oubliée, une revue de direction réduite à dix minutes en fin de directoire, aucun arbitrage rendu. Sans l'engagement exigé par la clause 5 de la norme, le SMSI devient le projet personnel d'un RSSI isolé, qui rédige, mesure, audite et corrige seul.
- **Le catalogue de menaces** — Une appréciation des risques recopiée d'une base générique, avec deux cents lignes « vol de matériel », « incendie », « erreur de saisie », toutes cotées « moyen ». Elle ne permet aucune décision.
- **Les indicateurs de vanité** — Nombre de pages de politique, nombre de réunions tenues, nombre d'attaques « bloquées » par le pare-feu : des chiffres qui montent toujours et ne disent rien de l'efficacité des mesures.
- **L'outil avant le processus** — L'achat d'une plateforme de gouvernance, risques et conformité (GRC) avant d'avoir défini qui fait quoi. L'outil se remplit pendant six mois puis se fige ; un tableur bien tenu aurait suffi la première année.
- **Le SMSI hors-sol** — Un système qui ne voit pas passer les projets : le nouveau logiciel d'imagerie, l'ouverture d'un portail patient ou la migration de la messagerie sont décidés sans analyse de risques, et le SMSI les découvre après la mise en service.

> **ATTENTION** — Le piège le plus coûteux est l'écart entre l'écrit et le réel. Une procédure de gestion des habilitations qui prévoit une revue semestrielle jamais réalisée est pire que l'absence de procédure : elle donne une fausse assurance à la direction et elle constitue, en cas d'incident, la preuve que l'établissement connaissait le risque.

### Les normes et référentiels mobilisés

Le SMSI s'appuie sur un corpus dont le {{ch:corpus-normatif}} détaille la force juridique et les articulations. Pour le construire, quelques textes suffisent, à condition de distinguer ce qui relève de l'exigence et ce qui relève du guide.

| Référentiel | Nature | Rôle dans le SMSI |
|---|---|---|
| ISO/IEC 27001:2022 | Exigences certifiables | Ossature : clauses 4 à 10 et annexe A |
| ISO/IEC 27002:2022 | Guide de mesures | Mise en œuvre détaillée des 93 mesures |
| ISO/IEC 27005:2022 | Guide de gestion des risques | Appréciation et traitement des risques |
| ISO 27799:2016 | Guide sectoriel santé | Lecture des mesures dans le contexte du soin |
| ISO/IEC 27004 | Guide de mesure | Construction des indicateurs |
| ISO 19011, ISO/IEC 27007 | Guides d'audit | Programme et conduite des audits internes |
| EBIOS Risk Manager | Méthode de l'ANSSI | Analyse de risques par scénarios |
| PGSSI-S | Référentiels de l'ANS | Exigences propres aux SI de santé |
| NIST CSF 2.0 | Cadre descriptif | Présentation à la direction, maturité |

ISO/IEC 27001 contient deux parties distinctes. Les clauses 4 à 10 décrivent le système de management : comprendre le contexte et les parties intéressées, fixer le périmètre, engager la direction, apprécier et traiter les risques, fournir les ressources et les compétences, maîtriser la documentation, piloter les opérations, mesurer, auditer, revoir, corriger. L'annexe A liste 93 mesures réparties en quatre thèmes — 37 organisationnelles, 8 liées aux personnes, 14 physiques et 34 technologiques — que l'organisme compare à ses propres besoins pour vérifier qu'aucune mesure nécessaire n'a été omise. L'annexe A n'est donc pas une liste à appliquer intégralement : c'est un filet de sécurité contre l'oubli, et chaque exclusion se justifie.

Deux points méritent attention. D'abord, la norme ne cite plus explicitement la roue de Deming (planifier, faire, vérifier, agir) depuis 2013, mais sa structure en reste compatible et la plupart des praticiens continuent de raisonner ainsi. Ensuite, ISO 27799 et la PGSSI-S apportent la spécificité santé : la première relit les mesures de 27002 à la lumière du soin (accès en urgence, identification des patients, continuité), la seconde fournit des référentiels nationaux, notamment sur l'identification électronique des acteurs, l'imputabilité et l'hébergement, qui deviennent opposables lorsque des textes y renvoient. Le NIST CSF 2.0 et ses six fonctions (gouverner, identifier, protéger, détecter, répondre, rétablir) ne constituent pas un système de management, mais offrent une représentation lisible de la couverture du dispositif pour un directoire.

### Architecture d'une démarche à l'hôpital

Un SMSI se décrit en sept briques, présentées ici dans l'ordre où elles se construisent : organisation, socle, moteur d'amélioration, exigences extérieures, mesure, circuit des actions et corpus documentaire.

#### Organiser les rôles et les instances

La première décision est politique : la direction confie au RSSI un mandat écrit, désigne les propriétaires des risques et installe les instances. Le RSSI anime le système sans en être propriétaire ; les risques appartiennent aux responsables des activités qui en subiraient les conséquences. Le {{ch:rssi-organisation}} détaille le positionnement du RSSI ; le tableau suivant répartit les principales activités.

| Activité | Direction | RSSI | DSI | Propriétaires métier |
|---|---|---|---|---|
| Politique et critères d'acceptation | A | R | C | C |
| Appréciation des risques | I | R | C | A |
| Mesures techniques | I | C | R/A | I |
| Acceptation des risques résiduels | A | C | C | R |
| Mesure, audit, compte rendu | I | R/A | C | C |
| Revue de direction | A | R | C | C |

Dans ce tableau, R désigne qui réalise, A qui approuve et rend compte, C qui est consulté et I qui est informé. Le DPO est consulté sur toutes les activités qui touchent aux données personnelles, c'est-à-dire presque toutes ; il n'est ni propriétaire des risques ni responsable des mesures. Trois instances suffisent dans un établissement de taille moyenne. Un comité opérationnel mensuel, animé par le RSSI avec la DSI, suit vulnérabilités, incidents, actions et changements. Un comité de sécurité trimestriel réunit un membre de l'équipe de direction, le RSSI, le DSI, le DPO, la direction des soins, la qualité, l'ingénierie biomédicale et un représentant de la communauté médicale ; il arbitre et prépare les acceptations de risques. Une revue de direction annuelle, inscrite à l'ordre du jour du directoire ou d'une instance équivalente, fixe les orientations et les moyens. Dans un GHT, ces instances se déclinent à deux niveaux, comme le montre le {{ch:ght}}.

#### Poser le socle : contexte, périmètre, politique, inventaire

Le socle répond à quatre questions. Quel est le contexte ? La clause 4 demande d'identifier les enjeux internes et externes et les attentes des parties intéressées : patients, professionnels, tutelles, partenaires du GHT, éditeurs, hébergeurs, assureurs. Depuis un amendement publié en 2024, commun à plusieurs normes de système de management, elle demande aussi de déterminer si le changement climatique constitue un enjeu pertinent — une question qui n'a rien de théorique pour un établissement exposé aux cyclones. Quel est le périmètre ? Il se définit par des activités, des sites, des systèmes et des interfaces, en précisant ce qui est exclu et pourquoi. Quelle est la politique ? Un texte de deux à quatre pages, signé par le directeur, qui fixe les principes, les objectifs et l'engagement de la direction ; les détails relèvent des politiques thématiques. Quels sont les actifs ? L'inventaire part des processus et des informations (actifs primordiaux, que la méthode EBIOS RM appelle valeurs métier), puis descend vers les applications, serveurs, réseaux, locaux, personnes et fournisseurs qui les supportent. Il s'appuie sur la cartographie des processus et des applications, et chaque actif primordial reçoit un propriétaire nommément désigné.

Le socle comprend enfin les critères de risque : échelles de gravité et de vraisemblance, seuil d'acceptation, règles d'escalade. Ils sont fixés avant la première appréciation et approuvés par la direction ; à défaut, chaque analyse renégocie ses propres règles et les résultats deviennent incomparables d'une année à l'autre.

#### Faire tourner le moteur

Le cœur du SMSI est une boucle, annuelle pour l'ensemble du système et continue pour les événements. Le tableau associe chaque étape de la roue de Deming aux clauses de la norme.

| Étape | Clauses | Exemples à l'hôpital |
|---|---|---|
| Planifier | 4, 5, 6 | Politique, risques, déclaration d'applicabilité, objectifs annuels |
| Faire | 7, 8 | Accueil des nouveaux arrivants, habilitations, correctifs, sauvegardes |
| Vérifier | 9 | Indicateurs, revue des accès, audit interne, revue de direction |
| Agir | 10 | Actions correctives après incident, ajustement des mesures |

Trois mécanismes entraînent cette boucle. L'appréciation des risques est réalisée à intervalles planifiés et à chaque changement significatif : nouvelle application, externalisation, convergence de systèmes dans le GHT, incident majeur. La planification des changements, exigence explicite depuis l'édition 2022, impose que toute modification du SMSI lui-même soit réfléchie avant d'être appliquée. La revue de direction, enfin, examine au moins une fois par an l'état des actions décidées lors des revues précédentes, l'évolution du contexte et des attentes des parties intéressées, les non-conformités, les résultats des mesures et des audits, l'atteinte des objectifs, l'état des risques et du plan de traitement, ainsi que les opportunités d'amélioration. Elle produit des décisions, pas seulement un constat : une revue qui ne se conclut par aucune décision — moyens, priorités, acceptation, abandon — n'a pas réellement eu lieu.

> **ASTUCE** — Calez le cycle du SMSI sur le calendrier budgétaire de l'établissement. Une revue de direction tenue en septembre ou en octobre alimente les arbitrages d'investissement et d'exploitation de l'année suivante ; tenue en janvier, elle arrive après les décisions.

#### Absorber les contraintes extérieures

L'établissement ne choisit pas toutes ses exigences. Une partie vient du droit, une autre des tutelles, des partenaires ou des contrats. Le SMSI les recense dans un registre des exigences, qui relie chaque obligation à une ou plusieurs mesures et aux preuves correspondantes. Cette traçabilité évite deux défauts symétriques : l'exigence oubliée, découverte lors d'un contrôle, et la mesure dupliquée parce que deux demandes formulaient différemment la même attente.

| Source | Exemple d'exigence | Traduction dans le SMSI |
|---|---|---|
| RGPD et CNIL | Sécurité, AIPD, violations | Registre, AIPD, notification |
| Code de la santé publique | Signalement des incidents graves | Circuit ARS et CERT Santé |
| Hébergement de données de santé | Hébergeur certifié | Clauses, revue des certificats |
| NIS et sa transposition | Mesures et notification | Correspondance des mesures |
| Certification HAS | Sécurité du SI, gestion de crise | Preuves pour la visite |
| Certification des comptes | Contrôles généraux informatiques | Revue des accès financiers |
| Programmes nationaux | Indicateurs, exercices | Suivi au tableau de bord |
| Assureur cyber | MFA, sauvegardes hors ligne | Réponses tracées et vérifiées |

Le principe directeur est de contrôler une fois et de prouver plusieurs fois. Une revue semestrielle des comptes à privilèges, réalisée et tracée, répond à la fois à l'annexe A d'ISO/IEC 27001, aux contrôles généraux informatiques des commissaires aux comptes, au questionnaire de l'assureur et aux attentes des tutelles. Les exigences mouvantes — modalités de transposition de NIS 2, évolution du référentiel HDS, phases du programme CaRE — sont suivies par la veille réglementaire et réexaminées à chaque revue de direction ; leur statut exact est à vérifier dans les textes en vigueur au moment de la lecture.

#### Mesurer et rendre compte

La norme exige de déterminer ce qui doit être surveillé et mesuré, par quelles méthodes, à quelle fréquence, par qui, et qui analyse les résultats. ISO/IEC 27004 distingue utilement les indicateurs de mise en œuvre (le dispositif existe-t-il, est-il déployé ?) et les indicateurs d'efficacité (produit-il l'effet attendu ?). Un taux de postes équipés d'EDR mesure la mise en œuvre ; un délai médian entre une alerte critique et sa qualification mesure l'efficacité. Un tableau de bord mûr combine les deux et réserve à la direction une poignée d'indicateurs d'efficacité, assortis de cibles et de tendances.

Chaque indicateur fait l'objet d'une fiche qui en fixe la définition, la formule, la source, la fréquence, la cible et les destinataires. L'exemple suivant décrit un indicateur de restauration ; l'annexe {{ch:tableau-de-bord-securite}} en propose un jeu complet.

```yaml
indicateur: IND-07
libelle: Restaurations d'applications critiques réussies dans le délai cible
type: efficacite
formule: restaurations_reussies_dans_le_rto / restaurations_testees
perimetre: applications de criticite 1 (DPI, pharmacie, laboratoire, imagerie)
source: proces-verbaux des tests de restauration
frequence: trimestrielle
cible: ">= 90 %"
seuil_alerte: "< 75 %"
proprietaire: responsable de la production informatique
destinataires: [comite_operationnel, comite_securite, revue_de_direction]
```

Les comptes rendus suivent trois rythmes. Le comité opérationnel reçoit chaque mois l'état des vulnérabilités, des incidents, des actions en retard et des changements. Le comité de sécurité reçoit chaque trimestre un tableau de bord de quinze à vingt indicateurs et la liste des risques au-dessus du seuil. La direction reçoit chaque année un rapport de quelques pages, base de la revue de direction : évolution de l'exposition, incidents marquants et leurs conséquences sur les soins, avancement du plan d'action, risques acceptés et moyens demandés.

#### Des écarts aux actions, des actions aux projets

Les écarts proviennent de sources multiples : audits internes et externes, incidents, appréciation des risques, revue de direction, exercices de crise, contrôles des tutelles, remontées des utilisateurs. Le SMSI les rassemble dans un registre unique des actions plutôt que dans un tableau par source. Chaque écart fait l'objet d'un tri. Une correction traite le symptôme : supprimer un compte resté actif après un départ. Une action corrective, au sens de la clause 10, traite la cause : pourquoi le compte n'a-t-il pas été désactivé, et faut-il revoir le flux d'information entre la direction des ressources humaines et la DSI ? Un projet, enfin, s'impose lorsque la réponse dépasse quelques jours de travail : une gestion automatisée des identités rejoint le portefeuille de projets et les arbitrages décrits au {{ch:strategie-securite}}.

Le registre porte pour chaque ligne la source, la description, la cause identifiée, le responsable, l'échéance, l'état et la preuve de clôture. Deux indicateurs suffisent à en surveiller la santé : la proportion d'actions en retard et l'âge médian des actions ouvertes. Un registre qui ne cesse de croître signale un déséquilibre entre la capacité de traitement et le flux d'écarts ; la réponse n'est pas de travailler davantage, mais de prioriser, de regrouper et parfois d'accepter formellement de ne pas traiter.

#### Le corpus documentaire

La documentation d'un SMSI se construit en pyramide. Au sommet, la politique de sécurité du système d'information (PSSI) fixe les principes. En dessous, les politiques thématiques et les chartes précisent les règles par domaine et par public. Viennent ensuite les procédures, qui disent qui fait quoi et quand, les modes opératoires, qui disent comment, et enfin les enregistrements, qui prouvent que c'est fait. Plus on descend, plus les documents sont nombreux, courts, techniques et fréquemment révisés.

| Document | Contenu essentiel | Approbation | Revue |
|---|---|---|---|
| PSSI | Principes, objectifs, organisation | Directeur | 3 ans ou changement majeur |
| Périmètre du SMSI | Activités, sites, interfaces, exclusions | Directeur | Annuelle |
| Critères de risque | Échelles, seuil d'acceptation | Comité de sécurité | Annuelle |
| Charte d'utilisation du SI | Droits et devoirs des utilisateurs | Directeur, après avis | 3 ans |
| Charte des administrateurs | Obligations des comptes à privilèges | DSI et RSSI | 2 ans |
| Politiques thématiques | Accès, sauvegarde, traces, fournisseurs | Comité de sécurité | 2 ans |
| Registre des risques | Scénarios, niveaux, décisions | Propriétaires | Continue |
| Déclaration d'applicabilité | Mesures retenues, justifications | Comité de sécurité | Annuelle |
| Procédures | Habilitations, incidents, changements | RSSI ou DSI | Annuelle |
| PCA et PRA | Modes dégradés, reprise | Direction | Après chaque exercice |
| Enregistrements | Revues d'accès, tests, comptes rendus | Responsable d'activité | Durée définie |

La charte d'utilisation du SI mérite une attention particulière : pour être opposable aux agents, elle est en général annexée au règlement intérieur et soumise à l'avis des instances représentatives du personnel, en particulier, dans la fonction publique hospitalière, du comité social d'établissement. Les documents sensibles (schémas d'architecture, plans d'adressage, rapports de tests d'intrusion, procédures de bris de glace) sont classifiés et diffusés selon le besoin d'en connaître. Les procédures se rédigent avec ceux qui les appliquent, en une à trois pages : un mode opératoire d'astreinte tenant sur une page plastifiée dans la salle informatique vaut mieux qu'un document parfait introuvable à trois heures du matin.

### Scénario : un SMSI proportionné à Mangot-Vulcin

**Scénario fictif — Mangot-Vulcin.** Un établissement de santé mentale fictif, membre d'un GHT, décide de structurer sa sécurité sans viser de certification. Le directeur signe une lettre de mission qui confie au RSSI du groupement, présent à 40 % sur l'établissement, l'animation du SMSI, avec l'appui d'un technicien référent à mi-temps. Le périmètre de la première année couvre les systèmes qui supportent la prise en charge : dossier patient, gestion administrative des patients, messagerie sécurisée, postes des unités et des centres médico-psychologiques, accès distants des équipes mobiles. Les quelques dispositifs biomédicaux et la gestion technique du bâtiment sont explicitement exclus, avec un réexamen programmé à la revue de direction suivante.

Au troisième mois, la politique de trois pages est adoptée en directoire. Les critères de risque reprennent les échelles du GHT, complétées par une règle propre à la psychiatrie : toute atteinte à la confidentialité d'informations relatives à des soins sans consentement est cotée au niveau de gravité le plus élevé, en raison du risque de stigmatisation et des enjeux judiciaires. L'appréciation des risques, conduite en quatre ateliers avec le président de la commission médicale, la direction des soins, le médecin DIM et le cadre supérieur de l'ambulatoire, identifie trente-huit risques, dont neuf au-dessus du seuil d'acceptation ; trois concernent les accès distants des équipes mobiles, réalisés depuis des portables sans authentification multifacteur.

Au sixième mois, le corpus compte vingt-deux documents, dont onze procédures de deux pages en moyenne, et le comité de sécurité suit douze indicateurs. Au neuvième mois, un audit interne croisé, mené par le RSSI adjoint d'un autre établissement du groupement avec un auditeur qualité, relève que la revue semestrielle des habilitations n'a porté que sur le dossier patient. Au douzième mois, la revue de direction prend quatre décisions : financer l'authentification multifacteur des accès distants, accepter pour douze mois le maintien d'une application obsolète de suivi des mesures de protection moyennant son isolement réseau, étendre le périmètre à la téléphonie et inscrire au budget un exercice de crise commun avec le GHT. Le temps interne consommé la première année est estimé à 0,8 ETP cumulé, ordre de grandeur indicatif pour un SMSI non certifié de cette taille.

### Liste de contrôle : un SMSI qui fonctionne

Les questions suivantes permettent de vérifier, en une heure d'entretien avec le RSSI et un membre de la direction, si le SMSI vit ou s'il n'existe que sur le papier.

- [ ] La lettre de mission du RSSI et la PSSI sont signées par le directeur et datent de moins de trois ans.
- [ ] Le périmètre est écrit, avec ses interfaces et ses exclusions justifiées.
- [ ] Chaque actif primordial a un propriétaire nommé qui connaît ses principaux risques.
- [ ] Les critères d'acceptation des risques sont approuvés et appliqués de manière constante.
- [ ] Chaque risque accepté porte une signature, une date et une échéance de réexamen.
- [ ] La dernière revue de direction a produit des décisions et des moyens.
- [ ] Le registre des actions est unique et la part d'actions en retard est connue.
- [ ] Un audit interne a eu lieu dans l'année, mené par une personne indépendante de l'activité auditée.
- [ ] Les indicateurs présentés à la direction mesurent l'efficacité, pas seulement l'activité.
- [ ] Les procédures critiques (incident, restauration, bris de glace) ont été testées dans l'année.
- [ ] Les nouveaux projets passent par une analyse de risques avant leur mise en production.

### En résumé

- Un SMSI est une manière de gouverner la sécurité : une boucle de décision, une boucle de mesure et une mémoire documentée qui survivent aux personnes.
- Il atteste un processus, pas un niveau de protection ; sa valeur dépend de l'exigence des critères de risque et de l'honnêteté de l'appréciation.
- L'hôpital dispose déjà d'une culture qualité (gestion documentaire, signalement, audit, revue) à mobiliser sans lui transférer la responsabilité des risques numériques.
- Les échecs classiques sont le périmètre démesuré, la documentation écrite pour l'auditeur, la direction absente, le RSSI isolé et les indicateurs de vanité.
- ISO/IEC 27001 fournit l'ossature (clauses 4 à 10, 93 mesures de l'annexe A) ; ISO 27799, la PGSSI-S et EBIOS RM apportent la lecture santé et la méthode de risque.
- Les risques appartiennent aux métiers et à la direction ; le RSSI anime, conseille et mesure, il n'accepte pas à leur place.
- Un registre des exigences permet de contrôler une fois et de prouver plusieurs fois face aux tutelles, aux auditeurs et aux assureurs.
- La documentation se construit en pyramide, de la PSSI aux enregistrements, avec des procédures courtes écrites par ceux qui les appliquent.
