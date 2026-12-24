# Système d'information hospitalier — cas du Centre Hospitalier Maurice Despinoy

## Le livre et son complément

Le **[manuscrit](OUVRAGE.md)** suit un parcours fictif en santé mentale, de l'hospitalisation au relais ambulatoire. Le **[complément généraliste](COMPLEMENT_GENERALISTE.md)** aborde les processus communs aux établissements de santé, des admissions à la facturation, avec des exercices corrigés.

### Deuxième édition en préparation

*Concevoir, piloter et sécuriser le système d'information hospitalier* approfondit la sécurité des soins, des données et des services numériques. Le manuscrit de travail est assemblé dans [`livre/`](livre/) : il comprend les **51 chapitres**, huit parties, une conclusion, des annexes et un lexique. Il reste à relire et à valider avant publication. [Télécharger le PDF de travail](SIH_manuscrit_travail.pdf).

Le **sommaire cliquable** indique les pages des huit parties, des chapitres et des annexes. En tête de chaque chapitre, le lien « Sommaire » revient à la page correspondante. Les renvois courts dans le texte et les numéros des parties sont également cliquables.

Pour recréer le PDF à partir de `livre/`, exécuter `python3 build_pdf.py` avec Pandoc 3, Chrome ou Chromium 131 ou plus récent, `pdfinfo` (Poppler), les polices DejaVu et Liberation Mono. Une première composition relève les pages des différentes sections ; la seconde inscrit ces numéros dans le sommaire et vérifie que la pagination reste stable.

| Partie | Chapitres |
|---|---|
| I — Comprendre le système d'information hospitalier | 1–6 : fondamentaux du SIH, histoire de l'informatique et de la sécurité, acteurs, parcours, cartographie des processus, architecture technique et modèle OSI |
| II — Gouverner, financer et conduire le SIH | 7–12 : gouvernance et MOA/MOE, modèles de maturité, financement et coût complet, trajectoire, projets et adoption, achats et exploitation |
| III — Applications, données et interopérabilité | 13–20 : identité, dossier et médicament, plateaux techniques, facturation et fonctions support, interopérabilité, infrastructures et dispositifs médicaux, données et pilotage, IA |
| IV — Fondamentaux de la sécurité du SI de santé | 21–25 : DICP et risque, cadre juridique, corpus normatif, cryptographie, mots de passe et authentification |
| V — Stratégie, organisation et management de la sécurité | 26–31 : stratégie, RSSI et instances, mutualisation et veille, SMSI, certification ISO 27001, appréciation des risques |
| VI — Les grands projets de sécurité | 32–44 : PCA-PRA, IAM, sauvegarde, bloc d'accès, parc, traces, antivirus et détection, réseau, chiffrement, HDS et cloud, archivage, audits et conformité, gestion de crise |
| VII — Économie, domaines connexes et territoire | 45–47 : aspects financiers, achats, projets, externalisation et droit, GHT |
| VIII — Le cas Mangot-Vulcin dans la durée | 48–51 : cas fil rouge, feuille de route, maturité, la sécurité à travers le temps |
| Annexes | Textes et jurisprudences, cellule de crise, cartographie applicative, tableau de bord sécurité, métriques de risque, affiche de bonnes pratiques, trames et exercices corrigés, références, sigles et lexique |

Le livre ne décrit pas le SI réel du CHMD : aucun audit ni inventaire interne n'a été fourni. Les scénarios sont pédagogiques et doivent être validés localement. Le sigle CHMV y est employé comme repère éditorial, pas comme dénomination juridique confirmée.

### Parcours de lecture consacré à la sécurité

| Question de terrain | Chapitres prévus | Support de décision |
|---|---|---|
| Comment l'ouverture des systèmes a-t-elle modifié les risques pour les soins ? | 2, 6, 51 | Frise historique et carte des dépendances |
| Comment traduire les besoins métier, le droit et les normes en exigences vérifiables ? | 1, 5–8, 21–25 | Grille de criticité et textes de référence |
| Qui peut accepter un risque et avec quels moyens ? | 26–28, 31 | Mandat du RSSI, instances et registre des décisions |
| Que faut-il démontrer pour faire vivre un SMSI et préparer une certification ISO 27001 ? | 29–31, 43 | Déclaration d'applicabilité, programme d'audit et revue de direction |
| Comment protéger les services et reprendre les soins après une interruption ? | 32–44 | Scénarios de continuité, tests de restauration et fiches de crise |
| Quel budget prévoir pour chaque projet, y compris après sa mise en service ? | 9, 45 | Coût complet sur cinq ans et hypothèses de calcul |
| Quelles garanties demander lors d'un achat, d'un projet ou d'une externalisation ? | 11–12, 41, 46 | Critères de recette, engagements du prestataire et réversibilité |
| Que mutualiser dans un GHT et que conserver sur chaque site ? | 28, 32, 35, 38, 47 | Répartition des responsabilités et solutions de repli locales |
| Quels choix réexaminer à l'horizon 2030 ? | 49–51 | Feuille de route, indicateurs et scénarios prospectifs |

### Parcours thématique : gouvernance, architecture et usages

La [préface](livre/f1-preface.md) propose un second parcours de lecture, **Le système d'information hospitalier : gouvernance, architecture et usages**. Le tableau situe les quatorze thèmes dans les huit parties du livre. Dans le PDF, les renvois de la préface sont cliquables.

| Thème du plan | Où le trouver |
|---|---|
| Transformation numérique de l'hôpital, brève histoire du SIH, objectifs et public | Préface, introduction, chapitre 2 |
| Écosystème et missions de l'hôpital : criticité vitale, continuité 24 h/24, métiers, acteurs et attentes | Chapitres 1, 3 et 4 |
| Stratégie numérique et schéma directeur : alignement sur le projet médical, SDSI, budget, coût complet, ROI, Ségur, CaRE | Chapitres 8, 9 et 10 |
| Gouvernance et organisation de la DSI : DSI, RSSI, DIM et DPO dans l'organigramme, CME, directoire, GHT et convergence | Chapitres 7, 27, 28 et 47 |
| Dossier patient informatisé : composantes, circuit du médicament, urgences, réanimation, bloc opératoire | Chapitres 14 et 15 |
| Systèmes médico-techniques : RIS, PACS et partage d'images, biologie, anatomopathologie, télémédecine, IoMT | Chapitres 15, 18 et 20 |
| Gestion administrative du patient et facturation : identitovigilance, mouvements, PMSI, CCAM, CIM-10, T2A | Chapitres 13 et 16 |
| Fonctions support : ERP, GEF, achats, logistique, GRH, GTA, biomédical, GTB | Chapitres 16 et 18 |
| Urbanisation et interopérabilité : HL7, FHIR, DICOM, IHE, EAI, Mon espace santé, DMP, MSSanté | Chapitres 5 et 17 |
| Infrastructures, cloud et disponibilité : sur site, souveraineté, hybride, HDS, haute disponibilité, PCA, PRA | Chapitres 6, 18, 32, 34 et 41 |
| Données, BI et IA : entrepôts, pilotage médico-économique, cas d'usage de l'IA, recherche clinique | Chapitres 19 et 20 |
| Cybersécurité : rançongiciels, menaces persistantes, IAM, sensibilisation des soignants, crise et mode dégradé papier | Introduction, chapitres 2, 21, 33 et 44, et plus largement parties IV à VI |
| Conformité juridique : RGPD et DPO, responsabilité médicale face au numérique et à l'IA, dispositifs médicaux logiciels | Chapitres 20, 22 et 23, annexe A |
| Conduite de projet : appel d'offres, choix de l'éditeur, cycle en V et agilité, risques, recette, qualification des interfaces | Chapitres 11, 12, 17 et 46 |
| Conduite du changement et ergonomie : formation, accompagnement de terrain, référents métiers, fatigue numérique | Chapitres 4 et 11 |
| Conclusion : hôpital de demain, numérique responsable, facteurs clés de succès | Conclusion, chapitres 18 et 51 |
| Annexes : glossaire, matrice de risques, liste de contrôle du mode dégradé, références et organismes | [Lexique](livre/y0-lexique.md), annexes [E](livre/x5-metriques-risques.md), [B](livre/x2-cellule-de-crise.md) et [H](livre/x8-references.md) |

## Guide terrain synthétique

**Public** : chef de projet applicatif, Data ou IA, responsables métiers et partenaires du SI.

**Périmètre** : site hospitalier de Mangot Vulcin au Lamentin, ambulatoire et structures médico-sociales, sous réserve de confirmer le périmètre réel avec l'établissement.

**Repère de lecture** : ce guide propose une méthode ; ses exemples ne décrivent ni les applications ni l'organisation effectivement en place. Il ne remplace pas une analyse juridique, médicale ou de sécurité. Les sources en ligne et leur actualité n'ont pas pu être vérifiées lors de la rédaction ; contrôler leurs versions et le calendrier réglementaire avant chaque décision.

## 1. Partir des parcours, pas du catalogue de logiciels

Une même personne peut passer d'une hospitalisation à un CMP, à un CATTP, à un hôpital de jour (HDJ), à une équipe mobile ou à un accompagnement médico-social. À chaque passage, préciser **qui fait quoi, avec quelle information, à quel moment et selon quel droit d'accès**. Le partage n'est ni automatique ni identique entre le sanitaire et le médico-social.

```text
Personne et parcours
        |
        v
Admission / identité --> soins hospitaliers <--> ambulatoire / équipes mobiles
        |                        |                         |
        +------------------------+-------------------------+
                                 |
                  accompagnement médico-social
                                 |
        fonctions support : RH, finances, logistique, technique
```

Les flèches représentent des besoins de coordination, **pas** des autorisations systématiques de communiquer des données.

| Domaine à examiner | Questions de terrain | Risque si le lien fonctionne mal |
|---|---|---|
| Gestion administrative et identité | Où crée-t-on l'identité ? Qui corrige une erreur ? | Doublon, collision ou erreur de facturation |
| Dossier patient en psychiatrie | Qui documente les soins, les traitements et les décisions ? | Information clinique manquante ou attribuée à la mauvaise personne |
| Dossier usager médico-social | Quels acteurs accompagnent la personne et à quel titre accèdent-ils aux données ? | Confusion entre dossiers, partage excessif |
| Ambulatoire et sectorisation | Comment retrouver les rendez-vous, le secteur et les contacts utiles lors d'un déplacement ? | Rupture de suivi, déplacement inutile |
| Fonctions support | Quelles dépendances aux annuaires, au réseau, à la pharmacie, aux RH et aux prestataires ? | Un outil apparemment disponible reste inutilisable |

### Cinq couches à dessiner ensemble

| Couche | Question | Résultat attendu |
|---|---|---|
| Usages | Qui travaille sur chaque site, y compris en mobilité ? | Acteurs et besoins, avec représentants du terrain |
| Processus | Quelles étapes, décisions et exceptions constituent le parcours ? | Parcours normal et mode dégradé |
| Applications | Quelles applications portent les fonctions et leurs habilitations ? | Inventaire avec responsable et criticité |
| Infrastructures | Où sont les postes, serveurs, sauvegardes et services hébergés ? | Dépendances et responsabilités de maintenance |
| Réseaux | Quelles liaisons relient les sites et les partenaires ? | Points de rupture, couverture et secours réellement disponibles |

La **maîtrise d'ouvrage (MOA)** porte le besoin, les priorités, les règles métier, la recette et les risques d'usage ; elle mobilise les responsables des prises en charge. La **maîtrise d'œuvre (MOE)** conçoit, intègre, sécurise techniquement et maintient la solution, y compris via les prestataires. Le chef de projet organise les arbitrages, sans se substituer à ces responsabilités. Le responsable de traitement, la direction, le RSSI, le délégué à la protection des données (DPO) et les responsables médicaux conservent leurs rôles propres.

### Mesurer sans créer une usine à scores

Pour chaque domaine (identité, applications, données, sécurité, continuité), demander une preuve récente plutôt qu'une appréciation générale.

| Niveau | Signe observable | Prochaine marche |
|---|---|---|
| 1 — bricolage isolé | Tableur personnel, action dépendant d'une personne, aucune procédure partagée | Nommer un responsable et documenter le geste essentiel |
| 2 — processus structuré | Règles connues, inventaire et contrôles périodiques, relais identifié | Mesurer les écarts et tester les situations exceptionnelles |
| 3 — pilotage continu | Indicateurs revus, incidents analysés, exercices et actions suivies | Vérifier les résultats sur tous les sites et corriger les écarts |

Exemple : une liste d'applications n'atteint pas le niveau 2 si personne ne la maintient ; un tableau de bord n'atteint pas le niveau 3 si aucune décision n'en découle.

## 2. Identité, échanges et services nationaux

Un flux structuré transporte un message ou un document selon des règles connues : émetteur, destinataire, format, identité, événement, accusé et gestion des erreurs. Selon le cas et les spécifications applicables, utiliser les profils et standards du cadre d'interopérabilité des systèmes d'information de santé (CI-SIS), notamment HL7/FHIR ou les formats documentaires qu'il précise. Un format standard ne garantit pas à lui seul la qualité des données ni l'autorisation de les échanger.

```text
Événement métier -> contrôle d'identité -> application émettrice
                  -> flux documenté -> contrôle / rejet
                  -> application destinataire -> suivi des anomalies
```

Avant ouverture, tester les doublons, les corrections d'identité, les messages en retard ou rejetés et la reprise après coupure. Nommer un propriétaire du flux et prévoir une réconciliation des messages non transmis.

### Identitovigilance sur les parcours longs

L'identifiant interne relie les enregistrements dans le SI de l'établissement ; l'**identité nationale de santé (INS)** facilite le référencement et l'échange dans les conditions réglementaires. Ils ne sont pas interchangeables. Appliquer le référentiel national d'identitovigilance : vérification avec une pièce adaptée, interrogation du téléservice INSi, qualification de l'INS lorsque les conditions sont réunies, puis suivi des écarts. Une identité récupérée n'est pas automatiquement une identité qualifiée.

En cas de doute, suspendre la fusion ou la correction automatique, prévenir la cellule d'identitovigilance et tracer l'enquête. Tester aussi le traitement des changements d'état civil, homonymies et identités provisoires, sans retarder une prise en charge urgente. Définir comment les corrections se propagent aux systèmes et partenaires concernés.

| Service ou fonction | Usage à cadrer | Point de vigilance |
|---|---|---|
| MSSanté | Échanger de manière sécurisée avec des professionnels habilités | Vérifier destinataire, contenu et nécessité ; ne pas utiliser une messagerie personnelle |
| Pro Santé Connect / annuaires de santé | Identifier les professionnels et faciliter l'accès aux services compatibles | Vérifier l'identité, le rôle et les habilitations locales ; retirer les accès au départ |
| DMP / Mon espace santé | Partager les documents pertinents selon les règles applicables | Vérifier droits, information et éventuelle opposition ; ne pas verser tout le dossier par défaut |
| Services d'orientation, dont ViaTrajectoire selon le périmètre | Appuyer une demande d'orientation et son suivi | Limiter les données transmises et vérifier l'habilitation de chaque destinataire |

> **Alerte — secret et psychiatrie.** Le secret professionnel s'applique à tous les supports. Le partage entre professionnels dépend de leur participation à la prise en charge, de la nécessité des informations et des règles d'information, d'opposition ou de consentement applicables selon la situation, notamment hors équipe de soins. Les informations psychiatriques exigent une vigilance particulière : ne pas considérer le diagnostic, les notes ou les modalités de soins comme librement partageables. Faire trancher les cas complexes avec les responsables médicaux, le DPO et, au besoin, le service juridique ; prendre en compte les droits de la personne et les situations des mineurs et majeurs protégés.

## 3. Sécurité et continuité : protéger d'abord la prise en charge

Classer les risques à partir d'une situation concrète, de sa durée tolérable et des conséquences pour la personne, l'unité et l'établissement.

| Priorité à examiner | Exemple d'impact | Mesure initiale et preuve |
|---|---|---|
| Disponibilité | Dossier ou planning inaccessible pendant une urgence ou une visite à domicile | Procédure dégradée connue, testée en unité ; délai de rétablissement convenu |
| Intégrité | Traitement ou observation rattaché à une mauvaise identité | Contrôles d'identité, correction tracée, rapprochement à la reprise |
| Confidentialité | Consultation injustifiée d'informations psychiatriques | Accès au besoin d'en connaître, revue des droits et traitement des alertes |
| Traçabilité / preuve | Impossible d'établir qui a consulté ou modifié une donnée | Journaux protégés, revue proportionnée, durée de conservation définie |

### Répartition des responsabilités

La direction arbitre les risques et les moyens ; les instances compétentes suivent les décisions. Le RSSI coordonne la politique de sécurité, l'analyse de risques et le suivi des incidents avec la DSI et les métiers. Le DPO conseille sur la protection des données ; le DIM, les responsables médicaux et les cadres apprécient les conséquences cliniques et les usages. Les prestataires sont soumis à des engagements vérifiés : contacts, délais, réversibilité et signalement des incidents. Un dispositif de management de la sécurité de l'information (SMSI), inspiré notamment d'ISO/IEC 27001, organise politique, risques, contrôles, audits et amélioration continue ; il ne se résume pas à une certification.

Appliquer le RGPD et les règles françaises relatives aux données de santé : définir finalités, bases légales et, pour les données sensibles, condition applicable ; minimiser et limiter les durées ; informer les personnes ; encadrer les sous-traitants et les transferts ; tenir le registre. Réaliser une analyse d'impact relative à la protection des données (AIPD) lorsqu'elle est requise, avant mise en œuvre, et suivre ses mesures. En cas de violation, organiser l'escalade immédiate vers le DPO et la direction ; les notifications à la CNIL et aux personnes concernées sont appréciées selon les critères et délais légaux.

L'hébergement numérique externalisé de données de santé à caractère personnel recueillies à l'occasion d'activités de prévention, de diagnostic, de soins ou de suivi social et médico-social doit respecter le cadre **HDS** lorsqu'il s'applique : vérifier le certificat, son périmètre exact, les activités couvertes et la chaîne de sous-traitance. La certification ne règle pas à elle seule les habilitations, les transferts internationaux ou la réversibilité. Examiner aussi localisation, droit applicable, dépendance fournisseur et accès à distance : la souveraineté ne se réduit pas à une adresse de serveur.

S'appuyer sur la PGSSI-S et les référentiels opposables applicables ; préparer les éléments de preuve attendus par la certification HAS de l'établissement et les évaluations applicables au médico-social, sans confondre ces démarches avec HDS ou ISO.

### Continuité insulaire : préparer, exercer, reprendre

Une coupure télécom, un cyclone, une panne électrique ou une indisponibilité d'un prestataire peut toucher plusieurs sites ou retarder une intervention. Ne pas présumer qu'un accès mobile, une seconde liaison ou un stock de matériel fonctionne : vérifier leur disponibilité réelle et leur autonomie.

1. **Avant** : avec chaque unité, identifier activités vitales, durée maximale d'interruption acceptable, interlocuteurs, dépendances et ressources minimales. Définir PCA (continuité) et PRA (reprise), objectifs de reprise et perte de données acceptable, ainsi que l'ordre de redémarrage.
2. **Pendant** : déclencher une cellule de crise et des modes dégradés adaptés : listes de contacts, traçabilité papier sécurisée, accès aux informations indispensables selon les règles locales, coordination des équipes mobiles et des structures médico-sociales. Prévoir localisation, contrôle d'accès et destruction sécurisée des supports temporaires.
3. **Après** : rapprocher les actes, rendez-vous, décisions et modifications d'identité saisis hors ligne ; identifier les conflits, faire valider les corrections par les métiers et conserver la trace. Faire un retour d'expérience.
4. **Régulièrement** : tester restauration effective des sauvegardes, dont une copie isolée, disponibilité des contacts, autonomie électrique et scénarios de perte de liaison. Consigner date, résultat, responsable et correction.

Surveiller les accès et journaux selon une procédure proportionnée et annoncée ; traiter les anomalies. Maintenir à jour postes et serveurs, chiffrer les équipements mobiles, limiter les privilèges, segmenter les réseaux et encadrer les accès distants. N'utiliser que des services cloud autorisés, après analyse des contrats, données, flux et risques. Réparer, mutualiser et renouveler le matériel selon les besoins et la sécurité, plutôt que multiplier les équipements non maintenus.

## 4. Données utiles : construire avec le DIM et les équipes

Le DIM apporte son expertise sur l'activité, le codage et la cohérence des données psychiatriques et ambulatoires, notamment les recueils réglementaires applicables comme le RIM-P. Les cadres et professionnels vérifient que les définitions correspondent au travail réel. Décider ensemble de ce qui peut être réutilisé avant de demander une nouvelle saisie.

| Famille | Exemples | Contrôles de départ |
|---|---|---|
| Administrative | Identité, rattachement, rendez-vous | Doublons, dates, cohérence des identifiants |
| Clinique | Observations, traitements, décisions | Attribution à la bonne personne, complétude utile, accès |
| Médico-sociale | Accompagnement, orientation, interventions | Périmètre, finalité et droits de partage |
| Activité | Actes, séjours, contacts ambulatoires | Règles de codage, délais et rapprochement avec les équipes |
| Organisation | Effectifs, disponibilité de ressources | Période, couverture des sites, définition des absences |
| Technique | Disponibilité, incidents, journaux | Horodatage, couverture, conservation et accès |

```text
Question de décision -> source et responsable -> extraction autorisée
-> nettoyage documenté -> contrôles -> indicateur -> interprétation métier
-> décision et retour aux équipes -> correction des données à la source
```

Pour chaque indicateur, écrire sa question, son périmètre, son numérateur et son dénominateur, les exclusions, la période, la source, la fréquence et le responsable. Exemple : **taux de rendez-vous non honorés** = rendez-vous non honorés / rendez-vous programmés éligibles, sur une période et des sites définis ; préciser annulations et rendez-vous reprogrammés exclus ou non. Ne pas comparer des secteurs sans tenir compte des définitions, des délais et des différences de population. Protéger les petits effectifs pour éviter la réidentification, y compris par recoupement ; l'agrégation n'est pas automatiquement une anonymisation.

## 5. IA : commencer petit, garder la décision humaine

| Palier | Exemple | Conditions avant essai |
|---|---|---|
| 1 — administratif / documentaire | Aider à structurer une procédure générique sans donnée patient nominative | Corpus autorisé, contrôle des droits et relecture humaine ; aucune donnée sensible hors cadre validé |
| 2 — pilotage agrégé | Explorer des tendances d'activité avec données préalablement contrôlées | Vérifier risque de réidentification, qualité, habilitations et interprétation avec DIM et métiers |
| 3 — dossier ou suivi | Proposer une synthèse d'informations utiles à la prise en charge | Analyse renforcée clinique, juridique et sécurité, validation formelle, surveillance et procédure d'arrêt ; ne jamais déployer sur la seule foi d'un pilote technique |

Une donnée pseudonymisée reste une donnée personnelle si la réidentification est possible. Même sans nom, un texte libre ou une combinaison rare peut identifier une personne. Aucun dossier, compte rendu, identifiant ou autre donnée sensible ne doit être envoyé dans un outil public ou externe non expressément autorisé.

| Option | Atouts | Limites et conditions |
|---|---|---|
| Exécution locale / interne | Maîtrise accrue des accès et des flux ; coûts d'exploitation plus prévisibles une fois dimensionnés | Matériel, énergie, maintenance, mises à jour, compétences et performances limitées ; « local » ne signifie pas automatiquement sûr |
| Cloud d'entreprise encadré | Capacités et maintenance mutualisées, selon contrat | Vérifier périmètre autorisé, accès, sous-traitants, transferts, conservation, réutilisation des données et HDS si applicable ; coût et dépendance fournisseur à suivre |

Avant tout déploiement, qualifier le système et le rôle de l'établissement au regard du règlement européen sur l'IA : pratiques interdites, obligations de transparence, formation à l'IA et, le cas échéant, obligations des systèmes à haut risque, notamment si l'usage relève d'un dispositif médical. Les échéances et éventuelles évolutions du texte doivent être vérifiées à la date du projet ; le RGPD et les règles de santé continuent à s'appliquer. Une interface d'IA ne devient pas un dispositif médical du seul fait qu'elle est utilisée à l'hôpital : examiner sa finalité et sa qualification avec les responsables compétents.

Organiser une validation croisée **métier/médicale, DIM si pertinent, DPO, RSSI et direction**, avant utilisation de données réelles. Tester sur des cas représentatifs autorisés : erreurs, omissions, hallucinations, biais et situations inhabituelles. Documenter version, données utilisées, résultat, contrôleur, incidents et modifications, sans enregistrer inutilement des données sensibles dans les journaux. Prévoir seuils d'arrêt, recours et réévaluation. La sortie est une proposition vérifiée par un humain habilité ; elle ne remplace jamais sa décision ni son jugement.

> **Alerte — réponse plausible ≠ réponse fiable.** Une synthèse inventée ou incomplète peut nuire à la prise en charge. Vérifier les éléments contre les sources autorisées et interrompre l'usage si cette vérification n'est pas possible.

## 6. Fiches prêtes à l'emploi

### Fiche A — Cartographie applications et flux

Une ligne par application, puis une ligne par flux critique. À remplir en atelier avec les équipes et à confirmer auprès des exploitants.

| Champ | À renseigner |
|---|---|
| Application / version / sites | … |
| Processus, utilisateurs et responsable métier | … |
| Responsable technique, éditeur et contact d'astreinte | … |
| Données et niveau de sensibilité ; habilitations | … |
| Hébergement, réseau et autres dépendances | … |
| Flux entrant ou sortant : source, cible, objet, format, fréquence, propriétaire | … |
| Contrôles, rejets, reprise après coupure | … |
| Impact sur soins et accompagnement, durée d'interruption acceptable | … |
| Mode dégradé, sauvegarde / restauration testée, dernier exercice | … |
| Risque, action, responsable et échéance | … |

### Fiche B — Feu vert avant projet Data / IA

Cocher avec les responsables ; une case non résolue donne lieu à une action datée ou à un arrêt, pas à une autorisation implicite.

- [ ] Problème métier, bénéficiaires, périmètre et mesure de réussite définis avec les équipes.
- [ ] Alternatives sans IA examinées ; charge de saisie et effets sur les parcours évalués.
- [ ] Sources, qualité, droits d'accès, minimisation et risque de réidentification vérifiés avec le DIM et les responsables de données.
- [ ] Responsable de traitement, finalités, bases légales, condition de traitement des données sensibles, information et droits des personnes clarifiés avec le DPO ; AIPD réalisée si nécessaire.
- [ ] Hébergement, HDS si applicable, sous-traitants, transferts, conservation, réversibilité et usage des données par le fournisseur vérifiés.
- [ ] Analyse de risques, habilitations, journaux, sauvegardes, continuité et circuit de signalement validés avec le RSSI.
- [ ] Qualification réglementaire IA et, le cas échéant, dispositif médical examinée ; obligations et échéances documentées.
- [ ] Protocole de test, limites, métriques, erreurs, biais, validation humaine et critères d'arrêt approuvés par les métiers et les responsables médicaux.
- [ ] Budget complet, maintenance, formation, responsable opérationnel et réexamen périodique financés et attribués.
- [ ] Décision de lancement et risques résiduels tracés par les responsables habilités.

### Fiche C — Premiers mois

| Période indicative | Action | Livrable et décision |
|---|---|---|
| Jours 1–30 | Rencontrer direction, DSI/RSSI, DPO, DIM, cadres, professionnels et représentants des structures ; observer un parcours et une coupure possible | Carte provisoire, contacts, irritants et risques prioritaires ; confirmer le périmètre |
| Jours 31–60 | Inventorier applications et flux critiques, examiner identité, droits et sauvegardes ; choisir un indicateur avec le DIM | Fiches A, premiers contrôles et plan d'actions avec responsables |
| Jours 61–90 | Exercer un mode dégradé et une restauration ; corriger les écarts ; instruire un cas d'usage IA non sensible si pertinent | Compte rendu d'exercice, indicateur documenté et fiche B ; décision de poursuivre ou non |
| Mois 4–6 | Étendre progressivement aux sites et partenaires, suivre les actions et retester | Tableau de suivi, décisions d'arbitrage et prochaine revue en gouvernance |

Le calendrier dépend des ressources et des urgences ; ne pas attendre la fin de la cartographie pour traiter un risque immédiat.

## Sources et références

Les documents suivants servent de références ou d'inspiration générale, et non de modèle de plan ou de texte. Vérifier leurs versions et leur applicabilité au moment du projet.

- **Droit des données et partage en santé** : [RGPD, règlement (UE) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj) ; Code de la santé publique, article L1110-4 sur le secret et le partage, à rechercher dans [Légifrance](https://www.legifrance.gouv.fr/) ; [CNIL](https://www.cnil.fr/), analyses d'impact relatives à la protection des données.
- **Hébergement et sécurité** : Code de la santé publique, article L1111-8 et articles réglementaires associés, sur [Légifrance](https://www.legifrance.gouv.fr/) ; [Agence du numérique en santé (ANS)](https://esante.gouv.fr/), référentiel d'hébergement des données de santé et PGSSI-S ; norme [ISO/IEC 27001](https://www.iso.org/standard/27001).
- **Identité et interopérabilité** : [ANS](https://esante.gouv.fr/), identité nationale de santé, référentiel national d'identitovigilance, CI-SIS, MSSanté et Pro Santé Connect.
- **Qualité et activité** : [Haute Autorité de santé, certification des établissements de santé](https://www.has-sante.fr/jcms/c_410178/fr/certification-des-etablissements-de-sante) et [évaluation de la qualité des établissements et services sociaux et médico-sociaux](https://www.has-sante.fr/jcms/p_3302429/fr/evaluation-de-la-qualite-des-etablissements-et-services-sociaux-et-medico-sociaux) ; [ATIH, psychiatrie et RIM-P](https://www.atih.sante.fr/psychiatrie).
- **Intelligence artificielle** : [règlement (UE) 2024/1689 sur l'intelligence artificielle](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) ; [CNIL, intelligence artificielle](https://www.cnil.fr/fr/intelligence-artificielle). Consulter également les textes modificatifs et orientations applicables à la date de mise en service.
- **Inspiration méthodologique générale** : travaux de **Cédric Cartau** sur le management des systèmes d'information et la sécurité des systèmes d'information hospitaliers. Ils sont cités pour leur apport général à la démarche ; ce guide a sa propre organisation et ses propres formulations.
