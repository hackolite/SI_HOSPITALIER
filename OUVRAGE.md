# Concevoir et piloter le système d'information hospitalier
## Un ouvrage pédagogique à partir du cas du Centre Hospitalier Maurice Despinoy — site de Mangot-Vulcin

**Manuscrit de travail — édition 1.0 — décembre 2026**

> **Avertissement sur le cas d'étude.** Le Centre Hospitalier Maurice Despinoy (CHMD), établissement public spécialisé en santé mentale en Martinique, est associé au site de Mangot-Vulcin au Lamentin. Le sigle « CHMV » est employé ici comme repère de travail pour le site et le cas d'étude, non comme une dénomination juridique vérifiée. Ce manuscrit ne dispose pas d'un audit interne, d'un schéma directeur, d'un inventaire des applications ni d'entretiens avec l'établissement. Il ne prétend donc pas décrire son SI réel. Les parcours, processus, incidents et architectures qualifiés de **scénarios** sont fictifs et pédagogiques ; tout élément opérationnel doit être confirmé par le CHMD avant usage.

Cet ouvrage est une œuvre originale. Il s'inspire de la portée générale et de l'ambition pédagogique d'un ouvrage sur la stratégie du SI hospitalier ; il ne reprend ni son plan détaillé ni ses formulations.

## Préface — Le SI n'est pas un catalogue de logiciels

Un système d'information hospitalier (SIH) n'est pas seulement un ensemble d'applications. C'est l'ensemble organisé des personnes, des règles, des données, des outils, des infrastructures et des décisions qui permet à un établissement de coordonner ses activités, de prendre en charge les personnes, de rendre compte de son activité et d'assurer la continuité de ses missions. Un logiciel peut être techniquement disponible et pourtant ne pas rendre le service attendu : les professionnels n'ont pas été formés, l'identité est mal rapprochée, le réseau ne couvre pas le lieu de travail, un échange est rejeté sans alerte, ou personne n'est responsable de traiter l'anomalie.

La stratégie du SIH commence donc par les missions et les parcours, pas par l'achat d'un produit. Elle relie les besoins de soin aux choix d'architecture, à la gouvernance, au financement, à la sécurité et à la capacité d'apprendre des incidents. Elle doit faire tenir ensemble deux exigences : aider les équipes dans le travail réel et protéger les droits, la sécurité et la confiance des personnes.

Le site de Mangot-Vulcin offre un cas d'étude utile pour raisonner sur la santé mentale, la continuité entre hospitalisation et ambulatoire, la coordination avec des structures et partenaires, et les contraintes propres à un territoire insulaire. Ces thèmes sont abordés comme des questions d'analyse et de conception ; ils ne supposent pas que le lecteur connaisse l'organisation locale ni que les exemples décrivent les pratiques du CHMD.

## Comment lire cet ouvrage

Les chapitres suivent une progression : comprendre le SIH, observer les parcours, poser une gouvernance, cartographier l'existant, concevoir les applications et leurs échanges, maîtriser identité et données, sécuriser et maintenir la continuité, puis conduire des projets et mesurer leurs résultats.

Chaque chapitre distingue :

- **Le principe** : les notions qui doivent rester vraies quelle que soit la solution technique.
- **Le scénario Mangot-Vulcin** : une situation fictive pour transformer le principe en questions concrètes.
- **À retenir / à faire** : des actions vérifiables et des livrables utiles.

Pour approfondir les domaines communs à tous les types d'établissements, poursuivre avec le **[complément généraliste](COMPLEMENT_GENERALISTE.md)** : organisation hospitalière, admissions et mouvements, dossier et prescriptions, urgences et bloc, biologie et imagerie, facturation, infrastructures, interopérabilité, pilotage et exercices. Ses scénarios sont fictifs et ne décrivent pas les activités ni les outils du CHMD.

Les références réglementaires et techniques évoluent. Les textes applicables, référentiels de l'Agence du numérique en santé (ANS), recommandations de la CNIL, exigences de certification et calendriers doivent être vérifiés au moment de la décision, avec les fonctions compétentes de l'établissement. Ce livre ne remplace ni un avis juridique, ni une analyse clinique, ni un audit de sécurité.

## Table des matières

1. Comprendre le système d'information hospitalier
2. Partir des parcours et du travail réel
3. Gouverner le SIH et répartir les responsabilités
4. Cartographier l'existant et bâtir une trajectoire
5. Applications hospitalières : du besoin au service rendu
6. Architecture, intégration et interopérabilité
7. Identité, dossier et qualité de l'information
8. Sécurité, confidentialité et conformité
9. Continuité d'activité et résilience territoriale
10. Données, indicateurs et pilotage
11. Conduire un projet SIH et réussir l'adoption
12. Exploiter, maintenir et faire évoluer
13. Innovation et intelligence artificielle avec discernement
14. Feuille de route pédagogique pour le cas Mangot-Vulcin
15. Fonctions supports et socle commun
16. Cas fil rouge : concevoir une transition coordonnée
17. Évaluer la maturité et améliorer dans la durée
18. Conclusion : un SIH est une capacité collective
Annexes : trames de travail, glossaire et repères

**Approfondissement : [complément généraliste](COMPLEMENT_GENERALISTE.md)** — douze chapitres transversaux, exercices corrigés et fiches opérationnelles.

---

## Chapitre 1 — Comprendre le système d'information hospitalier

### 1.1 Information, donnée et système

Une donnée est une représentation élémentaire : une date, un code, une observation, une identité. Une information est une donnée située dans un contexte et utile à une action. « Rendez-vous annulé » n'a pas la même signification selon qu'il s'agit d'une annulation par le patient, par le service, d'une erreur de saisie ou d'un rendez-vous remplacé. Un système d'information est l'ensemble des mécanismes qui permettent de produire, transmettre, interpréter, protéger et conserver ces informations.

Le SIH est socio-technique. Il associe les professionnels, les patients et leurs proches, les règles de fonctionnement, les logiciels, les équipements, les réseaux, les contrats et les modes de décision. En conséquence, améliorer le SIH exige souvent de revoir un processus, une responsabilité ou une formation, et pas uniquement de changer d'outil.

### 1.2 Les six vues d'un SIH

Une cartographie utile peut être lue au travers de six vues qui se complètent :

| Vue | Ce qu'elle décrit | Exemple de question |
|---|---|---|
| Missions et parcours | Les services rendus et les étapes vécues | Comment une personne passe-t-elle d'une première évaluation à un suivi ? |
| Organisation | Les équipes, rôles, sites et partenaires | Qui est responsable de l'étape et qui prend le relais ? |
| Processus | Les activités, décisions, exceptions et validations | Que fait-on si l'identité est incertaine ou si le réseau est indisponible ? |
| Information | Les données, documents, référentiels et règles de qualité | Quelle source fait foi pour l'identité, le rendez-vous ou le compte rendu ? |
| Applications et échanges | Les fonctions logicielles et flux entre elles | Où se trouve l'information, qui l'envoie et comment sait-on qu'elle est reçue ? |
| Technologie et services | Réseaux, postes, hébergement, soutien, contrats | Quelles dépendances empêchent le service de reprendre après une panne ? |

Une septième vue, transverse, examine les risques et les contrôles : confidentialité, disponibilité, intégrité, traçabilité, conformité et capacité de reprise.

### 1.3 Le SIH au service de quatre résultats

On peut évaluer chaque service numérique par quatre questions. **Est-il utile ?** Résout-il un problème concret du parcours ou de l'organisation ? **Est-il utilisable ?** S'insère-t-il dans le travail réel, y compris dans les situations urgentes et les déplacements ? **Est-il maîtrisé ?** Les données, droits, coûts, fournisseurs et risques sont-ils connus ? **Est-il résilient ?** L'activité peut-elle continuer et les données être réconciliées après une interruption ?

Le bénéfice n'est pas exclusivement financier. Un bénéfice peut être une information retrouvée plus vite, une réduction des doubles saisies, moins d'erreurs d'identité, une meilleure préparation d'une consultation ou une reprise plus fiable après incident. Il faut toutefois distinguer le bénéfice attendu, la mesure réellement observée et l'hypothèse qui relie les deux.

### 1.4 Exemple pédagogique

**Scénario fictif.** Une équipe prépare une consultation après une hospitalisation. Le rendez-vous figure dans un agenda, mais le dernier compte rendu n'est pas accessible dans le contexte où travaille le professionnel. Le réflexe peut être de demander « un nouvel écran ». L'analyse révèle peut-être plusieurs causes : le document n'a pas été finalisé, il est rangé sous une identité provisoire, les droits ne couvrent pas le professionnel, l'échange est en erreur, ou le dossier ambulatoire n'est pas le même que le dossier d'hospitalisation.

La bonne première question n'est donc pas « quel logiciel acheter ? », mais « quelle information est nécessaire à quel professionnel, à quelle étape, sous quelle responsabilité, et comment détecter un échec ? ».

**À retenir.** Un SIH est un système de services et de responsabilités. On ne peut pas en déduire la qualité par le seul nombre d'applications ou le taux de disponibilité technique.

**À faire.** Décrire un parcours important à l'aide des six vues ; nommer ce qui est connu, ce qui est supposé et ce qui reste à vérifier.

## Chapitre 2 — Partir des parcours et du travail réel

### 2.1 Le parcours comme unité d'analyse

Une organisation se représente souvent par des services, directions et applications. Une personne, elle, traverse des étapes qui ne suivent pas nécessairement les frontières administratives. En santé mentale, un parcours peut associer premier contact, évaluation, décision de prise en charge, hospitalisation ou suivi ambulatoire, coordination avec des intervenants et réévaluation. Les modalités précises relèvent de l'organisation de l'établissement et doivent être établies sur le terrain.

Cartographier le parcours revient à suivre une situation de bout en bout : déclencheur, acteurs, informations attendues, décisions, délais, supports, exceptions et preuve de réalisation. L'observation doit inclure le travail visible et invisible : appels de confirmation, rapprochements manuels, impressions, vérifications et ressaisies qui compensent les limites du SI.

### 2.2 Carte de parcours en huit questions

Pour chaque étape, demander :

1. Qui agit, pour quelle mission et avec quelle habilitation ?
2. Quelle information est indispensable, et laquelle est simplement utile ?
3. Quelle source est considérée comme fiable ? Qui corrige l'information ?
4. Quel événement déclenche l'étape ? Quel résultat confirme qu'elle est terminée ?
5. Quelles exceptions arrivent régulièrement ?
6. Quelles données quittent l'équipe ou l'établissement ? À quel destinataire ?
7. Que se passe-t-il si un outil, un professionnel ou un partenaire est indisponible ?
8. Comment la personne est-elle informée et comment ses droits sont-ils pris en compte ?

Le parcours n'est pas un simple diagramme heureux. On dessine le chemin nominal, les variantes importantes et les ruptures possibles. Une carte complète reste lisible : un atelier peut séparer parcours, données, systèmes et responsabilités, puis relier les vues.

### 2.3 La santé mentale et la juste circulation de l'information

Le partage d'information ne signifie pas que tout professionnel peut consulter l'ensemble du dossier. Il faut expliciter la finalité, le rôle de chacun, la nécessité de l'information, les règles d'accès, l'information de la personne et les exceptions prévues par le droit. La participation à une prise en charge et l'appartenance à une équipe ne sont pas des raccourcis permettant d'ignorer ces conditions. Les situations impliquant des mineurs, des majeurs protégés, des soins sans consentement ou des partenaires extérieurs demandent une analyse appropriée.

Le dossier clinique doit soutenir la continuité et la décision professionnelle, pas constituer une archive indifférenciée. Il faut différencier le contenu utile au soin, les éléments administratifs, les données médico-sociales et les documents dont la diffusion obéit à des règles particulières. Les responsables médicaux, le DPO et les juristes sont associés aux arbitrages de périmètre et de partage.

### 2.4 Scénario Mangot-Vulcin : préparer une transition

**Scénario fictif.** Une personne quitte une unité d'hospitalisation et doit poursuivre un suivi en ambulatoire. L'équipe de projet observe le parcours sans présumer des outils utilisés au CHMD. Elle identifie un besoin : transmettre les éléments pertinents à l'équipe qui prend le relais, prévoir un rendez-vous, confirmer que l'information a été reçue et éviter les ressaisies divergentes.

Le groupe distingue cinq événements : décision de transition, rédaction du document, validation, transmission, prise en compte par le destinataire. À chacun correspondent un responsable et un moyen de détecter l'échec. Le document ne doit pas être considéré comme transmis parce qu'un utilisateur a cliqué sur « envoyer » ; l'accusé, le rejet et le suivi d'une anomalie doivent être définis. Le rendez-vous ne vaut pas confirmation de prise en charge, et un message envoyé au mauvais destinataire est un incident de confidentialité.

### 2.5 Co-conception et ergonomie

Associer aux ateliers des métiers différents, des représentants des sites et des personnes qui assurent réellement les tâches. Éviter de ne solliciter que les responsables hiérarchiques ou les utilisateurs les plus à l'aise avec le numérique. Tester un prototype avec des tâches réalistes, mesurer les étapes et recueillir les erreurs ; une démonstration fournisseur n'est pas une validation d'usage.

**À retenir.** Le parcours révèle les besoins et les exceptions que le catalogue d'applications masque.

**À faire.** Choisir un parcours de bout en bout ; produire une carte « acteur / événement / information / outil / risque / contrôle » et la faire valider par les équipes.

## Chapitre 3 — Gouverner le SIH et répartir les responsabilités

### 3.1 La gouvernance : décider, arbitrer, rendre compte

La gouvernance du SIH organise les décisions : qui peut proposer, qui instruit, qui arbitre les priorités, qui accepte le risque, qui finance et qui vérifie le résultat. Elle ne se confond pas avec la direction informatique. Les orientations doivent refléter les objectifs de l'établissement, les exigences de soins et les contraintes réglementaires.

Une gouvernance proportionnée comporte typiquement :

- Une instance stratégique qui relie le portefeuille SI au projet d'établissement, fixe les priorités et arbitre les ressources et risques majeurs.
- Un comité opérationnel qui coordonne les projets, dépendances, changements et décisions en attente.
- Des groupes de travail métier qui décrivent les parcours, règles fonctionnelles et critères de recette.
- Des responsables identifiés pour les applications, données, flux et services techniques.
- Des fonctions de conseil et de contrôle : sécurité, protection des données, qualité, affaires juridiques, DIM et responsables médicaux selon les sujets.

Les instances existantes peuvent remplir ces fonctions ; créer une nouvelle réunion ne constitue pas un progrès en soi. Chaque décision importante doit laisser une trace : décision, motifs, responsable, échéance, risques résiduels et condition de réexamen.

### 3.2 Rôles à ne pas confondre

| Rôle | Responsabilité typique | Ce qu'il ne faut pas lui déléguer implicitement |
|---|---|---|
| Sponsor / direction | Mandat, arbitrage et moyens | La validation clinique détaillée |
| Maîtrise d'ouvrage métier | Besoin, règles, priorités et recette | La responsabilité juridique du traitement |
| Maîtrise d'œuvre / DSI | Architecture, intégration, exploitation et support technique | L'arbitrage clinique ou la finalité métier |
| Responsable de traitement | Déterminer finalités et moyens essentiels, selon le cadre applicable | Le contrôle technique quotidien par défaut |
| DPO | Conseiller, informer, surveiller et accompagner la conformité dans son rôle indépendant | Décider seul de lancer un traitement |
| RSSI | Coordonner la sécurité, conseiller sur les risques et contrôles | Accepter seul le risque métier |
| Responsable métier / de donnée | Définir les règles de qualité, usages et accès dans son périmètre | Autoriser tous les usages secondaires |
| Éditeur / hébergeur / sous-traitant | Exécuter les obligations convenues et signaler les incidents | Se substituer aux obligations de l'établissement |

Les intitulés varient selon l'organisation. L'important est d'attribuer les décisions et d'éviter les « responsabilités collectives » sans responsable final. Les obligations formelles doivent être confirmées avec le DPO, le service juridique et la direction.

### 3.3 Prioriser par valeur, risque et capacité

Une demande n'est pas prioritaire parce qu'elle vient d'un décideur ou d'un éditeur. Une grille de décision peut considérer : contribution aux missions, réduction d'un risque clinique ou opérationnel, obligations réglementaires, nombre et diversité des bénéficiaires, dépendances, coût complet, capacité de conduite du changement et maturité des prérequis. Une note numérique n'est qu'un support ; les critères, pondérations et désaccords sont consignés.

Ne pas comparer directement un projet de conformité à un projet d'innovation avec une échelle conçue pour la seule rentabilité. Certains travaux sont obligatoires ou réduisent un risque inacceptable, même si leur bénéfice n'est pas une économie immédiatement mesurable.

### 3.4 Financer le coût total

Le coût total de possession inclut licences ou abonnements, intégration, migration, matériel, réseau, hébergement, sécurité, maintien en condition opérationnelle, assistance, formation, remplacement, réversibilité et sortie. Un projet sous-financé en exploitation crée une dette : l'application est mise en service mais ses interfaces, comptes, versions et procédures ne sont plus suivis.

**À retenir.** La gouvernance fait de la stratégie un ensemble de décisions attribuées, financées et vérifiables.

**À faire.** Pour chaque application critique et chaque flux sensible, désigner sponsor, propriétaire métier, responsable technique, contact fournisseur et instance d'escalade.

## Chapitre 4 — Cartographier l'existant et bâtir une trajectoire

### 4.1 Pourquoi cartographier ?

La cartographie n'est pas un inventaire décoratif. Elle aide à comprendre les dépendances, préparer une transformation, prioriser les risques, réduire les doublons, organiser les contrats et anticiper la sortie d'un fournisseur. Une cartographie périmée est parfois plus dangereuse qu'une cartographie explicitement incomplète : elle donne une fausse assurance.

Commencer par le périmètre utile et établir le niveau de confiance. Pour une application, noter au minimum : nom et version, fonction, utilisateurs et sites, propriétaire, données, criticité, hébergement, interfaces, comptes à privilèges, fournisseur, contrat, support, date de fin de maintenance, sauvegarde, mode dégradé et dépendances. Pour un flux : émetteur, destinataire, événement, données, format, transport, fréquence, responsable, contrôles, journal, accusé, traitement des rejets et procédure de reprise.

### 4.2 Architecture actuelle et cible

L'architecture actuelle décrit ce qui fonctionne effectivement, y compris les échanges manuels et les solutions de contournement. L'architecture cible montre une capacité future, les principes d'évolution et les étapes réalistes pour l'atteindre. Il est utile de distinguer :

- **Architecture métier** : capacités nécessaires, comme gérer une identité, organiser une activité, documenter une prise en charge.
- **Architecture fonctionnelle** : fonctions et responsabilités attendues, indépendamment des produits.
- **Architecture applicative** : applications et échanges qui réalisent ces fonctions.
- **Architecture technique** : hébergement, réseaux, postes, identités numériques, sauvegardes et outils d'exploitation.
- **Architecture de données** : référentiels, définitions, règles de qualité, provenance et conservation.

Une cible n'est pas une photo de catalogue. Elle doit préciser les principes de découplage, la source de référence, les standards, les contrôles, la sécurité, les coûts récurrents et les conditions de réversibilité.

### 4.3 Dette technique et dette organisationnelle

La dette technique comprend versions obsolètes, interfaces fragiles, équipements hors support, compétences rares et documentation manquante. La dette organisationnelle recouvre responsabilités ambiguës, procédures inconnues, dépendance à une personne clé, accès non révisés ou pratiques de saisie divergentes. Les deux se renforcent : un système difficile à faire évoluer pousse à des contournements, qui deviennent à leur tour une dépendance.

La décision de moderniser ne se fonde pas uniquement sur l'âge. Évaluer les impacts en cas de panne, de compromission, de perte de compétence, d'arrêt de support ou de rupture contractuelle. Une technologie ancienne mais maîtrisée et compensée n'a pas le même risque qu'une technologie similaire sans sauvegarde testée ni responsable.

### 4.4 Construire une trajectoire

Une feuille de route efficace assemble les actions en capacités et jalons. Pour chaque initiative, expliciter prérequis, dépendances, bénéfice, risque réduit, charge métier, coût d'exploitation, indicateur, responsable et condition d'arrêt. Ordonnancer les fondations : qualité d'identité et d'annuaire, réseau fiable, gestion des accès, observabilité, support, sauvegardes et mécanismes d'échange précèdent souvent des usages avancés.

**Scénario fictif.** Avant d'engager un nouveau portail de rendez-vous, le CHMD pourrait devoir vérifier la qualité des contacts, les règles d'accès, la gestion des annulations, le traitement des personnes sans accès numérique, la capacité des équipes à répondre et les échanges nécessaires avec les agendas. Ce scénario est une illustration ; il ne signifie pas qu'un tel portail est prévu ou absent.

**À retenir.** Cartographier pour décider, et mettre à jour à chaque changement significatif.

**À faire.** Produire un inventaire d'applications et flux critiques, faire valider chaque fiche par un propriétaire et établir la première liste de risques sans attendre une cartographie parfaite.

## Chapitre 5 — Applications hospitalières : du besoin au service rendu

### 5.1 Les grandes familles fonctionnelles

Un SI hospitalier peut inclure, selon son activité et son organisation : gestion administrative des patients, mouvements et rendez-vous ; dossier patient et documentation clinique ; prescriptions et circuit du médicament ; gestion des unités et ressources ; laboratoire et imagerie lorsque concernés ; urgences et bloc pour les établissements concernés ; PMSI et outils de codage ; facturation et finances ; achats, stocks et logistique ; ressources humaines, paie et temps ; qualité et gestion des risques ; messagerie et collaboration ; outils médico-sociaux ; annuaires, gestion des identités et supervision.

Cette liste est une grille de découverte, pas l'affirmation que le CHMD possède chacune de ces applications. Dans un établissement spécialisé, le périmètre pertinent dépend des activités effectivement réalisées. Décrire les capacités à couvrir avant d'énumérer les marques et logiciels.

### 5.2 Choisir : ajuster le processus ou personnaliser l'outil ?

Avant de personnaliser, déterminer si la différence provient d'une exigence légale, d'une pratique essentielle, d'une préférence locale ou d'un processus historique. L'écart peut être traité par configuration, évolution du processus, interface, formation ou développement spécifique. Un développement spécifique augmente généralement les coûts de mise à jour et de réversibilité ; il doit répondre à un besoin durable et être documenté.

Un dossier de choix devrait comprendre : besoin et résultats attendus, périmètre, scénarios, exigences obligatoires, exigences souhaitables, sécurité, accessibilité, ergonomie, données, interfaces, hébergement, coûts sur la durée, références d'usage, maintenance, capacité fournisseur et sortie. Les démonstrations doivent être conduites sur les scénarios du terrain, y compris les cas d'erreur.

### 5.3 Dossier patient : continuité, lisibilité, responsabilité

Un dossier utile présente l'information au bon professionnel, au bon moment, dans le bon contexte. Cela exige de structurer les éléments nécessaires à l'action, préserver la provenance et l'auteur, séparer brouillon et document validé, tracer correction et accès selon les règles définies, et éviter les copies non maîtrisées. La facilité de recherche ne justifie pas une consultation illimitée.

La qualité clinique est une responsabilité de professionnels de santé et de l'établissement. Le logiciel peut faciliter la complétude, mais ne peut pas décider à lui seul de la pertinence clinique. La gouvernance doit prévoir les règles de validation, de signature, de correction, de conservation et de communication des documents.

### 5.4 Gestion du cycle de vie des applications

Chaque application passe par une qualification du besoin, un achat, une conception, une intégration, une recette, une mise en service, une exploitation, des évolutions puis une sortie. Pour chaque phase, conserver les décisions et responsabilités. La sortie comprend export exploitable, métadonnées, pièces jointes, correspondance d'identifiants, documentation, conservation légale, destruction vérifiée et transfert des responsabilités. Prévoir la réversibilité avant de signer, pas lors du litige.

**À retenir.** Évaluer un service numérique sur l'ensemble de son cycle de vie, pas sur sa démonstration.

**À faire.** Utiliser les mêmes scénarios métier et critères de sécurité pour comparer les options ; associer utilisateurs, DSI, DPO et RSSI suffisamment tôt.

## Chapitre 6 — Architecture, intégration et interopérabilité

### 6.1 L'interopérabilité a plusieurs dimensions

L'interopérabilité technique permet aux systèmes de se connecter. L'interopérabilité syntaxique définit la structure des messages. L'interopérabilité sémantique permet de comprendre de la même façon les concepts échangés. L'interopérabilité organisationnelle décrit les responsabilités, événements et règles de traitement. Un échange peut réussir sur le réseau tout en échouant sémantiquement ou métier : unité incorrecte, code non compris, destinataire absent ou pièce jointe non visible.

Les standards de santé, profils et spécifications pertinents doivent être sélectionnés selon le cas et leur version en vigueur ; en France, le Cadre d'Interopérabilité des Systèmes d'Information de Santé (CI-SIS) de l'ANS fait partie des références à examiner. Des technologies comme HL7 v2, HL7 FHIR, IHE ou des formats documentaires ne sont pas interchangeables et ne garantissent pas seules la conformité. Documenter les versions, profils et contraintes de chaque partenaire.

### 6.2 Concevoir un flux maîtrisable

Pour chaque flux, spécifier : événement déclencheur, émetteur, destinataire, identité, données strictement nécessaires, format et vocabulaire, transport et chiffrement, authentification, accusé, journalisation, délai cible, rejet, doublon, reprise, supervision et propriétaire fonctionnel. Identifier le système faisant autorité pour chaque champ. Définir comment corriger une erreur et propager la correction sans créer de nouveaux doublons.

Un flux asynchrone nécessite un état visible : en attente, transmis, reçu, rejeté ou traité. Un retour technique ne prouve pas toujours le traitement métier. Les files d'erreurs ont un propriétaire, une procédure et un délai de traitement. Les interfaces doivent être testées avec données fictives ou correctement encadrées, jamais avec des données de santé réelles dans des environnements non autorisés.

### 6.3 API, moteur d'intégration et couplage

Une API documentée peut faciliter les échanges, mais elle impose contrôle d'accès, gestion des versions, limitation de débit, journalisation, surveillance, tests et gestion des erreurs. Un moteur d'intégration aide à orchestrer transformations et routage ; il peut aussi devenir un point de dépendance critique. Les échanges point-à-point peuvent être simples au départ mais coûteux à maintenir lorsque leur nombre augmente. Le choix dépend du volume, des compétences, de la criticité et de la capacité d'exploitation.

### 6.4 Exemple pédagogique : rendez-vous et document

**Scénario fictif.** Une équipe souhaite qu'un document finalisé accompagne une demande de rendez-vous. Avant d'intégrer deux applications, le groupe précise : quel événement signifie « finalisé » ? Quelle identité est utilisée ? Le document est-il un lien sécurisé ou une pièce jointe ? Qui peut l'ouvrir ? Comment sont traités l'annulation, la correction, le doublon et le rejet ? Qui reçoit une alerte si l'échange échoue ? Combien de temps le système tente-t-il une reprise ? Quelle trace prouve l'action ?

Le pilote simule les cas normaux et les défauts : réseau indisponible, destinataire inconnu, identité non rapprochée, document retiré, erreur de format. Il compare le dossier source et le résultat reçu. La recette vérifie le résultat métier, pas seulement la réponse HTTP ou l'absence d'erreur serveur.

**À retenir.** Une interface est un processus réparti entre systèmes et équipes ; elle doit être observée, réconciliée et supportée.

## Chapitre 7 — Identité, dossier et qualité de l'information

### 7.1 Distinguer identité, identifiant et dossier

Une personne peut être représentée par plusieurs identifiants : identifiant local de l'établissement, identifiant technique d'une application et Identité Nationale de Santé (INS), selon le cadre et les conditions d'usage. Ils n'ont ni la même finalité ni les mêmes règles. Une fusion erronée peut réunir les informations de deux personnes ; un doublon peut fragmenter l'information et la continuité.

L'identitovigilance s'appuie sur le référentiel national applicable et une organisation locale : vérification à l'accueil et aux étapes pertinentes, qualification de l'identité selon les règles, traitement des identités provisoires, détection des homonymies, gestion des corrections et propagation vers les systèmes concernés. L'interrogation d'un téléservice ou la présence d'un INS ne transforme pas automatiquement toute identité en identité qualifiée. Les modalités doivent être vérifiées selon les référentiels en vigueur.

### 7.2 Résoudre un doute d'identité

Si une identité est incertaine, éviter les rapprochements ou fusions automatiques irréversibles. Appliquer le circuit local : mise en sécurité des actes et documents concernés, alerte de la fonction d'identitovigilance, recherche de preuves selon les règles de l'établissement, décision autorisée, correction tracée, information des équipes concernées et revue des systèmes connectés. L'urgence clinique et les règles de prise en charge priment ; un processus administratif ne doit pas retarder une intervention nécessaire.

Les scénarios de test incluent homonymie, changement d'état civil, nom d'usage, naissance multiple si pertinent, personne inconnue, identité provisoire, retour d'hospitalisation et correction après transmission. Les tests de fusion et défusion nécessitent des environnements contrôlés et des données fictives.

### 7.3 Qualité : définir avant de mesurer

La qualité de données recouvre exactitude, complétude, cohérence, actualité, unicité et traçabilité. La qualité est relative à un usage : une donnée suffisamment précise pour planifier une activité peut être insuffisante pour un échange clinique. Un tableau de bord ne corrige pas une source erronée.

Pour chaque donnée importante, définir propriétaire, source, définition, contrôles, exceptions, fréquence de mise à jour, accès et processus de correction. Mesurer les erreurs par type et par origine, restituer les résultats aux équipes qui peuvent corriger la cause et éviter de transformer les indicateurs en sanction individuelle.

**À retenir.** L'identité correcte est une condition de sécurité clinique, de confidentialité, de facturation et de qualité des données.

**À faire.** Cartographier les points de création et de modification d'identité ; tester la propagation d'une correction et l'escalade d'une collision.

## Chapitre 8 — Sécurité, confidentialité et conformité

### 8.1 Partir des risques pour les personnes et les missions

La sécurité de l'information protège confidentialité, intégrité, disponibilité et traçabilité. En santé, chaque propriété a des conséquences : indisponibilité d'une information utile, modification non détectée, consultation injustifiée ou impossibilité de reconstituer une action. Les risques s'évaluent avec les métiers : scénario, actif, menace, vulnérabilité, vraisemblance, impact, contrôles existants, risque résiduel, décisionnaire et date de revue.

Une analyse de risques n'est pas une liste de menaces génériques. Pour un service critique, décrire les impacts métier d'une interruption d'une heure, d'une journée, d'une semaine ; la dépendance au réseau, à l'annuaire, à l'énergie, au fournisseur et aux compétences ; et les conséquences d'une altération ou d'une divulgation. Prioriser les risques qui touchent directement la prise en charge et les obligations.

### 8.2 Contrôles de base et gouvernance des accès

Les contrôles usuels incluent comptes nominatifs, authentification appropriée au risque, moindre privilège, revue périodique des accès, retrait rapide lors d'un départ ou changement de rôle, comptes d'administration séparés, gestion des accès distants, chiffrement adapté, mises à jour, protection des terminaux, segmentation, sauvegardes isolées, supervision, procédures d'incident et formation. Leur adéquation doit être évaluée au regard des référentiels applicables, de l'architecture et du risque réel.

Le mode « urgence » ou « bris de glace » doit avoir une finalité définie, un accès limité, une justification, une traçabilité et une revue a posteriori proportionnée. Une alerte sans propriétaire ou sans capacité d'analyse ne constitue pas un contrôle effectif. Les accès fournisseurs sont limités dans le temps, autorisés, authentifiés, enregistrés et révoqués.

### 8.3 Protection des données de santé

Le RGPD, la loi Informatique et Libertés, le Code de la santé publique et les textes associés encadrent les traitements. La démarche consiste à définir finalité, base légale et condition de traitement des données sensibles, minimisation, information des personnes, droits, destinataires, durées, sécurité, sous-traitants et transferts. Le registre doit refléter les traitements réels. Une analyse d'impact relative à la protection des données (AIPD) est conduite lorsque le traitement présente le niveau de risque élevé prévu par le cadre applicable.

Le secret professionnel et les règles de partage en santé ne sont pas remplacés par un bouton de partage ni par une habilitation technique. Déterminer les destinataires autorisés, la nécessité des informations et les modalités d'information ou d'opposition selon la situation. Le DPO conseille et surveille dans son rôle ; les décisions reviennent aux responsables compétents.

Lorsque l'hébergement de données de santé relève du régime HDS, vérifier la certification de l'hébergeur et le périmètre exact des activités couvertes, la chaîne de sous-traitance, la localisation, les accès, la réversibilité et les obligations contractuelles. Une certification HDS ne démontre ni la pertinence des habilitations ni la conformité complète du traitement.

### 8.4 Réagir à un incident

Le dispositif d'incident définit un canal de signalement accessible, une qualification initiale, des rôles et niveaux d'escalade, la préservation des éléments utiles, les décisions de confinement, la continuité métier, les communications, les notifications requises et le retour d'expérience. Le personnel doit savoir signaler un message suspect, une erreur de destinataire, une perte de terminal ou un comportement inhabituel sans attendre de diagnostiquer la cause.

En cas de violation de données personnelles, le DPO et la direction évaluent sans délai les obligations de notification à la CNIL et, si nécessaire, aux personnes concernées, selon les critères et délais légaux. Un incident cyber peut simultanément être un incident de soins, de sécurité physique, de confidentialité et de continuité.

**À retenir.** Une politique écrite n'est utile que si les contrôles sont attribués, testés et applicables au travail réel.

## Chapitre 9 — Continuité d'activité et résilience territoriale

### 9.1 PCA, PRA et objectifs de reprise

Le plan de continuité d'activité (PCA) décrit comment maintenir les activités prioritaires malgré une interruption. Le plan de reprise d'activité (PRA) décrit le rétablissement des services et données après interruption. Ils s'appuient sur une analyse d'impact métier, des dépendances et des choix de priorisation.

Pour chaque activité, fixer avec les responsables : impact d'une interruption, durée maximale tolérable, objectif de délai de reprise (RTO), perte de données maximale acceptable (RPO), période où la tolérance est la plus faible, ressources minimales et solutions dégradées. Ces objectifs doivent rester réalistes au regard des sauvegardes, contrats, compétences et architectures.

Une sauvegarde qui n'a jamais été restaurée n'est pas une preuve de reprise. Tester la restauration dans un environnement contrôlé, vérifier l'intégrité, l'ordre de redémarrage, les dépendances, les accès et la réconciliation. Documenter ce qui n'a pas fonctionné et attribuer les corrections.

### 9.2 Modes dégradés sûrs

Un mode dégradé décrit les informations minimales à utiliser, les personnes autorisées, les supports, la localisation et la protection, la traçabilité des actions, le canal de communication, les seuils d'escalade et le rapprochement ultérieur. Il ne doit pas créer un dossier parallèle permanent. Les formulaires papier ou fichiers temporaires doivent être contrôlés, stockés, saisis ou réconciliés puis détruits selon les règles.

Un exercice ne vise pas à prouver que le plan est parfait. Il met à l'épreuve contacts, décisions, instructions, temps de réaction et compréhension. Commencer par un exercice de table, puis tester des restaurations et scénarios techniques, sans compromettre l'activité.

### 9.3 Territoire insulaire : tester les hypothèses

En Martinique, cyclones, pluies intenses, mouvements sociaux, indisponibilité énergétique, coupure télécom, défaillance de fournisseur ou accès physique perturbé peuvent être des scénarios pertinents à évaluer. Il ne faut toutefois pas présumer que tel risque s'est produit, qu'un opérateur est unique, ou qu'une solution de secours existe au CHMD. Vérifier les dépendances réelles avec les équipes techniques, opérateurs, hébergeurs et autorités compétentes.

Évaluer les liaisons inter-sites et partenaires, l'autonomie électrique, les équipements de secours, les stocks, les délais de remplacement, l'accès des astreintes, les possibilités d'intervention à distance et les conditions de restauration. Une « seconde liaison » utilisant les mêmes fourreaux, équipements, alimentation ou fournisseur peut ne pas être indépendante.

**Scénario fictif.** Une perturbation régionale rend indisponible l'accès à une application centrale pendant plusieurs heures. L'exercice réunit professionnels, encadrement, DSI, sécurité et fournisseur. Il teste la décision de bascule, les informations strictement indispensables, les appels de coordination, la journalisation, le retour en service et la saisie des événements réalisés pendant la coupure.

**À retenir.** La résilience s'éprouve par des exercices et par la qualité des reprises, pas par l'existence de documents.

## Chapitre 10 — Données, indicateurs et pilotage

### 10.1 De la question à l'indicateur

Un indicateur doit répondre à une question de décision. Définir son nom, son objectif, son périmètre, unité d'analyse, population, numérateur, dénominateur, exclusions, période, source, fréquence, responsable, limites et décision qui pourrait en découler. Clarifier ce qui constitue une annulation, un rendez-vous non honoré, une intervention ou un délai ; deux services peuvent employer le même mot pour des règles différentes.

**Exemple pédagogique.** Taux de rendez-vous non honorés = nombre de rendez-vous non honorés dans le périmètre défini / nombre de rendez-vous éligibles programmés dans ce périmètre. Préciser traitement des annulations par l'établissement, reprogrammations, doublons, jours fériés, consultations à distance et données manquantes. Sans cette définition, le pourcentage ne peut pas être comparé de manière fiable.

### 10.2 Chaîne de production de l'information

La chaîne comprend collecte, saisie, validation, stockage, extraction, transformation, calcul, visualisation, interprétation et action. Chaque étape peut introduire erreur ou biais. Conserver la provenance, la version de la règle et le moment d'extraction. Les transformations doivent être reproductibles ; les rapprochements de données sensibles doivent avoir une finalité et des contrôles d'accès explicites.

Le Département d'Information Médicale (DIM) apporte son expertise sur l'activité, le codage et les recueils réglementaires applicables, notamment le RIM-P en psychiatrie selon les règles en vigueur. Les professionnels et responsables métiers doivent valider la signification des données et la qualité des sources. Un tableau de bord n'est pas un substitut à l'expertise du DIM ni à l'interprétation clinique.

### 10.3 Confidentialité des analyses

Une donnée pseudonymisée demeure une donnée personnelle si une réidentification reste possible. Des données agrégées peuvent aussi révéler une personne lorsque les effectifs sont faibles ou que plusieurs filtres sont combinés. Définir seuils de diffusion et règles d'agrégation après évaluation du risque, en s'appuyant sur les conseils du DPO. « Sans nom » ne signifie pas « anonyme ».

L'accès aux données d'analyse est attribué au besoin d'en connaître. Séparer environnements, limiter les exports, journaliser les accès pertinents, encadrer les usages secondaires et éviter les copies locales non maîtrisées. Les environnements de développement ou de démonstration utilisent des données fictives ou adéquatement protégées, conformément aux règles applicables.

### 10.4 De l'indicateur à l'amélioration

Un indicateur utile déclenche une question, pas une conclusion automatique. Si le taux d'absence augmente, examiner l'évolution des définitions, des contacts, des délais, de la saisonnalité, du périmètre et des modalités de saisie avant d'attribuer une cause. Présenter les limites et écouter les équipes concernées. L'objectif est de corriger les processus et sources, non d'imposer un classement simpliste des services.

**À retenir.** La qualité d'un indicateur dépend davantage de sa définition et de sa gouvernance que de son apparence graphique.

**À faire.** Écrire la fiche de définition avant de construire le tableau de bord ; faire valider les formules sur un échantillon contrôlé.

## Chapitre 11 — Conduire un projet SIH et réussir l'adoption

### 11.1 Cadrer avant de construire

Une note de cadrage définit problème, bénéficiaires, périmètre, hors périmètre, objectifs mesurables, hypothèses, contraintes, risques, dépendances, gouvernance, ressources, coût complet, calendrier et critères de succès. Elle précise aussi ce qui invaliderait le projet. Un objectif comme « moderniser le SI » est trop large pour piloter ; le transformer en résultats observables, par exemple réduire un type précis de ressaisie ou améliorer un délai documenté.

Les exigences sont classées en obligatoires, importantes et souhaitables avec leur justification. Les critères non fonctionnels — disponibilité, sécurité, performance, accessibilité, auditabilité, maintenance, réversibilité — sont intégrés dès le début. L'analyse de conformité et de sécurité ne peut pas être un simple contrôle avant la mise en production.

### 11.2 Phases et portes de décision

1. **Découverte** : observer, entretenir, collecter les irritants, établir une situation de référence.
2. **Cadrage** : fixer périmètre, objectifs, responsabilités et critères d'arrêt.
3. **Conception** : concevoir parcours, données, architecture, contrôles et stratégie de migration.
4. **Réalisation / configuration** : développer ou paramétrer, documenter et tester au fil de l'eau.
5. **Recette** : vérifier les scénarios métier, l'intégrité, les droits, l'interopérabilité, les performances et les modes dégradés.
6. **Préparation au service** : former, organiser le support, planifier la bascule et confirmer le plan de retour.
7. **Déploiement progressif** : suivre les incidents, charges, indicateurs et retours, décider de poursuivre ou suspendre.
8. **Évaluation** : comparer résultats et référence, corriger les écarts, décider des évolutions ou de la sortie.

Chaque porte de décision précise qui approuve, quelles preuves sont exigées et comment traiter une réserve. En santé, une recette technique réussie n'autorise pas par elle-même un usage clinique.

### 11.3 Migration et bascule

La migration est un chantier métier autant que technique. Définir données incluses, exclusions, correspondances, transformations, règles d'archivage, qualité attendue, essais, rapprochement et traitement des écarts. Réaliser des répétitions avec critères quantitatifs et qualitatifs. Éviter une bascule simultanée de nombreux processus critiques sans capacité d'assistance et stratégie de retour.

La bascule précise fenêtre, responsables, déclencheurs, communications, disponibilité des équipes, gel éventuel des données, contrôles après reprise et mécanisme de retour. Le retour doit être viable et ne pas perdre des actes ou des modifications. L'entraînement des utilisateurs sur des cas réalistes réduit les risques et révèle les besoins de soutien.

### 11.4 Adoption et changement

L'adoption se construit : expliquer le problème, associer les équipes, adapter les procédures, former au rôle, fournir un soutien accessible, mesurer les irritants et répondre aux retours. Une formation unique avant lancement est rarement suffisante. Prévoir nouveaux arrivants, remplaçants, professionnels mobiles, horaires atypiques, personnels médico-sociaux et niveaux variables d'accès au numérique.

La réussite ne se mesure pas par les connexions uniquement. Suivre résultat métier, erreurs, délais, charge de saisie, incidents, contournements, satisfaction et qualité. Des contournements persistants sont une information sur la conception ou le fonctionnement, pas seulement un défaut d'obéissance.

**À retenir.** Un projet est livré lorsque le service fonctionne durablement, et non lorsque le contrat est signé ou le logiciel installé.

## Chapitre 12 — Exploiter, maintenir et faire évoluer

### 12.1 Services, incidents et demandes

Un service informatique organise la disponibilité, les utilisateurs, les niveaux de support, les changements et les fournisseurs. Distinguer incident (interruption ou dégradation), demande de service (accès ou action standard), problème (cause d'incidents récurrents) et changement (modification planifiée). Le vocabulaire peut varier ; les circuits et responsabilités doivent être connus.

Un support efficace qualifie l'urgence métier, l'impact, le site, le périmètre et les symptômes sans collecter inutilement des données de santé. Il informe les utilisateurs, escalade au bon niveau et suit jusqu'au rétablissement confirmé. Les délais contractuels doivent être reliés aux besoins métier ; un SLA ne vaut pas service acceptable si l'impact clinique n'a pas été considéré.

### 12.2 Changements et mises à jour

Toute modification pertinente évalue risques, compatibilité, interfaces, habilitations, migration, sauvegarde et retour arrière. Les changements urgents sont tracés et revus après mise en œuvre. Un environnement de test représentatif et des notes de version réduisent les surprises. La fenêtre de maintenance est coordonnée avec les services et partenaires concernés.

### 12.3 Contrats et fournisseurs

Le contrat et ses annexes décrivent périmètre, service, disponibilité, support, sécurité, incidents, audit, sous-traitants, confidentialité, localisation pertinente, réversibilité, conservation, suppression, responsabilité et coûts de sortie. Vérifier les certifications et engagements annoncés, leur portée et leur validité. Tenir à jour les contacts d'escalade, y compris en dehors des heures ouvrées pour les services critiques.

La dépendance fournisseur se gère par documentation, compétences internes minimales, formats d'export ouverts quand appropriés, test de réversibilité, inventaire des interfaces et veille sur fin de support. Le plan de sortie doit préciser données, métadonnées, pièces, identifiants, journaux et preuves de suppression.

### 12.4 Mesurer l'exploitation

Suivre disponibilité perçue, incidents par gravité et cause, délai de rétablissement, incidents récurrents, changements échoués, âge des versions, réussites de sauvegarde et de restauration, demandes en attente et retours utilisateurs. Les métriques sont interprétées dans leur contexte ; une baisse des tickets peut signifier une amélioration ou une difficulté à joindre le support.

**À retenir.** La maintenance et le support sont des composantes du service, financées et gouvernées dès le choix.

## Chapitre 13 — Innovation et intelligence artificielle avec discernement

### 13.1 Distinguer les familles d'usage

Un outil d'automatisation documentaire, une recherche dans des procédures, une analyse statistique, un modèle prédictif et un système d'aide à la décision clinique ne présentent pas les mêmes risques. Décrire la finalité réelle, les utilisateurs, les personnes concernées, les données, le degré d'autonomie, les conséquences d'une erreur et la possibilité de contrôle humain.

Une IA générative peut produire une réponse plausible mais fausse, omettre une information ou divulguer ce qu'elle a reçu. La pseudonymisation ne suffit pas toujours à rendre l'usage acceptable. Ne saisir aucune donnée de santé, identité, compte rendu ou secret dans un outil public ou externe non expressément autorisé par l'établissement.

### 13.2 Une progression prudente

Commencer éventuellement par un cas administratif non sensible, avec corpus autorisé et relecture humaine ; poursuivre vers l'analyse agrégée après examen de la qualité et du risque de réidentification ; considérer les usages sur dossier ou en appui clinique comme des usages à risque élevé nécessitant une qualification complète et une gouvernance renforcée. Les niveaux ne sont pas des autorisations automatiques.

Avant un pilote, vérifier finalité et base légale, information, minimisation, sécurité, contrat, sous-traitants, transferts, conservation, AIPD si requise, qualification réglementaire, éventuelle réglementation des dispositifs médicaux, biais, performance par sous-population, validation humaine, surveillance, procédure d'arrêt et responsabilité. Le règlement européen sur l'IA et ses calendriers ont des dispositions progressives ; vérifier le texte et les évolutions applicables à la date du projet.

### 13.3 Évaluer, surveiller, arrêter

Définir un protocole avant le test : jeu d'évaluation autorisé et représentatif, critères de précision et d'omission, erreurs dangereuses, biais, charge humaine, seuil de refus, journalisation minimisée, validation par utilisateurs compétents et conditions d'arrêt. Comparer à une référence et à une solution sans IA. Après mise en service, surveiller dérive, changements de modèle, retours, incidents et distribution des erreurs. La décision professionnelle reste attribuée à une personne habilitée lorsque l'usage le requiert.

**Scénario fictif.** Une équipe souhaite résumer un lot de documents. Le pilote commence avec des documents fictifs ou préparés dans un environnement autorisé, mesure omissions et erreurs, et exige que chaque proposition soit vérifiée contre la source. Il s'arrête si cette vérification est trop coûteuse ou si les erreurs pertinentes dépassent les seuils convenus.

**À retenir.** L'innovation est une hypothèse à vérifier, non une fin ; chaque projet doit pouvoir être refusé ou arrêté.

## Chapitre 14 — Feuille de route pédagogique pour le cas Mangot-Vulcin

Ce chapitre propose une démarche de découverte pour un chef de projet. Il ne décrit ni le calendrier, ni les projets, ni les responsables réels du CHMD.

### Jours 1 à 30 : écouter et cadrer

Rencontrer direction, DSI, responsables médicaux, cadres, professionnels, fonctions qualité, DIM, RSSI, DPO, représentants des services supports et, selon les sujets, structures partenaires. Confirmer le périmètre institutionnel : site, activités, structures rattachées, interfaces avec d'autres entités et responsabilités. Observer au moins un parcours représentatif et un mode de travail en mobilité si cela relève du périmètre. Recueillir irritants et incidents sans chercher immédiatement un fournisseur.

**Livrables :** carte provisoire des parties prenantes ; liste des parcours à étudier ; registre d'hypothèses et inconnues ; problèmes prioritaires et décisions urgentes.

### Jours 31 à 60 : cartographier et qualifier

Inventorier applications et flux critiques avec validation de leurs propriétaires. Examiner annuaire, identité, accès, réseau, sauvegardes, support, contrats et modes dégradés en restant dans le cadre d'autorisation. Choisir une question de pilotage et écrire sa définition avec le DIM et les métiers. Classer les actions selon risque, urgence, dépendances et capacité.

**Livrables :** fiches application/flux ; carte de dépendances ; risques et contrôles existants ; fiche d'indicateur ; premières propositions de trajectoire.

### Jours 61 à 90 : tester les fondamentaux

Réaliser un exercice sur table d'indisponibilité, vérifier la restauration d'une sauvegarde dans un cadre contrôlé, tester un parcours et ses exceptions, puis documenter les écarts. Présenter les résultats aux instances compétentes. Qualifier un cas d'usage numérique ou IA seulement si le problème est avéré, le périmètre autorisé et les contrôles disponibles.

**Livrables :** compte rendu d'exercice ; plan de correction avec responsables et dates ; décision argumentée de lancer, différer ou arrêter les initiatives.

### Mois 4 à 12 : consolider, livrer, apprendre

Déployer par étapes adaptées au risque. Chaque étape confirme prérequis, formation, support, sécurité, qualité, continuité et mesure du résultat. Réexaminer la feuille de route à partir des incidents, retours, évolutions réglementaires, coûts et capacités des équipes. Le délai dépend des ressources et des décisions locales ; les urgences de sécurité ou de continuité ne doivent pas attendre une cartographie exhaustive.

### Tableau de bord de progression

| Domaine | Preuve initiale | Résultat visé | Revue |
|---|---|---|---|
| Gouvernance | Décisions et rôles dispersés ou non confirmés | Propriétaires, arbitrages et risques consignés | Instance désignée |
| Applications / flux | Inventaire partiel, responsabilités à vérifier | Cartographie critique validée et maintenue | Propriétaires applicatifs |
| Identité / données | Règles à observer et écarts à mesurer | Circuit de correction, indicateurs de qualité | Identitovigilance, DIM, métiers |
| Accès / sécurité | Contrôles et preuves à collecter | Habilitations et mesures revues selon le risque | RSSI, DSI, responsables |
| Continuité | Procédures et restaurations à tester | Exercices documentés et actions clôturées | Métiers et DSI |
| Projets / adoption | Résultats attendus à préciser | Recette, accompagnement et bénéfices mesurés | Sponsor et utilisateurs |

Les niveaux de maturité sont décrits par preuves observables et non par une note seule : niveau exploratoire (responsable et procédure identifiés), structuré (contrôles et revues planifiés), piloté (résultats mesurés, exercices et amélioration démontrée). Une pratique n'est mature que si elle couvre les équipes et sites inclus dans son périmètre.

## Chapitre 15 — Fonctions supports et socle commun

### 15.1 Le SIH dépasse le dossier patient

Les services numériques cliniques reposent sur des fonctions moins visibles : identité des professionnels, annuaire, postes, réseau, téléphonie, impression, gestion des équipements, gestion documentaire, achats, finances, ressources humaines, logistique et maintenance des locaux. Une panne de ces fonctions peut interrompre ou dégrader un soin autant qu'une panne de l'application clinique.

La cartographie doit donc suivre les services transversaux et leurs dépendances. Pour une consultation, par exemple, il peut falloir un rendez-vous fiable, un professionnel présent et habilité, un poste opérationnel, un réseau joignable, un dossier accessible, un canal de communication et des locaux utilisables. Il faut connaître les dépendances techniques mais aussi les processus qui rétablissent le service : remplacement du poste, ouverture des droits, réaffectation d'une activité ou contact d'un partenaire.

### 15.2 Gestion des ressources humaines et habilitations

Les mouvements de personnels sont une source récurrente de risques d'accès. Le processus d'arrivée, mobilité, absence prolongée et départ doit lier la décision RH, le rôle professionnel, l'identité numérique, les applications et les moyens d'authentification. Un compte actif après un départ, ou un accès non mis à jour après changement de fonction, peut exposer des données ou permettre une action indue.

Établir des rôles et profils adaptés, au plus près des fonctions réelles. Un profil de base ne doit pas ouvrir des données qui ne sont pas nécessaires. Les accès temporaires ont une date d'expiration. Les exceptions sont justifiées et revues. Les comptes partagés compliquent l'imputabilité et doivent être évités sauf nécessité technique précisément encadrée, avec des mécanismes de traçabilité compensatoires.

Les annuaires et référentiels professionnels doivent distinguer statut, fonction, site, équipe, délégation et période de validité. Une personne peut exercer plusieurs rôles ; le SI ne doit pas déduire une autorisation clinique uniquement d'une appartenance administrative approximative.

### 15.3 Finances, achats, pharmacie et logistique

Les fonctions de gestion permettent la disponibilité de ressources nécessaires aux soins. Les processus financiers et d'achat doivent maintenir la séparation des tâches, l'approbation et la piste d'audit. Les outils de stocks et de logistique doivent refléter les mouvements réels et permettre de traiter les écarts. La pharmacie et le circuit du médicament, lorsqu'ils relèvent du périmètre, sont des processus de sécurité clinique : toute évolution implique pharmaciens, professionnels concernés, responsables médicaux et experts en sécurité.

Le SIH de santé mentale ne se réduit pas aux soins et aux notes cliniques. Il faut considérer les unités et services réellement présents, les conditions d'approvisionnement, les équipements, l'entretien et la continuité des services supports. Leur disponibilité peut dépendre de prestataires et d'infrastructures partagés avec d'autres entités.

### 15.4 Téléphonie, mobilité et collaboration

Les professionnels de terrain peuvent travailler dans des contextes où un poste fixe, une liaison stable ou un accès à tous les outils n'est pas garanti. Avant de proposer une solution mobile, préciser appareils autorisés, chiffrement, verrouillage, effacement à distance, mise à jour, accès réseau, stockage local, confidentialité de l'écran, procédure de perte et règles de prise de notes. Le téléphone personnel ou la messagerie grand public ne devient pas un outil professionnel acceptable par simple commodité.

Les annuaires, outils de réunion et communications doivent limiter les informations sensibles au nécessaire. Confirmer l'identité des interlocuteurs et le canal avant de partager un document. Les pratiques de télétravail et de téléconsultation, si présentes, exigent elles aussi un environnement confidentiel, des procédures adaptées et une appréciation des obligations applicables.

### 15.5 Accessibilité et inclusion numérique

Un service numérique doit être conçu pour des utilisateurs aux niveaux d'aisance, capacités, langues, situations et environnements de travail variés. Les personnes accompagnées ne peuvent pas être présumées connectées, équipées ou capables d'utiliser un portail. Prévoir des voies de contact non numériques, une assistance compréhensible et des adaptations utiles. L'accessibilité concerne aussi les professionnels : contrastes, clavier, lecteurs d'écran, ergonomie, latence et simplicité de navigation ont un effet sur la sécurité et le temps disponible.

**À retenir.** Le socle commun du SIH est constitué de services cliniques et non cliniques ; leur criticité se mesure par les effets de leur indisponibilité sur les missions.

**À faire.** Répertorier les dépendances partagées (annuaire, réseau, énergie, téléphonie, support, locaux et fournisseurs) dans les fiches des services les plus critiques.

## Chapitre 16 — Cas fil rouge : concevoir une transition coordonnée

Ce cas composite est **entièrement fictif**. Il illustre une méthode d'analyse pour un site de santé mentale comme Mangot-Vulcin ; il ne décrit ni une personne, ni un événement, ni un système réel du CHMD. Les données identifiantes sont absentes. Le cas se concentre sur le système de travail, pas sur une décision clinique.

### 16.1 Situation initiale et problème à résoudre

Une équipe souhaite améliorer la coordination lorsqu'une personne passe d'une prise en charge hospitalière à une modalité de suivi ambulatoire. Les professionnels rapportent que l'information utile n'est pas toujours disponible au moment attendu ; certains vérifient par téléphone, d'autres ressaisissent des éléments. La direction demande une « interface entre les logiciels ».

L'équipe de projet suspend la solution prématurée et formule le problème à vérifier : « À la date du relais, les professionnels habilités disposent-ils des informations nécessaires et savent-ils si le destinataire les a reçues et prises en compte, sans multiplier les copies ni retarder la transition ? » Cette question doit être discutée avec le terrain. Le projet peut être reformulé ou abandonné si l'observation montre une cause différente.

### 16.2 Découverte du parcours

Un atelier réunit professionnels de l'unité, professionnels ambulatoires, encadrement, DSI, responsable de la qualité, DIM selon les informations étudiées, DPO et RSSI pour les dimensions concernées. Les partenaires sont associés uniquement si leur rôle dans le périmètre est confirmé. Les personnes accompagnées ou leurs représentants peuvent contribuer selon les modalités adaptées.

L'équipe suit le parcours et marque chaque événement :

| Événement à observer | Questions de vérification |
|---|---|
| Décision de relais | Qui décide et comment l'action est-elle enregistrée ? |
| Préparation du document | Qui rédige, qui valide, quelles informations sont nécessaires ? |
| Confirmation de l'identité | Quelle source et quel circuit en cas de doute ? |
| Désignation du destinataire | Comment vérifier rôle, équipe, adresse et habilitation ? |
| Transmission | Quel canal est autorisé ? Quel accusé est attendu ? |
| Prise en compte | Comment le destinataire signale qu'il a reçu et traité la demande ? |
| Correction ou annulation | Comment éviter que les deux systèmes divergent ? |
| Indisponibilité | Quels actes peuvent continuer et comment seront-ils rapprochés ? |

Les observations distinguent faits vérifiés, variantes, inquiétudes et hypothèses. Les entretiens ne sont pas un substitut à l'observation : le travail prescrit et le travail réel peuvent différer.

### 16.3 Définir les données et le partage

Le groupe établit une liste minimale d'informations pour le relais et justifie chaque élément par son usage. Il ne demande pas une copie intégrale du dossier par défaut. Les responsables cliniques définissent le contenu professionnel pertinent ; les responsables de traitement et le DPO aident à clarifier finalité, destinataires et règles d'information. Les règles de secret et de partage sont vérifiées dans le contexte précis.

L'identité doit être rapprochée selon la procédure applicable. Une identité incertaine entraîne une file de traitement et une validation par les personnes autorisées, pas une fusion automatique. Chaque document conserve auteur, date, statut et provenance. Une version corrigée ne doit pas laisser subsister une version périmée utilisable sans avertissement.

### 16.4 Comparer les options de solution

Le groupe examine au moins quatre familles d'options :

1. Clarifier la procédure et les responsabilités sans nouvelle application.
2. Corriger la configuration et les droits des outils existants.
3. Mettre en place un échange standardisé et suivi entre applications.
4. Ajouter une nouvelle fonction ou un nouvel outil, si les options précédentes ne couvrent pas le besoin.

Pour chaque option, évaluer gain pour les équipes, risque clinique, conformité, charge de saisie, coût total, dépendances, continuité, maintenance, accessibilité et réversibilité. Une interface ne résout pas une absence de responsable, une mauvaise définition de l'événement ni des droits incohérents.

### 16.5 Spécifier le flux et les responsabilités

Si une interface est retenue après instruction, la spécification décrit l'événement déclencheur, les données minimales, l'identifiant de la personne, le destinataire, le format/profil, le canal, la preuve de réception, le suivi d'erreur, les reprises et le propriétaire métier. Le groupe définit si l'accusé confirme un transport technique, une réception par l'application ou une prise en compte par un professionnel : ces états ont des sens différents.

Un tableau RACI évite les zones grises. Exemple à adapter, qui ne constitue pas l'organigramme du CHMD :

| Activité | Responsable opérationnel | Décideur / valideur | Consultés |
|---|---|---|---|
| Définition du contenu clinique | Équipe métier désignée | Responsable clinique compétent | DIM, qualité |
| Règles d'identité | Fonction d'identitovigilance | Responsable désigné localement | Admission, DSI |
| Conception du flux | Équipe d'intégration | Propriétaire métier et architecture | Fournisseurs, RSSI |
| Analyse des données personnelles | Équipe projet fournit les éléments | Responsable de traitement | DPO, juridique |
| Sécurité et accès | DSI / RSSI selon l'organisation | Responsable de risque désigné | Métiers, fournisseur |
| Support et anomalies | Centre de service / propriétaire du flux | Responsable de service | Équipes destinataires |

### 16.6 Recetter les cas nominaux et les défauts

La recette utilise des cas fictifs ou des données de test approuvées. Elle couvre au minimum :

- identité vérifiée et document correctement transmis ;
- doublon, identité provisoire, correction et homonymie ;
- document non validé, modifié après envoi, retiré ou devenu obsolète ;
- destinataire absent, habilitation insuffisante ou adresse inconnue ;
- échange retardé, rejeté, dupliqué ou reçu plusieurs fois ;
- coupure réseau avant, pendant ou après la transmission ;
- professionnel qui quitte le service ou change d'équipe ;
- urgence et fonctionnement en mode dégradé ;
- accès injustifié, tentative de partage hors périmètre et alerte associée ;
- correction de données après retour au fonctionnement normal.

Pour chaque test, préciser résultat attendu, preuve, responsable, gravité et seuil d'acceptation. Le test doit démontrer que l'anomalie est visible et attribuée à quelqu'un. Une interface qui perd silencieusement les rejets n'est pas acceptable même si la majorité des messages réussit.

### 16.7 Déployer et mesurer

Le déploiement commence dans un périmètre limité choisi par les responsables locaux, sans supposer qu'un service particulier est le meilleur pilote. Avant la mise en service : formations par rôle, procédures de support, contacts fournisseur, indicateurs, mode dégradé, critères de suspension et plan de retour. Les équipes savent comment signaler une anomalie sans envoyer de données sensibles dans un canal non autorisé.

Les mesures de départ sont prises avant la mise en service : délai entre décision et réception utile, fréquence de vérifications manuelles, nombre et type de rejets, taux d'identités à corriger, charge de ressaisie, incidents et appréciation des équipes. Après le pilote, comparer des périodes et périmètres cohérents ; documenter les événements extérieurs et limites. Un indicateur seul ne démontre pas que la solution a causé une amélioration.

La décision de généraliser, corriger, poursuivre l'observation ou arrêter est consignée. Les risques résiduels et dépendances sont présentés aux décideurs compétents. La sortie du pilote comprend fermeture des accès, suppression des jeux de test selon les règles, traitement des données temporaires et conservation des preuves nécessaires.

### 16.8 Leçons transférables

Ce cas montre plusieurs principes réutilisables : partir d'un problème mesurable ; observer le travail ; distinguer réception technique et effet métier ; limiter le contenu échangé ; gérer les exceptions ; tester l'indisponibilité ; attribuer le suivi des erreurs ; associer les fonctions compétentes sans leur transférer les décisions métier ; mesurer avant de généraliser. Si le besoin concerne en réalité la planification, l'effectif, les responsabilités ou la qualité de saisie, une interface peut être la mauvaise réponse.

## Chapitre 17 — Évaluer la maturité et améliorer dans la durée

### 17.1 Une maturité observable

Un modèle de maturité aide à choisir une prochaine étape. Il ne constitue pas un classement des personnes ou des services. Pour chaque thème, collecter des preuves et décrire la couverture, la fréquence, les exceptions et le résultat.

| Niveau | Description observable |
|---|---|
| 0 — inconnu | Périmètre, responsable ou preuve non identifiés |
| 1 — réactif | Pratique dépendante des personnes ; réponse après incident |
| 2 — défini | Règles, responsables et procédures formalisés pour le périmètre |
| 3 — maîtrisé | Contrôles périodiques, indicateurs, exercices et traitement des écarts |
| 4 — amélioré | Tendances analysées, contrôles ajustés, résultats vérifiés et apprentissage partagé |

Une note globale peut masquer un risque important. Conserver la maturité par thème et les preuves correspondantes : gestion des accès, restauration, identitovigilance, flux, fournisseurs, formation, gestion des incidents et conduite des changements. Un niveau élevé dans la documentation n'efface pas un échec de restauration.

### 17.2 Audit, contrôle et revue

Définir un programme proportionné de revues : échantillonnage des habilitations, examen des comptes inactifs, test des procédures, contrôle des contrats et certifications, revue des journaux pertinents, validation des données d'indicateurs et exercice de continuité. Les contrôles doivent respecter le droit du travail, les règles de confidentialité, l'information des personnes concernées et la gouvernance locale.

Toute non-conformité ou anomalie donne lieu à une analyse des causes, à une action, à un responsable et à une date. La clôture est fondée sur une preuve de correction et, lorsque pertinent, un nouveau test. Les actions « sensibiliser les équipes » sont trop vagues sans préciser public, contenu, canal, mesure et responsable.

### 17.3 Retours d'expérience

Après incident ou exercice, créer un espace d'analyse sans recherche réflexe de faute individuelle. Reconstituer la chronologie, les informations disponibles à chaque acteur, les dépendances, contrôles et décisions. Distinguer cause immédiate, facteurs contributifs et faiblesses systémiques. Les actions peuvent relever de la technique, du processus, du contrat, de la formation ou de la gouvernance.

Un retour d'expérience doit être partagé avec les équipes concernées, tout en protégeant les données personnelles et informations sensibles. Les mesures d'amélioration sont suivies jusqu'à vérification ; le compte rendu n'est pas en soi une amélioration.

### 17.4 Revue annuelle du portefeuille

Une revue périodique vérifie que chaque service a un propriétaire, une stratégie de maintenance, un financement, un niveau de criticité, des exigences de continuité, un support et un plan de sortie. Elle examine nouvelles réglementations, évolutions des activités, changements de fournisseurs, besoins de compétences et risques émergents. Les projets sont re-priorisés lorsque les hypothèses initiales changent.

La stratégie du SIH est donc un processus vivant. Elle doit être reliée à la gouvernance de l'établissement et à son calendrier réel, et non figée dans un schéma directeur qui ne serait jamais réexaminé.

## Chapitre 18 — Conclusion : un SIH est une capacité collective

Un SIH fiable ne résulte pas d'un grand projet unique. Il s'obtient par des décisions cohérentes entre parcours, données, applications, architecture, sécurité, exploitation et compétences. Il reste imparfait et doit pouvoir apprendre : incidents analysés, contrôles testés, rôles revus, coûts compris et outils retirés lorsqu'ils n'apportent plus de valeur.

Pour le cas Mangot-Vulcin, la première responsabilité d'un lecteur ou chef de projet n'est pas de supposer ce qui existe, mais de le découvrir avec les personnes qui rendent le service. Le bon diagnostic respecte le travail réel, distingue le fait de l'hypothèse, protège la confidentialité et fait remonter les incertitudes. La bonne feuille de route transforme ensuite les priorités en changements soutenables et mesurables.

Le numérique hospitalier n'est ni une fin en soi, ni un domaine réservé aux informaticiens. C'est une capacité collective au service des missions de l'établissement et des personnes qu'il accompagne.

---

# Annexes pratiques

## Annexe A — Fiche d'observation d'un parcours

| Champ | À documenter |
|---|---|
| Parcours et situation observée | Population, étape, contexte et date |
| Déclencheur et résultat attendu | Événement initial et preuve de fin |
| Acteurs et responsabilités | Rôle, équipe, partenaire et relai |
| Informations utilisées | Donnée/document, source, nécessité et qualité |
| Actions et outils | Étapes réelles, saisies, copies, appels et vérifications |
| Exceptions | Identité incertaine, retard, indisponibilité, refus, correction |
| Risques | Confidentialité, erreur, délai, rupture, charge |
| Contrôles | Prévention, détection, escalade, réconciliation |
| Amélioration | Hypothèse, responsable, indicateur et échéance |

## Annexe B — Fiche application et flux

**Application :** nom, version, fonction, sites, utilisateurs, propriétaire métier, responsable technique, support, éditeur, contrat, hébergement, fin de support, criticité et dépendances.

**Données :** catégories, finalités, origine, source de référence, accès, conservation, export, qualité, environnement de test et responsable.

**Flux :** émetteur, destinataire, événement, contenu, format/profil/version, transport, authentification, chiffrement, fréquence, accusé, journalisation, rejet, reprise, supervision, responsable et procédure de correction.

**Continuité :** impact, RTO, RPO, mode dégradé, contacts, sauvegarde, dernière restauration testée, ordre de reprise et actions ouvertes.

## Annexe C — Feu vert avant mise en production

- [ ] Le problème métier, les bénéficiaires, le périmètre et les critères de succès sont approuvés.
- [ ] Les parcours nominaux, exceptions et situations urgentes ont été testés par les utilisateurs représentatifs.
- [ ] Les propriétaires métier, technique, données, flux et support sont identifiés.
- [ ] Les données migrées ou échangées ont été rapprochées et les écarts traités selon des critères approuvés.
- [ ] Les droits sont fondés sur les rôles et le besoin ; leur revue et leur retrait sont organisés.
- [ ] Le DPO a été sollicité sur les traitements ; AIPD réalisée si requise ; information et droits examinés.
- [ ] Le RSSI et les responsables ont examiné les risques, contrôles, comptes techniques et accès fournisseur.
- [ ] Les sauvegardes, restaurations, modes dégradés et retours arrière ont été testés selon la criticité.
- [ ] Le contrat, les niveaux de service, la chaîne de sous-traitance et la réversibilité sont compris.
- [ ] Les utilisateurs et le support ont reçu formation, consignes, documentation et voie de signalement.
- [ ] Les indicateurs de départ, surveillance, critères de suspension et revue post-déploiement sont définis.
- [ ] Les réserves, risques résiduels, décisions et personnes qui les acceptent sont consignés.

## Annexe D — Registre des risques

| ID | Scénario | Actif / activité | Impact | Contrôles existants | Risque résiduel | Responsable | Action / échéance |
|---|---|---|---|---|---|---|---|
| R-01 | Exemple à remplacer par un risque constaté | Service concerné | À évaluer avec le métier | Preuves à recueillir | Décision documentée | Nom / fonction | Mesure, date |

Ne pas inscrire de données nominatives de patients dans un registre de projet. Le registre décrit le scénario et ses conséquences, pas les dossiers concernés.

## Annexe E — Canevas de fiche indicateur

| Rubrique | À renseigner |
|---|---|
| Nom / question de décision | … |
| Définition et périmètre | … |
| Population et unité d'analyse | … |
| Numérateur / dénominateur / exclusions | … |
| Sources et règles de qualité | … |
| Période, fréquence et date d'extraction | … |
| Responsable métier et validateur | … |
| Limites, biais et petits effectifs | … |
| Décisions possibles et revue prévue | … |

## Annexe F — Glossaire

| Terme | Sens dans cet ouvrage |
|---|---|
| AIPD | Analyse d'impact relative à la protection des données |
| ANS | Agence du numérique en santé |
| API | Interface permettant à des logiciels d'échanger des fonctions ou données |
| CI-SIS | Cadre d'Interopérabilité des Systèmes d'Information de Santé |
| CHMD | Centre Hospitalier Maurice Despinoy |
| CHMV | Sigle utilisé comme repère éditorial du cas Mangot-Vulcin, sans valeur de dénomination juridique vérifiée |
| DIM | Département d'Information Médicale |
| DPO | Délégué à la protection des données |
| HDS | Hébergement de données de santé, régime de certification défini par les textes applicables |
| INS | Identité Nationale de Santé |
| MOA / MOE | Maîtrise d'ouvrage métier / maîtrise d'œuvre technique |
| PCA / PRA | Plan de continuité d'activité / plan de reprise d'activité |
| RIM-P | Recueil d'Information Médicale en Psychiatrie |
| RPO / RTO | Perte de données maximale acceptable / délai cible de reprise |
| RSSI | Responsable de la sécurité des systèmes d'information |
| SIH | Système d'information hospitalier |
| SI | Système d'information |
| SLA | Engagement de niveau de service défini contractuellement |

## Repères documentaires et sources à vérifier

Ces références constituent des points de départ. Consulter la version officielle à jour, déterminer l'applicabilité au traitement ou au service concerné et solliciter les fonctions compétentes.

- Règlement (UE) 2016/679 (RGPD), EUR-Lex : https://eur-lex.europa.eu/eli/reg/2016/679/oj
- Règlement (UE) 2024/1689 sur l'intelligence artificielle, EUR-Lex : https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- Code de la santé publique, notamment les dispositions relatives au secret, au partage et à l'hébergement des données de santé, sur Légifrance : https://www.legifrance.gouv.fr/
- Agence du numérique en santé : CI-SIS, INS, identitovigilance, MSSanté, Pro Santé Connect, PGSSI-S et HDS : https://esante.gouv.fr/
- CNIL : protection des données, AIPD et intelligence artificielle : https://www.cnil.fr/
- Haute Autorité de santé : certification des établissements de santé et évaluation des établissements et services sociaux et médico-sociaux : https://www.has-sante.fr/
- ATIH : informations sur les recueils d'activité, dont la psychiatrie : https://www.atih.sante.fr/
- Travaux de Cédric Cartau sur la stratégie et la sécurité des systèmes d'information hospitaliers : référence d'inspiration générale uniquement, sans emprunt de contenu.

**Note éditoriale.** Ce manuscrit constitue une première version étoffée, pas encore l'équivalent en volume d'un ouvrage imprimé de 152 pages. Pour viser cette pagination, il faut approfondir les chapitres avec des entretiens et des données validées par le CHMD, ajouter des schémas originaux, des études de cas, un index, une bibliographie vérifiée et une relecture métier/juridique. Le nombre final de pages dépend du format, de la typographie, des illustrations et de la composition ; ce fichier Markdown n'est pas présenté comme une édition paginée de 152 pages.
