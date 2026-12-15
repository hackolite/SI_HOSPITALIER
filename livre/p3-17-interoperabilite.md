## Interopérabilité, services numériques et coopération territoriale

L'interopérabilité permet à des organisations et à des systèmes différents d'échanger une information et de l'interpréter correctement pour une finalité autorisée. Un message techniquement transmis peut rester inutilisable si l'identité, le code, l'unité ou le contexte sont ambigus. Ce chapitre distingue les dimensions de l'interopérabilité, décrit les éléments d'un contrat de flux et propose une méthode de test, des échanges internes aux services numériques nationaux.

### Quatre dimensions à réunir

L'interopérabilité technique établit la connexion et le transport ; l'interopérabilité syntaxique définit la structure du message ; l'interopérabilité sémantique donne le même sens aux champs et codes ; l'interopérabilité organisationnelle précise qui échange, pour quoi faire, selon quelle responsabilité et avec quel suivi. Une solution peut réussir sur trois dimensions et échouer sur la quatrième.

| Dimension | Exemple d'écart | Preuve recherchée |
|---|---|---|
| Technique | Connexion disponible, mais file bloquée | Test bout en bout, supervision |
| Syntaxique | Champ ou format interprété différemment | Message conforme au profil convenu |
| Sémantique | Même code utilisé avec des sens distincts | Terminologie et dictionnaire validés |
| Organisationnelle | Destinataire non habilité ou rejet sans propriétaire | Convention, procédure, responsabilités |

La coopération territoriale ajoute les différences d'organisation, de calendrier, de référentiels et de gouvernance entre établissements. Un GHT peut mutualiser certaines fonctions sans imposer une application identique pour tous les métiers. Les frontières et responsabilités se documentent dans les conventions, les contrats et les fiches de flux.

### Standards et cadres de référence

Les standards de messagerie et de documents sont choisis selon l'usage, les exigences nationales et les capacités des systèmes concernés. HL7 v2 reste utilisé dans de nombreux échanges administratifs et cliniques ; FHIR propose des ressources et API web ; DICOM structure l'imagerie médicale ; les profils IHE décrivent des scénarios d'intégration combinant standards. Le Cadre d'interopérabilité des systèmes d'information de santé (CI-SIS) de l'Agence du numérique en santé précise des règles et profils applicables à certains échanges. La version en vigueur doit être consultée au cadrage et à la recette.

Un standard n'est pas une garantie de qualité, de sécurité ou de conformité. Les systèmes peuvent implémenter des versions différentes, des extensions locales ou des champs obligatoires distincts. Le profil retenu est donc nommé, versionné et associé à des exemples de messages conformes et rejetés. Les terminologies et jeux de valeurs sont harmonisés avec les métiers concernés.

### Définir un contrat d'interface

Le contrat décrit l'événement, les systèmes émetteur et destinataire, les identifiants, les données minimales, le format et sa version, le transport, l'authentification, le chiffrement, les contrôles, les accusés, les rejets, les délais, la journalisation, la conservation et le traitement des incidents. Il précise également les responsabilités de chaque organisation, les destinataires autorisés, les règles de changement et la procédure de fin de service.

Les exigences de protection des données et de secret sont étudiées avec les responsables compétents avant la mise en œuvre. Le fait qu'un standard permette un champ ne signifie pas que ce champ doit être transmis. La minimisation, la finalité, les habilitations et les bases juridiques sont examinées en fonction du contexte.

```text
Événement métier
  -> contrôle de l'identité et du contexte
  -> construction et validation du message
  -> transport authentifié et journalisé
  -> accusé de réception ou rejet explicite
  -> rapprochement par le destinataire
  -> suivi de l'écart et réconciliation après reprise
```

### Concevoir des tests de bout en bout

La recette couvre les cas nominaux et les défauts : identité provisoire ou corrigée, homonymie, champ absent, code inconnu, doublon de message, retard, indisponibilité, rejet du destinataire, reprise après coupure et modification de version. On vérifie à la fois le contenu, le sens métier, les droits et la preuve de réception. Un message rejeté doit être visible, attribué et traité ; une file d'attente silencieuse est une rupture de service.

**Scénario fictif — résultat transmis mais non intégré.** Un résultat de laboratoire apparaît dans les journaux de transport comme délivré, mais n'est pas visible dans le dossier. L'analyse distingue l'accusé du serveur de l'intégration métier : l'identifiant local n'est pas rapproché, le message reste en attente et aucune alerte n'est adressée à l'équipe. Le contrat de flux est complété par un accusé applicatif et une file de rejets surveillée.

Les tests utilisent des données fictives ou un environnement de recette conforme aux règles de sécurité. Les essais de charge sont proportionnés, autorisés et coordonnés avec les équipes d'exploitation ; ils ne sont pas effectués sur un système clinique en production sans procédure approuvée.

### Services numériques et identité nationale de santé

Les services numériques nationaux répondent à des fonctions distinctes. L'identité nationale de santé (INS) contribue au référencement de l'identité dans les conditions définies par le référentiel ; la messagerie sécurisée de santé (MSSanté) fournit un cadre d'échange entre acteurs habilités ; le dossier médical partagé (DMP), intégré à Mon espace santé, permet le dépôt et la consultation de documents dans le cadre prévu ; Pro Santé Connect contribue à l'authentification des professionnels vers les services compatibles. Les usages, droits, obligations et spécifications évoluent : les équipes vérifient les versions applicables et le périmètre d'autorisation avant intégration.

L'interconnexion ne remplace pas l'information des personnes, l'identitovigilance, le contrôle du destinataire ou les règles d'accès. Une donnée accessible via un service ne doit pas être consultée ou rediffusée sans motif autorisé. Les échanges avec le médico-social, les partenaires de ville et les autres établissements demandent une gouvernance explicite.

### À retenir / à faire

- Définir le résultat métier et la responsabilité avant de sélectionner un format.
- Nommer le standard, le profil, les terminologies et la version applicables.
- Tester rejets, doublons, retards et reprise, et vérifier l'accusé du destinataire final.
- Minimiser les données, authentifier les parties et documenter les responsabilités de chaque organisation.

**En résumé.** Un flux interopérable transporte une information compréhensible, attendue et autorisée. Sa qualité se vérifie de bout en bout, du déclencheur métier au traitement par le destinataire.
