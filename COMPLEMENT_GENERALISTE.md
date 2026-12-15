# Systèmes d'information hospitaliers : approfondissement généraliste

**Complément de l'[ouvrage principal](OUVRAGE.md) — manuscrit pédagogique de travail**

Ce complément présente les grands domaines du système d'information hospitalier (SIH) français, que l'établissement soit spécialisé ou polyvalent, public ou privé. Il vise à aider le lecteur à comprendre les responsabilités, les données, les échanges, les risques et les choix de conception à partir de situations de travail. Il s'ajoute à l'ouvrage principal, sans remplacer ses développements sur le cas Mangot-Vulcin.

Les services et parcours décrits ci-dessous ne sont pas présents dans tous les hôpitaux. Un établissement de santé mentale n'a pas nécessairement d'urgences générales, de bloc opératoire, de laboratoire ou de service d'imagerie. Leur présence, leur rattachement institutionnel et les outils utilisés doivent être vérifiés localement. **Tous les cas sont fictifs** et n'attribuent aucune activité, difficulté ou infrastructure particulière au Centre Hospitalier Maurice Despinoy.

Les textes et référentiels de santé évoluent, de même que les modalités de financement et les programmes nationaux. Les liens en fin de document sont des points d'entrée officiels : consulter les versions applicables et les instructions de campagne à la date du projet. Les contenus ne remplacent ni les procédures locales, ni l'expertise clinique, pharmaceutique, juridique, financière ou de sécurité.

## Plan de lecture

1. Comprendre l'hôpital, ses acteurs et ses décisions
2. Construire une architecture fonctionnelle du SIH
3. Admissions, identités, mouvements et parcours administratifs
4. Dossier patient, prescriptions et circuit du médicament
5. Urgences, bloc opératoire et soins critiques
6. Laboratoire, imagerie et plateaux techniques
7. Activité, financement et chaîne de facturation
8. Infrastructures, terminaux et dispositifs médicaux connectés
9. Interopérabilité, services numériques et coopération territoriale
10. Gouvernance des données, pilotage et transformation durable
11. Droits des personnes, qualité et cadre de confiance
12. Acheter, déployer et exploiter un service hospitalier
13. Exercices corrigés et fiches de mise en pratique

---

## 1. Comprendre l'hôpital, ses acteurs et ses décisions

### 1.1 Un établissement, plusieurs missions

Un établissement de santé organise des activités de prévention, diagnostic, soins et, selon son autorisation et son projet, réadaptation, enseignement ou recherche. Le périmètre d'activité dépend de sa situation juridique, de ses autorisations, de son implantation et de ses partenariats. Il existe notamment des établissements publics, privés d'intérêt collectif et privés à but lucratif : tous ne partagent pas les mêmes règles de gouvernance, de tarification ou d'achat.

Le SIH doit traduire ces différences sans perdre de vue un point commun : les professionnels coopèrent autour de parcours et de ressources limitées. Une personne peut être accueillie en consultation, hospitalisation complète ou de jour, urgence, soins à domicile, rééducation ou autre modalité selon l'offre autorisée. Un même parcours relie souvent ville, hôpital, médico-social et domicile. Cette continuité ne signifie pas que tous les intervenants ont accès à toutes les données.

Le périmètre du SI dépasse les limites d'un bâtiment. Un site, un service, un établissement juridique, un groupement, un sous-traitant et un partenaire sont des entités différentes. Pour chaque projet, il faut préciser qui porte l'activité, qui décide des finalités et moyens des traitements, qui exploite les outils et où s'appliquent les procédures.

### 1.2 Les acteurs à identifier

| Acteur ou fonction | Questions utiles pour le SI |
|---|---|
| Direction générale et directions fonctionnelles | Quelles missions, priorités, ressources et décisions d'arbitrage ? |
| Instances médicales et responsables cliniques | Quelles règles de prise en charge, risques et validations ? |
| Cadres et professionnels de terrain | Comment se déroule réellement le travail, y compris les exceptions ? |
| Pharmacie, laboratoire, imagerie et autres plateaux | Quelles exigences de traçabilité, validation et disponibilité ? |
| Admissions, facturation et finances | Quels événements administratifs et contrôles de droits ? |
| DIM et responsables de l'information médicale | Quels recueils, règles de codage et contrôles de cohérence ? |
| DSI, RSSI et équipes techniques ou biomédicales | Quelles dépendances, protections, maintenances et alertes ? |
| DPO, juridique, qualité et gestion des risques | Quelles obligations, informations aux personnes et analyses de risques ? |
| Patients, représentants et associations | Quels besoins de compréhension, d'accès, d'accompagnement et de recours ? |
| Partenaires et fournisseurs | Quels échanges, engagements, limites et modalités de continuité ? |

Un intitulé ne suffit pas à définir une responsabilité. Dans certains établissements les équipes sont mutualisées, dans d'autres non ; des responsabilités sont également partagées avec des partenaires ou un groupement. Recueillir l'organigramme applicable, les délégations et les contrats, puis vérifier qui agit effectivement.

### 1.3 Décider à plusieurs niveaux

La stratégie de l'établissement fixe des priorités de mission ; la stratégie numérique définit comment les soutenir ; la feuille de route transforme ces priorités en changements financés ; la gouvernance opérationnelle suit les incidents, risques et résultats. Ces niveaux doivent communiquer : un projet approuvé sans capacité d'exploitation ou sans temps médical disponible peut échouer malgré un bon dossier technique.

Exemple : l'objectif « réduire les délais de prise en charge » ne se transforme pas automatiquement en achat d'un agenda. Il faut d'abord comprendre la demande, l'offre, les critères d'orientation, les créneaux réellement disponibles, les annulations et les contraintes des professionnels. La technologie peut aider, mais elle ne crée pas à elle seule une capacité de soin.

**À retenir.** Le SIH reflète les missions et les règles de chaque organisation. Avant de concevoir, identifier le périmètre juridique, les activités, les décisions et les ressources.

---

## 2. Construire une architecture fonctionnelle du SIH

### 2.1 De l'activité à la capacité

Une **activité** est une action concrète, telle qu'accueillir une personne. Une **capacité métier** est l'aptitude durable à accomplir une famille d'actions, par exemple gérer l'identité et l'admission. Une **fonction applicative** est un service rendu par un système, par exemple créer un dossier administratif. Un produit peut couvrir plusieurs fonctions ; une fonction peut être répartie entre plusieurs produits.

Cette distinction évite deux pièges : croire qu'une fonction n'existe pas si aucun logiciel ne la porte, et croire qu'un logiciel couvre correctement toutes les fonctions annoncées par son fournisseur. Une fonction peut être assurée par une combinaison de documents papier, appels et procédures ; elle doit néanmoins être gouvernée et sécurisée.

### 2.2 Carte de référence

La carte suivante est une grille générique, à adapter aux activités autorisées et aux responsabilités réelles.

| Domaine | Capacités principales | Exemples de liens |
|---|---|---|
| Relation et accueil | Information, orientation, rendez-vous, admission, identité | Personne ↔ agenda ↔ gestion administrative |
| Parcours clinique | Évaluation, observations, prescriptions, résultats, transmissions, documents | Dossier patient ↔ pharmacie ↔ plateaux techniques |
| Organisation des soins | Mouvements, lits, ressources, plannings, coordination | Unités ↔ admission ↔ équipes |
| Plateau technique | Demande, réalisation, validation, restitution, archivage | Dossier ↔ laboratoire / imagerie / bloc selon le cas |
| Gestion | Activité, codage, facturation, achats, finances, RH, logistique | Événements cliniques et administratifs ↔ gestion |
| Coopération | Messagerie, documents partagés, orientation, télésanté | Professionnels internes ↔ partenaires autorisés |
| Socle transverse | Annuaire, identités numériques, accès, terminaux, réseau, stockage, sauvegarde | Toutes les applications ↔ services techniques |
| Gouvernance | Référentiels, qualité des données, sécurité, conformité, indicateurs, support | Contrôles sur l'ensemble des domaines |

### 2.3 Source d'autorité et référentiels

Pour chaque donnée importante, désigner une source d'autorité, le responsable de sa qualité et les règles de propagation des corrections. L'identité administrative, la structure de l'établissement, les unités, les professionnels, les actes, les médicaments et les emplacements sont des référentiels distincts. Aucune application n'est nécessairement la source de référence pour tous les champs.

Un référentiel doit gérer l'historique et les changements : fermeture d'une unité, fusion d'équipes, changement d'identité ou modification de nomenclature. Si un code est réutilisé sans historisation, un indicateur ancien peut être attribué à la mauvaise unité. Les systèmes consommateurs doivent connaître le sens et la date de validité des valeurs.

### 2.4 Exemple : une demande d'examen

Une prescription déclenche une demande ; le plateau vérifie sa recevabilité, réalise l'examen et valide le résultat ; le résultat est rendu disponible au demandeur dans les conditions appropriées. Chaque étape comporte identité, horodatage, statut et responsabilité. Le statut « envoyé » ne démontre ni réception, ni réalisation, ni validation médicale.

Pour cartographier cet échange, identifier les applications, le transport, le format, la source des identifiants, les états, les accusés, les délais, les erreurs, les procédures de correction et les contrôles d'accès. Ajouter les opérations manuelles qui existent réellement : un fichier tableur ou un appel de confirmation peut être une dépendance critique.

### 2.5 Arbitrer la cible

Une application unique peut simplifier certains usages mais concentrer le risque et accroître la dépendance à un fournisseur. Plusieurs applications spécialisées peuvent répondre à des besoins précis mais multiplier interfaces, comptes et cohérences à maintenir. Une plateforme d'intégration peut réduire certains couplages directs mais devient elle-même un composant critique.

Comparer les options sur les parcours, les capacités et les preuves : ergonomie, sécurité, interopérabilité, continuité, coûts, capacité d'évolution et sortie. Documenter les responsabilités aux frontières. La cible doit rester réalisable par étapes, avec une gestion explicite de la coexistence entre anciens et nouveaux systèmes.

**À faire.** Dessiner une carte en trois couches : processus, fonctions, applications. Pour chaque flèche, ajouter responsable, objet, sens et mécanisme de suivi d'échec.

---

## 3. Admissions, identités, mouvements et parcours administratifs

### 3.1 La chaîne administrative

L'accueil administratif identifie la personne, enregistre le contexte de venue, collecte les informations nécessaires et organise les démarches administratives applicables. Il alimente la planification, l'affectation dans les unités, l'activité, la facturation et parfois les échanges avec des partenaires. La qualité de cette chaîne influence la sécurité de la prise en charge autant que la qualité de gestion.

Il faut distinguer la **personne** et son identité, la **venue ou le séjour** correspondant à un contexte de prise en charge, et les **mouvements** décrivant des changements d'unité ou de situation. Les appellations et structures exactes dépendent du logiciel et des règles locales. Confondre deux venues d'une même personne, ou déplacer une venue sous une identité erronée, peut affecter dossier, résultats, codage et facturation.

### 3.2 Identité et identitovigilance

Le recueil d'identité applique le référentiel national d'identitovigilance et les procédures locales : interrogation, contrôle des traits, preuve adaptée, traitement des doutes et qualification de l'INS lorsque les conditions applicables sont réunies. Une identité récupérée n'est pas nécessairement qualifiée. Les identifiants locaux, l'INS et les identifiants techniques ont des rôles différents.

Les anomalies habituelles à anticiper comprennent doublon, collision entre personnes, homonymie, erreur de date, changement d'état civil, identité provisoire et correction après envoi d'un document. La cellule d'identitovigilance ou fonction désignée traite les cas selon les règles locales. Une fusion ou défusion exige évaluation des conséquences, droits adaptés, traçabilité et propagation contrôlée. Dans une urgence, l'absence de certitude administrative ne doit pas retarder une prise en charge nécessaire ; une procédure sécurisée d'identité provisoire est prévue.

### 3.3 Mouvements et disponibilité des ressources

Une admission, un transfert interne ou une sortie modifie l'organisation, la localisation et les informations nécessaires aux équipes. Les événements peuvent aussi alimenter restauration, logistique, gestion des lits, facturation et statistiques. Le SI doit distinguer l'événement réel de son enregistrement, car un mouvement saisi en retard ou corrigé peut produire des états contradictoires.

Exemple : si l'application de gestion des lits reçoit une sortie avant que l'unité ait effectivement libéré et préparé la chambre, la place peut apparaître disponible trop tôt. À l'inverse, une sortie réelle non saisie peut masquer une capacité. Les métiers définissent donc le sens des statuts, les responsables et les moments de confirmation.

### 3.4 Planifier sans exclure

Un agenda relie une demande à un créneau, une ressource, un lieu et des informations nécessaires à la préparation. Il doit gérer annulations, remplacements, indisponibilités, erreurs de contact et changements de modalité. Les rappels automatisés requièrent un numéro ou une adresse fiables, un contenu adapté à la confidentialité et un canal autorisé.

Le parcours ne peut dépendre exclusivement d'une application mobile ou d'un accès Internet. Prévoir un canal alternatif, une assistance, des documents accessibles et un traitement des situations où la personne ne peut être jointe. Les règles de priorisation relèvent des responsables compétents ; l'outil doit les rendre explicites et auditables.

### 3.5 Cas fictif : doublon découvert après admission

Une personne est enregistrée en urgence sous une identité provisoire. Plus tard, une identité existante est retrouvée. Avant correction, l'équipe compare les traits et applique la procédure locale ; elle ne fusionne pas sur le seul rapprochement de nom. Elle identifie les documents, prescriptions et résultats déjà rattachés, prend une décision par une personne autorisée, la trace et contrôle la propagation aux systèmes dépendants. Les anomalies restantes sont attribuées à des responsables.

**Points de contrôle :** existence d'une identité provisoire clairement signalée ; suspension des automatisations dangereuses ; circuit d'escalade ; test de correction ; preuve de rapprochement ; protection des données des deux personnes si l'hypothèse d'homonymie est confirmée.

---

## 4. Dossier patient, prescriptions et circuit du médicament

### 4.1 Rôle du dossier patient informatisé

Le dossier patient informatisé (DPI) rassemble ou rend accessibles les informations nécessaires à la prise en charge selon le périmètre de l'établissement : observations, documents, prescriptions, résultats, transmissions et autres éléments pertinents. Il ne se confond pas avec le dossier administratif, un simple stockage de documents, ni automatiquement avec le dossier médical partagé national.

Le dossier doit permettre de retrouver l'information utile, son auteur, sa date, son statut et sa provenance. Une note brouillon, une prescription active, un document validé et un résultat corrigé n'ont pas la même valeur opérationnelle. Les corrections doivent être traçables selon les règles applicables ; une copie d'un contenu ancien ne doit pas être présentée comme une observation nouvelle.

La structuration permet contrôles, calculs et échanges ; le texte libre reste utile pour le raisonnement professionnel. Le bon équilibre dépend de l'usage. Des champs obligatoires mal conçus peuvent conduire à des valeurs fictives, du copier-coller ou une surcharge de saisie.

### 4.2 De la prescription à l'administration

Le circuit du médicament comprend, selon les organisations et les textes applicables, la prescription, l'analyse pharmaceutique, la dispensation, la préparation, l'administration et la surveillance. Chaque étape a ses acteurs, ses décisions, ses données et sa traçabilité. Le système doit rendre visibles le médicament, la dose, la voie, le rythme, les modifications, les arrêts et le contexte utiles aux professionnels autorisés.

Un statut « prescrit » ne signifie pas « dispensé » ; un médicament dispensé n'est pas nécessairement administré ; une administration prévue ne prouve pas qu'elle a eu lieu. Les annulations, refus, omissions, substitutions et interruptions sont traités selon les règles cliniques et pharmaceutiques applicables. Le SI doit permettre d'indiquer les états réellement constatés et les corrections.

Les référentiels de médicaments, unités et modalités doivent être maintenus. Les contrôles automatisés, par exemple sur des interactions ou des doses, dépendent de la qualité des données et de leur paramétrage. Trop d'alertes peu pertinentes entraînent une fatigue des utilisateurs ; l'absence d'alerte ne garantit pas l'absence de risque.

### 4.3 Rapprochement des traitements et transitions

Lors d'une entrée, d'un transfert ou d'une sortie, plusieurs listes peuvent coexister : traitement déclaré, ordonnance externe, prescription hospitalière et traitement prévu pour le relais. Leur comparaison requiert une organisation et une responsabilité clinique/pharmaceutique définies. L'outil doit présenter les sources et différences, sans décider seul quel traitement est approprié.

Une transition sûre suppose de documenter les décisions, confirmer les destinataires autorisés et fournir une information adaptée à la personne. Le partage de documents suit les règles applicables ; un document ne doit pas être diffusé intégralement simplement parce qu'une interface le permet.

### 4.4 Droits et traçabilité

Les habilitations reposent sur le rôle, la participation à la prise en charge et le besoin d'accès, en tenant compte des exceptions légales. Les fonctions de consultation urgente ou exceptionnelle sont encadrées, motivées et revues. Les journaux doivent permettre de reconstituer les actions pertinentes, sans exposer inutilement des données sensibles aux administrateurs et aux équipes d'exploitation.

Les professionnels, responsables médicaux et DPO définissent les cas particuliers : mineurs, personnes protégées, données sensibles, correction, communication et restrictions applicables. Une personne ayant une responsabilité de support technique n'a pas automatiquement besoin de consulter les contenus cliniques.

### 4.5 Tester l'outil en situation réelle

La recette inclut prescription initiale, changement, arrêt, patient homonyme, mauvais dossier, unité incohérente, information manquante, modification simultanée, indisponibilité, administration non réalisée et reprise après coupure. Les tests utilisent des données fictives ou un environnement validé. Ils sont exécutés avec les professionnels concernés et vérifient l'ensemble du processus, y compris les alertes et les documents de sortie.

**À retenir.** Le DPI soutient les décisions et la traçabilité ; il ne remplace ni les responsabilités professionnelles ni les contrôles de sécurité du soin.

---

## 5. Urgences, bloc opératoire et soins critiques

Ces domaines ne sont pertinents que pour les établissements ou partenaires qui les assurent. Les exemples ci-dessous n'impliquent aucune activité de ce type au CHMD.

### 5.1 Urgences : temps, incertitude et coordination

Un parcours aux urgences peut comprendre accueil, qualification initiale, orientation, examens, soins, réévaluation et décision de sortie, transfert ou hospitalisation. L'ordre et les responsabilités dépendent des procédures cliniques et de l'organisation locale. Le SI doit permettre d'identifier rapidement la personne ou d'utiliser une identité provisoire sécurisée, de suivre son emplacement et son statut, et de rendre visibles les informations nécessaires aux professionnels habilités.

La mesure de délai exige des événements bien définis : arrivée physique, enregistrement administratif, première évaluation, décision médicale et départ ne sont pas interchangeables. Un tableau d'affluence fiable dépend de la saisie des événements et de leur correction. Une entrée rétroactive ou un changement d'horodatage doit être identifiable.

En situation de forte affluence ou d'indisponibilité, des procédures dégradées doivent préserver l'identification, la traçabilité et la communication. Les modalités de priorisation relèvent des professionnels et des protocoles ; elles ne doivent pas être déduites d'un classement informatique non validé.

### 5.2 Bloc opératoire : coordonner une chaîne de ressources

Un système de bloc peut gérer la programmation, les salles, les équipes, les équipements, les étapes de l'intervention, la traçabilité et les échanges avec la stérilisation ou d'autres services. Sa valeur tient à la cohérence entre prévision et événements réellement constatés : une plage réservée n'est pas une intervention réalisée ; un changement de salle doit être répercuté aux équipes et systèmes concernés.

Les contrôles de sécurité clinique, dont les vérifications d'identité et de procédure, suivent les recommandations et les protocoles applicables. L'outil peut aider à tracer une vérification mais une case cochée ne prouve pas à elle seule que la vérification collective a été réalisée. Toute modification du workflow doit être validée par les professionnels concernés.

Les échanges avec pharmacie, dispositifs médicaux, stocks, stérilisation et codage nécessitent des identifiants et statuts cohérents. L'indisponibilité du SI implique une organisation de continuité et un rapprochement des informations après reprise.

### 5.3 Soins critiques et surveillance

Les secteurs de surveillance intensive produisent de nombreuses données et alarmes issues d'équipements et d'applications. L'enjeu n'est pas seulement le volume : il faut associer la bonne mesure à la bonne personne et au bon moment, indiquer son origine, gérer les déconnexions, synchroniser les horloges et éviter qu'une valeur techniquement reçue soit considérée comme validée sans contrôle.

L'intégration de dispositifs biomédicaux nécessite coordination entre professionnels, ingénierie biomédicale, DSI et fournisseur. Les alarmes, modifications de paramètres et décisions cliniques restent régies par les procédures médicales et la documentation des dispositifs. Un tableau de bord secondaire ne doit pas être assimilé sans vérification à un système d'alarme clinique certifié ou validé pour cet usage.

### 5.4 Cas fictif : intervention reportée

Une intervention est reportée après programmation. Le système doit distinguer la décision, la modification du planning, l'information des équipes et la réaffectation des ressources. La pharmacie, la stérilisation ou l'unité concernée peuvent devoir être informées selon les flux prévus. La recette vérifie aussi le cas où une notification est rejetée : qui le voit, qui appelle si nécessaire et comment l'état final est-il confirmé ?

**À retenir.** Les secteurs à forte contrainte temporelle ont besoin de statuts explicites, d'informations fiables, de procédures dégradées et de contrôles humains adaptés.

---

## 6. Laboratoire, imagerie et plateaux techniques

### 6.1 Une chaîne commune : demander, réaliser, valider, restituer

Les plateaux techniques partagent un cycle : demande autorisée, identification, préparation, réalisation, contrôle ou validation selon les règles professionnelles, restitution au demandeur, conservation et correction éventuelle. Les responsabilités et exigences précises diffèrent entre biologie, imagerie, anatomopathologie et autres spécialités.

Le SI doit relier le bon patient, la bonne demande, le bon prélèvement ou examen et le bon résultat. Il doit également distinguer statut technique, validation professionnelle et consultation effective. La transmission d'un résultat ne démontre pas à elle seule qu'une situation urgente a été prise en compte.

### 6.2 Laboratoire

Le système de gestion de laboratoire peut recevoir des demandes, identifier des prélèvements, organiser les analyses, recueillir des mesures, aider à la validation et transmettre les résultats. Les équipements et automates, les logiciels et les procédures de qualité forment une chaîne ; leurs interfaces et leurs responsabilités doivent être documentées.

Une étiquette erronée, un prélèvement associé au mauvais patient ou une unité de mesure mal convertie peuvent avoir des conséquences graves. Les contrôles de concordance, l'identification au bon moment, les règles de rejet, les valeurs et unités, ainsi que la procédure de résultat corrigé sont à définir par les responsables compétents. La transmission d'un résultat critique exige un circuit et une confirmation adaptés aux protocoles locaux ; une alerte technique ne suffit pas nécessairement.

### 6.3 Imagerie

Le système de gestion de radiologie (RIS) organise notamment demandes, rendez-vous et comptes rendus ; le système d'archivage et de communication d'images (PACS) stocke et rend accessibles les images. D'autres composants peuvent assurer l'acquisition, l'interprétation, la diffusion et l'archivage. Les dénominations et périmètres varient selon les solutions.

Le standard DICOM est couramment utilisé pour les images et échanges associés, mais une conformité déclarée ne garantit pas que deux systèmes couvrent le même profil ou les mêmes workflows. Vérifier modalités, identifiants, listes de travail, rapprochements, disponibilité, sécurité, formats, métadonnées et corrections. Un compte rendu et les images correspondantes doivent rester reliés au bon examen et à la bonne personne.

### 6.4 Corrections et versions

Un résultat peut être corrigé après diffusion. Il faut identifier le document ou message remplacé, informer les destinataires concernés et rendre la version courante identifiable. Les applications consommatrices doivent traiter l'annulation ou la correction plutôt que d'ajouter silencieusement une seconde version contradictoire. Le mode opératoire inclut les destinataires externes lorsque cela est nécessaire et autorisé.

### 6.5 Cas fictif : erreur de rapprochement d'examen

Une demande est créée avec un identifiant provisoire. L'examen est réalisé avant que l'identité définitive soit confirmée. L'équipe applique la procédure locale de rapprochement ; elle vérifie les identifiants de demande et de résultat, documente la correction et contrôle la propagation dans le dossier, le système de plateau et les destinataires concernés. Les images ou résultats ne sont pas simplement copiés vers un autre dossier sans piste d'audit.

**À faire.** Recetter les erreurs d'identité, les valeurs avec unités inhabituelles, les résultats corrigés, les doublons, les transmissions différées et les reprises après indisponibilité.

---

## 7. Activité, financement et chaîne de facturation

### 7.1 Distinguer soin, activité codée et facture

La réalisation d'un soin, son enregistrement clinique, son codage dans un recueil et sa facturation éventuelle sont des opérations distinctes. Elles peuvent impliquer des professionnels, le DIM, les admissions, la facturation et les systèmes de gestion. Une information clinique utile ne correspond pas nécessairement à un acte facturable ; un enregistrement administratif ne prouve pas que le soin a été réalisé.

Le Programme de médicalisation des systèmes d'information (PMSI) regroupe des dispositifs de recueil et de traitement de l'information médicale, dont les modalités et nomenclatures diffèrent selon les champs d'activité et les campagnes. En psychiatrie, le RIM-P figure parmi les recueils applicables. Le codage et les règles de financement doivent être vérifiés dans les guides et textes en vigueur, avec le DIM et les fonctions financières.

### 7.2 Chaîne de bout en bout

1. La personne est accueillie et le contexte administratif enregistré.
2. Les données de couverture et autres éléments nécessaires sont recueillis et vérifiés selon le cadre applicable.
3. Les événements, actes et informations de prise en charge sont documentés par les professionnels compétents.
4. Les informations nécessaires au recueil sont codées, contrôlées et transmises selon les règles.
5. La facturation est préparée, contrôlée et transmise aux organismes ou personnes concernés selon les cas.
6. Les rejets, corrections, règlements et rapprochements sont suivis jusqu'à résolution.

Cette séquence est simplifiée : les étapes peuvent se chevaucher et les modalités varient selon l'activité et le statut de l'établissement. La sécurité des soins, les droits des personnes et la qualité du dossier ne doivent pas être subordonnés à la seule optimisation d'une facture.

### 7.3 Contrôles et rapprochements

Chaque interface de la chaîne doit préciser sa source, sa fréquence, son responsable et son circuit de correction. Les contrôles portent notamment sur identité, dates, mouvements, cohérence des unités, codage et statut de transmission. Un rejet doit être visible, qualifié et affecté. Une correction administrative susceptible d'affecter des données cliniques ne doit pas être faite sans procédure adaptée.

Les indicateurs financiers doivent être interprétés avec leurs limites : une facture rejetée peut résulter d'une donnée administrative erronée, d'une règle de gestion, d'un incident technique ou d'une évolution réglementaire. Compter uniquement le nombre de rejets sans identifier leur cause ne guide pas l'action.

### 7.4 Exemple de rapprochement fictif

Un séjour est enregistré avec une date de sortie qui diffère entre la gestion administrative et l'application de facturation. L'équipe vérifie d'abord l'événement réel et les justificatifs, puis identifie la source de référence et le sens des messages. Elle corrige dans l'application responsable, contrôle la propagation et documente le traitement du rejet. Modifier directement la valeur dans la seule facture peut masquer l'incohérence sans corriger la source.

### 7.5 Budget du SIH

Au-delà des recettes de soins, le pilotage économique du SI doit distinguer investissement initial, dépenses récurrentes et ressources internes mobilisées. Intégrer licences, infrastructure, hébergement, réseaux, sécurité, intégration, formation, maintenance, astreinte, migration et réversibilité. Évaluer les bénéfices non monétaires et éviter de promettre une économie de personnel sans hypothèse vérifiée.

**À retenir.** Une chaîne de gestion fiable relie événements réels, responsabilités métier et données cohérentes ; les règles varient selon le champ et doivent être actualisées.

---

## 8. Infrastructures, terminaux et dispositifs médicaux connectés

### 8.1 Les couches techniques

Une application dépend généralement de postes ou terminaux, d'un réseau local et étendu, de services d'identité, de serveurs, de stockage, de bases de données, de sauvegardes et parfois d'un hébergeur externe. Ces dépendances forment une chaîne : l'application peut être opérationnelle côté serveur mais inutilisable si l'annuaire, le DNS, le réseau ou l'authentification est indisponible.

La cartographie technique précise composants, propriétaires, versions, contrats, localisation pertinente, dépendances, surveillance, sauvegardes, temps de reprise et conditions d'accès. Elle doit inclure systèmes externalisés, applications anciennes et services mutualisés. Le niveau de détail doit suffire à une décision et à une reprise, sans exposer inutilement des informations sensibles.

### 8.2 Réseau et accès

Les postes cliniques, équipements biomédicaux, outils administratifs, invités et accès fournisseurs peuvent avoir des besoins et niveaux de confiance différents. La segmentation, le filtrage, l'authentification et la supervision sont conçus selon l'analyse de risques et les contraintes de fonctionnement. Vérifier les dépendances communes avant d'annoncer qu'une liaison est redondante.

Le téléaccès requiert identification, authentification adaptée au risque, droits limités, accès autorisé, surveillance et retrait. Les accès fournisseurs ne doivent pas rester ouverts indéfiniment par commodité. Documenter les procédures d'urgence, les contacts et les contrôles compensatoires lorsque des équipements ne supportent pas les mécanismes modernes.

### 8.3 Postes de travail et mobilité

Un poste partagé, un terminal mobile et un équipement dédié ne présentent pas les mêmes risques. Prévoir inventaire, configuration, mises à jour, antivirus ou protection adaptée, chiffrement si pertinent, verrouillage, effacement ou révocation en cas de perte, et support. Le temps de connexion et la facilité d'accès influencent le travail : un dispositif trop lent peut favoriser le partage de comptes ou le contournement.

Les terminaux utilisés près des patients nécessitent une attention à la confidentialité de l'écran, à la sécurité physique et aux procédures d'entretien. Les impressions sont minimisées, récupérées rapidement et éliminées selon les règles applicables.

### 8.4 Dispositifs médicaux et ingénierie biomédicale

Un dispositif médical connecté peut avoir une durée de vie, un cycle de mise à jour et des contraintes de sécurité différents d'un poste bureautique. Avant connexion, identifier finalité, fabricant, version, responsabilité de maintenance, accès réseau, données échangées, sécurité, alarmes, dépendances et procédure de mise hors service. Coordonner ingénierie biomédicale, DSI, RSSI, fournisseur et utilisateurs cliniques.

Les mises à jour et tests ne doivent pas compromettre la sécurité ou l'usage prévu du dispositif. Suivre la documentation et les recommandations du fabricant, les procédures locales et les obligations applicables. Lorsqu'une vulnérabilité ne peut être corrigée immédiatement, définir des mesures compensatoires, une décision de risque et une date de revue ; déconnecter ou modifier un équipement sans évaluation clinique peut lui-même créer un risque.

### 8.5 Hébergement, sauvegarde et réversibilité

Pour un hébergement externe de données de santé relevant du cadre HDS, vérifier la certification, les activités couvertes, la chaîne de sous-traitance et le contrat. Examiner également responsabilité d'exploitation, localisation et transferts, sauvegardes, chiffrement, accès d'administration, incidents, audits et sortie. HDS n'est pas une garantie de conformité globale.

Les sauvegardes doivent couvrir données, configurations, clés et composants nécessaires à la reprise, selon un plan approuvé. Tester la restauration, y compris en présence d'un annuaire indisponible ou d'une sauvegarde compromise. Une copie isolée ne dispense pas de contrôler son intégrité et la faisabilité du redémarrage.

**À retenir.** Une infrastructure est un service de bout en bout : disponibilité mesurée, accès maîtrisés, support, reprise et responsabilités contractuelles.

---

## 9. Interopérabilité, services numériques et coopération territoriale

### 9.1 Échanger le bon sens, pas seulement des octets

Un échange fiable exige accord sur les acteurs, les droits, l'événement, les données, le sens des codes, le format, le transport et les erreurs. Un message techniquement conforme peut être cliniquement inutilisable si l'unité, le contexte, l'identité ou la date sont mal compris. Le CI-SIS fournit des cadres et spécifications à examiner ; les profils et versions applicables doivent être établis pour chaque projet.

HL7 v2 et HL7 FHIR sont des familles de spécifications utilisées dans des contextes différents ; FHIR est fondé sur des ressources et peut être utilisé via des API ou d'autres modalités selon les profils. IHE décrit des profils d'intégration de workflows et de standards. DICOM traite des échanges d'imagerie et d'informations associées. Aucun de ces noms ne suffit à définir une interface utilisable : le contrat doit préciser profils, versions et contraintes.

### 9.2 Services nationaux : rôles distincts

| Service ou dispositif | Finalité générale | Vigilance |
|---|---|---|
| INS et téléservice associé | Référencer les données de santé avec une identité nationale dans les conditions prévues | Vérification de l'identité et qualification selon les règles applicables |
| MSSanté | Faciliter des échanges sécurisés entre acteurs habilités, selon le cadre du service | Bon destinataire, contenu nécessaire, droit de partage et suivi |
| DMP / Mon espace santé | Permettre le partage ou l'accès à des informations de santé selon leurs fonctions et règles | Droits, alimentation pertinente, information et choix de la personne selon le cas |
| Pro Santé Connect | Faciliter l'authentification des professionnels auprès de services compatibles | Authentification distincte des autorisations locales et du besoin d'en connaître |
| Annuaires et référentiels de santé | Identifier acteurs, structures et coordonnées selon les sources disponibles | Qualité, mise à jour, rapprochement et portée des données |

Le détail des fonctionnalités, conditions d'accès, obligations et versions évolue. Vérifier les guides officiels de l'ANS et des organismes responsables. Aucun service technique ne dispense de respecter le secret professionnel et les droits des personnes.

### 9.3 Le contrat d'interface

Un contrat d'interface documente :

1. Le besoin métier et l'événement déclencheur.
2. Les organisations émettrice et destinataire, leurs responsabilités et leurs contacts.
3. Les données, leur source d'autorité, leur finalité et leur durée de conservation.
4. L'identification des personnes, professionnels, documents et événements.
5. Le format, le profil, la version, les codes, unités et règles de transformation.
6. Le transport, l'authentification, le chiffrement, les accès et les journaux.
7. Les délais, accusés, contrôles, doublons, rejets et corrections.
8. Les essais, la supervision, le support, le plan de continuité et la gestion des changements.

La recette doit couvrir des séquences complètes, pas seulement des messages isolés : création, modification, annulation, réception tardive, répétition, reprise après coupure et correction d'identité. Définir les règles de réconciliation pour éviter les doublons lors des renvois.

### 9.4 Coopérer sans confondre les responsabilités

Les échanges avec la médecine de ville, un autre établissement ou une structure médico-sociale peuvent améliorer la continuité si la finalité et les responsabilités sont claires. Il faut distinguer partage au sein d'une équipe de soins et échanges avec d'autres professionnels ou organismes ; les conditions juridiques peuvent différer. Le canal sécurisé protège le transport mais ne prouve pas, à lui seul, que le destinataire était autorisé à recevoir tout le contenu.

Le projet doit prévoir les changements de partenaire, les adresses erronées, les indisponibilités, l'information de la personne et la gestion d'une erreur de destinataire. Une convention ou un contrat décrit les rôles nécessaires ; sa qualification juridique dépend de la situation et doit être analysée.

### 9.5 Cas fictif : résultat transmis mais non intégré

Un plateau transmet un résultat ; le transport confirme la réception mais l'application destinataire rejette le document à cause d'un identifiant non reconnu. Sans supervision métier, le demandeur croit à tort que le résultat est accessible. La solution comprend une file d'erreurs visible, un responsable, un délai de traitement et un mécanisme de confirmation après correction. Le transport reste nécessaire, mais il n'est pas la preuve du résultat métier.

**À retenir.** L'interopérabilité est un accord durable entre organisations, sémantique et technologie ; elle doit être maintenue après le déploiement.

---

## 10. Gouvernance des données, pilotage et transformation durable

### 10.1 Données opérationnelles et données de pilotage

Le dossier opérationnel sert d'abord à l'activité et à la prise en charge. Les tableaux de bord et entrepôts servent à des finalités d'analyse ou de pilotage qui doivent être définies et autorisées. Le transfert vers un environnement analytique ne rend pas les données libres d'usage. Une donnée pseudonymisée reste personnelle si une réidentification est possible ; une agrégation sur de faibles effectifs peut révéler des personnes.

Pour chaque usage, préciser responsable, finalité, fondement et condition applicables aux données de santé, sources, périmètre, destinataires, information, accès, conservation et sécurité, avec le DPO et les responsables concernés. Les projets de recherche et les réutilisations nécessitent un examen spécifique des règles et formalités applicables ; ne pas supposer qu'un consentement ou une autorisation suffit dans tous les cas.

### 10.2 La fiche de donnée et la qualité

Une fiche utile décrit nom, définition, type, valeurs autorisées, source, propriétaire, fréquence, contrôles, provenance, accès et conditions de conservation. Pour un indicateur, ajouter numérateur, dénominateur, exclusions, période et limites. Une donnée peut être techniquement complète mais fausse ; une donnée exacte à une date peut être périmée pour un autre usage.

Exemples de contrôles : cohérence chronologique, unicité d'un identifiant dans un périmètre, présence d'un responsable, cohérence entre unités, taux de champs manquants et rapprochement avec une source autorisée. Chaque contrôle doit identifier qui traite l'écart, comment et dans quel délai ; sinon il produit seulement une liste d'erreurs.

### 10.3 Mesurer un service numérique

La disponibilité technique se mesure avec un périmètre et une fenêtre définis. Par exemple, un service disponible 99 % du temps sur une période de 30 jours représente environ 7 h 12 min d'indisponibilité si cette mesure couvre toutes les heures ; cela ne dit rien de la répartition des coupures ni de leur impact clinique. Un taux calculé pendant les seules heures ouvrées ou excluant certaines dépendances n'est pas directement comparable.

Associer aux mesures techniques les incidents vus par les utilisateurs, délais de rétablissement, erreurs fonctionnelles, échecs de flux, recours au mode dégradé et effets sur le travail. Définir les indicateurs avant le projet et éviter de tirer une conclusion causale d'une simple variation après déploiement.

### 10.4 Pilotage de portefeuille

Pour chaque projet, documenter objectif, sponsor, bénéfices, coûts, risques, dépendances, ressources, échéance, décision et critères d'arrêt. Le comité compare les demandes à la capacité réelle des équipes. Un projet réglementaire urgent peut déplacer un projet d'amélioration ; la décision est explicitée et ses conséquences suivies.

Un projet passe en exploitation avec un propriétaire de service, un budget, une documentation, une formation, une surveillance, une procédure de support et un plan de sortie. Prévoir une revue des bénéfices quelques mois après mise en service et un retrait des fonctions inutiles ou non maintenables.

### 10.5 Sobriété et durabilité

La transition numérique consomme matériel, énergie, réseau et temps humain. Une démarche de sobriété examine durée de vie et réparabilité des équipements, renouvellement raisonné, volume de stockage, impressions, partage d'infrastructures lorsque pertinent et accessibilité. Elle ne doit pas sacrifier la sécurité, l'hygiène, la continuité ou les besoins de soin.

Avant de multiplier les tableaux de bord, les extractions ou les outils d'IA, vérifier qu'ils répondent à une décision, que leurs données sont disponibles de manière licite et que leur maintenance est financée. Retirer un outil redondant après une migration vérifiée peut être plus utile qu'en ajouter un nouveau.

**À retenir.** La gouvernance des données organise finalité, qualité, sécurité et responsabilité ; le pilotage sert une décision et doit rendre ses limites visibles.

---

## 11. Droits des personnes, qualité et cadre de confiance

### 11.1 Des droits à traduire en processus

La confiance dans le SIH ne se réduit pas à empêcher les intrusions. Les personnes doivent pouvoir être informées sur les usages de leurs données et exercer leurs droits dans les conditions prévues par les textes. Les professionnels doivent savoir traiter les demandes, identifier les responsables et ne pas promettre un droit absolu lorsque son exercice dépend d'exceptions ou de règles particulières.

Il faut distinguer plusieurs questions :

- La communication ou l'accès au dossier de santé, régi par les dispositions de santé applicables et les procédures locales.
- Les droits relatifs aux données personnelles, dont les conditions d'exercice et limites dépendent notamment du RGPD et du contexte.
- Les règles d'information, de partage, d'opposition ou de consentement applicables à une situation particulière de soin, de recherche ou d'échange.
- Les choix et fonctions offerts par les services numériques nationaux, selon leurs règles propres.

Une même personne peut formuler ces demandes dans un langage non juridique. L'accueil doit savoir orienter la demande sans imposer au demandeur de connaître l'organisation interne. Le service compétent vérifie l'identité et la qualité du demandeur selon la procédure applicable, rassemble les éléments nécessaires et répond dans les conditions légales. Le DPO, les affaires juridiques et les responsables médicaux sont sollicités lorsque nécessaire.

### 11.2 Concevoir l'information et l'exercice des droits

L'information doit être compréhensible et accessible : finalités, catégories de destinataires, droits, contact et autres mentions requises selon le traitement. Un affichage général peut être utile mais ne couvre pas forcément toutes les situations. Il faut prévoir des supports adaptés aux personnes en situation de handicap, aux personnes ne maîtrisant pas le numérique et aux situations de vulnérabilité.

Les demandes reçues alimentent un registre opérationnel minimal : date, canal, demandeur ou représentant vérifié, objet, responsable du suivi, échéance applicable, décision, réponse et éventuelles suites. Ce registre est lui-même protégé et conservé selon les règles de l'établissement. Il ne faut pas y recopier inutilement le contenu du dossier médical.

Les situations impliquant des mineurs, des personnes protégées, des représentants, des proches ou des personnes décédées appellent une analyse spécifique. Les droits et conditions d'accès ne sont pas identiques dans tous les cas. Les équipes suivent les procédures et sollicitent les fonctions compétentes au lieu de créer une règle générale dans l'interface.

### 11.3 Conservation, archivage et suppression

Une donnée active, une sauvegarde technique et une archive à conserver n'ont pas la même finalité. Une politique de conservation identifie les catégories de données, règles et durées applicables, points de départ, événements pouvant les modifier, responsables, lieux de stockage, accès et conditions de destruction. Les durées et exceptions doivent être déterminées selon les textes et le contexte ; il serait trompeur d'annoncer ici une durée unique pour tous les documents hospitaliers.

L'archivage doit préserver lisibilité, intégrité, contexte, date, provenance et capacité de retrouver l'information durant la période requise. Changer de logiciel ne permet pas de supprimer les données dont la conservation reste nécessaire. La destruction doit être autorisée, tracée et adaptée aux supports et aux obligations applicables ; les copies, exports et sauvegardes sont pris en compte dans la stratégie.

### 11.4 Qualité et gestion des événements indésirables

Un incident de SI peut contribuer à un événement indésirable associé aux soins : donnée absente, résultat mal attribué, prescription non transmise ou écran ambigu. À l'inverse, un incident déclaré comme « erreur utilisateur » peut révéler un défaut de conception, de formation ou d'organisation. Les circuits de signalement qualité, sécurité des soins, cybersécurité et protection des données doivent donc être coordonnés sans être confondus.

Les équipes qualifient les conséquences réelles ou possibles, sécurisent la situation, informent les responsables compétents et conservent les éléments nécessaires à l'analyse. La gestion des notifications et déclarations dépend de la nature et de la gravité de l'événement. Les professionnels n'ont pas à choisir seuls entre plusieurs circuits : un point d'entrée clair et une coordination interne sont préférables.

### 11.5 Cas fictif : demande de dossier et informations éparses

Une personne demande l'accès à son dossier après plusieurs venues. Les informations sont réparties entre un DPI, un système d'imagerie et un système de laboratoire. L'équipe applique la procédure de vérification du demandeur et identifie les systèmes et périodes concernés. Les responsables compétents déterminent le contenu communicable et les conditions applicables. Le service répond par un canal adapté, vérifie le destinataire et trace la réponse sans créer une copie non maîtrisée.

**Leçon.** La capacité à répondre à une demande dépend de l'architecture : inventaire des sources, identité, provenance, accès autorisés, qualité et capacité d'export sont des prérequis, pas seulement des sujets juridiques.

---

## 12. Acheter, déployer et exploiter un service hospitalier

### 12.1 Formuler le besoin indépendamment du produit

Un projet commence par une situation problématique documentée, pas par une marque ou une fonctionnalité à la mode. Décrire le service attendu à travers des parcours : contexte, acteurs, volume indicatif, exceptions, exigences de sécurité et continuité, contraintes d'interopérabilité et résultats mesurables. Séparer ce qui est obligatoire, souhaitable et hors périmètre. Faire valider les exigences par les professionnels et responsables concernés.

Un cahier des charges utile demande des preuves : démonstration sur scénarios, documentation d'interface, garanties de support, conditions de sécurité, plan de migration et de réversibilité, références comparables et coût complet. Un tableau de cases « oui/non » sans démonstration masque les limites et développements spécifiques.

### 12.2 Achat et contractualisation

Les règles d'achat et de mise en concurrence dépendent du statut de l'établissement, de l'objet et du montant du marché. Les équipes achats et juridiques déterminent la procédure et les obligations applicables. Les besoins métiers et techniques doivent être exprimés assez tôt pour permettre une comparaison équitable et réaliste.

Le dossier contractuel précise au minimum périmètre et livrables, responsabilités, planning, prix et révisions, niveaux de service, maintenance, évolutions, hébergement et sous-traitance, protection des données, sécurité, gestion des incidents, audit, réversibilité, propriété ou droits d'usage nécessaires, et conditions de sortie. Les engagements mesurables indiquent également méthode de calcul, période, exclusions et modalités de preuve.

La réversibilité ne se limite pas à « récupérer la base ». Il faut vérifier format et intelligibilité des exports, documents joints, métadonnées, historiques, identifiants, correspondances, droits d'accès nécessaires et documentation. Tester un échantillon de sortie avant l'échéance du contrat ; prévoir coût, assistance, durée, sécurisation et destruction des copies selon les règles.

### 12.3 Migration : une chaîne vérifiable

La migration comporte inventaire, analyse de qualité, mapping des données, transformations, essais, validation, bascule, rapprochement et traitement des écarts. Un mapping indique, pour chaque champ cible, sa source, sa signification, les conversions, les valeurs manquantes et le responsable qui valide la règle. Les documents et leurs métadonnées doivent rester associés à la bonne personne et au bon contexte.

Un plan de rapprochement compte les éléments attendus et reçus par catégorie, puis vérifie un échantillon métier représentatif, dont situations rares ou sensibles. Un total identique ne garantit pas la bonne attribution : cent documents migrés peuvent comprendre deux documents échangés entre dossiers. Les contrôles doivent porter à la fois sur les volumes, l'identité, le contenu, les dates, les statuts et l'accès.

La répétition de migration mesure la durée réelle, les erreurs, les actions manuelles et la possibilité de retour. La décision de bascule précise seuils d'acceptation, décideur, contacts et plan de retour. Si des modifications sont effectuées dans le nouveau système, le retour arrière doit expliquer comment elles sont conservées et réconciliées.

### 12.4 Du projet au service

La mise en production marque le début de l'exploitation. Le passage de relais vérifie :

| Domaine | Preuve attendue |
|---|---|
| Responsabilités | Propriétaire métier, responsable technique, support et fournisseurs désignés |
| Documentation | Architecture, configurations, interfaces, procédures et contacts à jour |
| Accès | Rôles validés, comptes techniques inventoriés, retrait et revue prévus |
| Sécurité | Risques arbitrés, correctifs, alertes et circuit d'incident organisés |
| Exploitation | Supervision, sauvegardes, restauration, capacité et maintenance définies |
| Continuité | Mode dégradé et reprise testés selon la criticité |
| Adoption | Formation par rôle, supports, accompagnement et traitement des retours |
| Évaluation | Référence initiale, indicateurs, responsable et date de revue |

Un transfert de dossier sans transfert de compétences ne suffit pas. Prévoir une période de soutien renforcé, les escalades et les ressources nécessaires au traitement des incidents et demandes.

### 12.5 Coût complet : exemple fictif

Une solution coûte 100 unités à l'acquisition, puis 25 unités par an pendant cinq ans. L'intégration et la migration coûtent 40 unités ; la formation et l'accompagnement 20 ; le coût de sortie prévu est de 15. Sans actualisation financière, inflation ni autres dépenses, le coût total estimé sur cinq ans est **100 + 5 × 25 + 40 + 20 + 15 = 300 unités**. Ce calcul pédagogique n'est ni un devis ni un budget type.

Une comparaison réelle doit intégrer temps des équipes internes, infrastructure, sécurité, évolutions, consommations, coûts variables, risques et hypothèses de durée. Elle distingue engagements certains et estimations. Les bénéfices sont chiffrés seulement lorsqu'une méthode et des hypothèses vérifiables existent ; une amélioration de sécurité ou de qualité peut rester qualitative.

### 12.6 Gérer les changements et les incidents récurrents

Un changement est évalué avant exécution : impact, fenêtre, dépendances, tests, validation, communication, surveillance et retour. Un changement urgent suit une voie accélérée mais reste documenté et réexaminé. Une revue des incidents récurrents peut révéler un problème structurel : configuration, capacité, défaut d'interface, ergonomie ou formation.

Le centre de services qualifie l'incident par impact et urgence, pas seulement par l'identité de la personne qui appelle. Il informe les équipes des solutions temporaires et du retour à la normale. Un incident clos techniquement doit être confirmé dans le contexte métier lorsque c'est nécessaire.

**À retenir.** Le choix, la migration et l'exploitation constituent un même cycle : un achat réussi est celui d'un service soutenable, contrôlable et réversible.

---

## 13. Exercices corrigés et fiches de mise en pratique

### Exercice 1 — Identifier les couches d'un incident

**Situation fictive.** Une infirmière ne peut ouvrir le dossier patient. Le poste fonctionne ; un collègue accède au dossier depuis une autre unité. L'assistance constate ensuite qu'une modification récente du profil a retiré un droit nécessaire.

**Questions.** Quel est le symptôme ? Quelles hypothèses faut-il considérer avant diagnostic ? Quel contrôle évite la répétition ?

**Corrigé.** Le symptôme est une impossibilité d'accès au dossier pour une utilisatrice dans un contexte donné. Avant diagnostic, examiner notamment identité numérique, rôle, application, poste, réseau et périmètre du dossier ; le fait qu'un collègue y accède n'exclut pas un problème local ou d'habilitation. Ici, la cause observée est une modification de profil. La correction doit être autorisée et tracée. Une recette des changements de profils, une validation métier et une revue périodique des accès réduisent le risque ; l'extension générale des droits ne serait pas une réponse proportionnée.

### Exercice 2 — Définir un indicateur

**Situation fictive.** La direction souhaite mesurer les rendez-vous non honorés. Sur une période, l'agenda contient 120 rendez-vous : 10 sont annulés à l'avance par les patients, 5 sont annulés par le service, 15 sont non honorés et 90 ont lieu.

**Question.** Calculer le taux si la définition choisie exclut les 15 rendez-vous annulés du dénominateur.

**Corrigé.** La population éligible est de 120 − 10 − 5 = 105 rendez-vous. Le taux est de 15 / 105, soit environ **14,3 %**. Si les annulations étaient incluses, le dénominateur serait différent ; les résultats ne seraient pas directement comparables. Avant usage réel, définir les sources, les annulations tardives, reprogrammations, doublons et données manquantes.

### Exercice 3 — Reconnaître un flux incomplet

**Situation fictive.** Une application A transmet chaque nuit à B une liste de rendez-vous. Le fournisseur confirme que le fichier est déposé, mais personne ne surveille les rejets de B.

**Question.** Pourquoi le flux n'est-il pas maîtrisé et que faut-il documenter ?

**Corrigé.** Le dépôt ne prouve pas l'intégration ni la cohérence des rendez-vous. Définir responsables, format et version, identité, règles d'ajout/modification/annulation, accusés, contrôles, délai, file de rejets, gestion des doublons, reprise et rapprochement périodique. Tester un fichier invalide, une annulation, un renvoi et une coupure. Les équipes doivent savoir qui reçoit et traite les anomalies.

### Exercice 4 — Choisir un objectif de reprise

**Situation fictive.** Une unité estime qu'au-delà de quatre heures d'indisponibilité d'un service, les conséquences deviennent difficiles à maîtriser. Le fournisseur annonce un rétablissement en huit heures et une sauvegarde quotidienne.

**Question.** Que peut-on conclure ?

**Corrigé.** Il existe un écart entre le besoin exprimé et le délai annoncé. Une sauvegarde quotidienne ne démontre pas à elle seule une perte maximale de données acceptable : il faut connaître l'heure de sauvegarde, son succès, les journaux, les mécanismes de restauration et les résultats des tests. Qualifier les impacts avec les métiers, étudier continuité et solutions techniques, puis faire arbitrer le risque et les moyens. Ne pas annoncer un RTO de quatre heures sans preuve que la chaîne complète peut l'atteindre.

### Exercice 5 — Examiner une proposition d'IA

**Situation fictive.** Un fournisseur propose de résumer automatiquement des comptes rendus à partir de données réelles envoyées vers un service externe.

**Questions.** Quelles questions poser avant tout essai ? Quel résultat justifie l'arrêt ?

**Corrigé.** Définir finalité, données, utilisateurs, bénéfice, alternative sans IA, responsabilités, cadre légal, information, AIPD si requise, hébergement, sous-traitants, transferts, conservation, réutilisation éventuelle par le fournisseur, sécurité et classification réglementaire. Définir un protocole d'évaluation des erreurs, omissions et biais avec un contrôle humain réel. Arrêter si les autorisations ou contrôles indispensables manquent, si les erreurs dépassent les seuils validés, ou si la vérification humaine n'est pas possible dans les conditions prévues.

### Fiche 1 — Évaluer un domaine fonctionnel

| Question | Réponse à documenter |
|---|---|
| Quelle mission et quel parcours ? | Début, fin, bénéficiaires et exceptions |
| Qui est responsable ? | Métier, technique, données, sécurité et support |
| Quelles données ? | Sources, qualité, identité, accès, conservation |
| Quelles applications et interfaces ? | Périmètres, dépendances, fournisseurs et versions |
| Quels risques ? | Impact clinique, confidentialité, intégrité, disponibilité |
| Quelles preuves ? | Tests, contrôles, incidents, exercices et décisions |
| Quelle évolution ? | Bénéfice attendu, prérequis, coût total et mesure |

### Fiche 2 — Préparer un atelier de cartographie

**Avant :** choisir un parcours et une question de décision ; identifier les participants et leurs responsabilités ; réunir procédures et schémas disponibles ; utiliser des exemples fictifs ou des données autorisées.

**Pendant :** décrire les événements dans l'ordre ; noter acteurs, outils, données, contrôles et délais ; identifier les variantes, les erreurs et les contournements ; distinguer faits observés et hypothèses.

**Après :** faire valider la carte ; attribuer les inconnues et anomalies ; relier les risques à des actions ; fixer une date de revue. Ne pas ajouter de données personnelles à la carte si elles ne sont pas nécessaires.

### Fiche 3 — Contrôler une modification

Avant mise en service, confirmer besoin et responsable, environnement de test, périmètre des utilisateurs, sécurité, interfaces, compatibilité, données, sauvegarde, retour arrière, fenêtre, formation et support. Après mise en service, vérifier les parcours métier, surveiller les anomalies, corriger ou revenir en arrière selon les critères définis. Enregistrer la décision et actualiser la cartographie.

### Fiche 4 — Questions de révision

1. Pourquoi une source de référence doit-elle être définie par donnée et non uniquement par application ?
2. Quelle différence existe-t-il entre un accusé de transport, une intégration réussie et une prise en compte métier ?
3. Pourquoi un compte nominatif ne suffit-il pas à justifier l'accès à l'intégralité d'un dossier ?
4. Quelles étapes relient un soin réalisé à un recueil d'activité ou à une facture, et pourquoi ne sont-elles pas équivalentes ?
5. Comment distinguer une stratégie de continuité d'un plan technique de restauration ?
6. Pourquoi le SI biomédical nécessite-t-il une coordination particulière entre professionnels, ingénierie biomédicale, DSI et fournisseur ?
7. Quels éléments permettent de comparer deux indicateurs calculés dans des unités différentes ?
8. Pourquoi faut-il préparer la réversibilité avant le choix d'un fournisseur ?

**Éléments de réponse.** Une application peut être source pour un champ et consommatrice pour un autre ; chaque accusé correspond à une étape distincte ; l'accès dépend également du rôle et de la nécessité ; soin, codage et facturation ont des finalités et responsables différents ; la continuité maintient les activités tandis que la reprise rétablit les services ; les dispositifs ont des contraintes cliniques et de maintenance spécifiques ; les définitions, périmètres et périodes doivent être cohérents ; la sortie engage données, coûts, contrats et continuité.

## Repères documentaires

Les adresses suivantes sont des portes d'entrée vers les documents officiels ; vérifier la version en vigueur, le champ d'activité et la date d'application avant tout usage opérationnel.

- [Ministère chargé de la santé](https://sante.gouv.fr/) : organisation, politique de santé et textes.
- [Agence du numérique en santé](https://esante.gouv.fr/) : CI-SIS, INS, identitovigilance, services socles, sécurité et HDS.
- [ATIH](https://www.atih.sante.fr/) : informations sur les recueils d'activité, guides de codage et campagnes.
- [Haute Autorité de santé](https://www.has-sante.fr/) : recommandations, qualité et certification.
- [ANSM](https://ansm.sante.fr/) : sécurité des produits de santé et dispositifs médicaux.
- [CNIL](https://www.cnil.fr/) : protection des données, AIPD et recommandations.
- [Légifrance](https://www.legifrance.gouv.fr/) : codes et textes applicables.
- [EUR-Lex](https://eur-lex.europa.eu/) : textes européens, notamment RGPD et règlement sur l'IA.
- [Assurance Maladie](https://www.ameli.fr/) : informations et services de l'assurance maladie ; vérifier la rubrique et les règles applicables à l'établissement.
- [ANSSI](https://cyber.gouv.fr/) : bonnes pratiques de cybersécurité et réponse aux incidents.

Ces sources sont indiquées comme points de départ, et non comme preuve que les règles en vigueur ont été vérifiées dans chaque cas. Pour approfondir le contexte local, compléter avec les documents publics de l'établissement et des autorités territoriales, puis faire valider l'analyse par les responsables concernés.
