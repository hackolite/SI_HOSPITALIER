## Traces, journalisation et surveillance

Les traces permettent de reconstituer une action, de détecter une anomalie, de diagnostiquer une panne et de démontrer qu'un contrôle a été effectué. Elles peuvent aussi contenir des données personnelles et révéler des informations sensibles sur les soins. Ce chapitre distingue la journalisation opérationnelle de la surveillance, définit les événements prioritaires, décrit leur protection et propose une organisation de revue proportionnée.

### Définir les finalités avant de collecter

Une trace utile répond à une question définie : qui a accédé à un dossier, quel compte privilégié a modifié une configuration, quel message a été rejeté, quand une sauvegarde a échoué, ou quel service était indisponible. La journalisation n'est pas une collecte indifférenciée de tout ce que les systèmes peuvent enregistrer.

Pour chaque source, documenter la finalité, le responsable, les événements collectés, les destinataires, les modalités d'analyse, la durée de conservation, l'accès et les conditions de suppression. Les règles relatives aux données personnelles, au secret professionnel, à l'information des agents et au contrôle de leur activité sont examinées avec le DPO, les ressources humaines et les fonctions juridiques compétentes.

| Source | Événements utiles | Point de vigilance |
|---|---|---|
| Dossier patient et applications métier | Consultation, modification, export, échec d'accès | Ne pas recopier le contenu clinique dans le journal |
| Annuaire et IAM | Connexion, changement de rôle, compte désactivé | Tracer les opérations privilégiées et leur approbation |
| Réseau et accès distant | Connexion, refus, changement de configuration | Réduire les données collectées aux besoins déclarés |
| Serveurs et bases | Démarrage, erreur, action administrative | Protéger les journaux contre l'altération |
| Sauvegardes et restauration | Tâche, résultat, suppression, test | Distinguer succès de copie et restauration vérifiée |
| Fournisseurs | Session de maintenance et actions réalisées | Relier la session à une autorisation et à une personne |

### Qualité et protection des journaux

Une trace exploitable contient un horodatage cohérent, un système et une version, un identifiant d'acteur ou de service, un type d'événement, un résultat et les éléments de contexte strictement nécessaires. Les horloges des systèmes sont synchronisées ; les écarts sont surveillés, car des journaux décalés compliquent l'analyse d'une crise. Les comptes de service sont identifiables et les connexions nominatives ne sont pas remplacées par un compte partagé.

Les journaux critiques sont transmis vers une plateforme centrale distincte des systèmes surveillés. Les droits de consultation et d'administration sont séparés ; l'effacement et la modification sont limités et détectés ; les accès eux-mêmes sont journalisés. Les transferts et stockages sont protégés, les sauvegardes testées, et une copie de preuve est préservée selon une procédure validée. Les mécanismes de hachage ou de scellement peuvent aider à démontrer l'intégrité, mais ne remplacent pas la maîtrise des accès et de la chaîne de conservation.

La conservation est définie par finalité et obligation applicable. Une durée unique pour toutes les traces est rarement justifiée : un journal technique de diagnostic, une trace d'accès à un dossier et une preuve liée à un incident n'ont pas nécessairement les mêmes besoins. Documenter les durées, les règles de purge et les gels exceptionnels décidés lors d'une investigation.

### Prioriser les sources et les cas d'usage

Un établissement commence par les sources qui éclairent les risques majeurs : authentification et privilèges, accès aux dossiers, accès distants, changements d'infrastructure, sauvegardes, sécurité des terminaux, services exposés et échanges critiques. Les cas d'usage sont écrits comme une question et un résultat attendu. Par exemple : détecter une suite d'échecs de connexion inhabituelle sur un compte privilégié, identifier un accès fournisseur hors fenêtre autorisée, ou alerter sur une absence de journaux d'un composant critique.

Le corrélateur ne sait pas ce qu'un événement signifie sans contexte. Les référentiels de comptes, d'applications, de sites, de rôles et de périodes de maintenance améliorent l'analyse. La couverture des journaux est mesurée par population et non par un seul pourcentage global ; une source indisponible ou mal configurée doit être visible comme un risque.

**Scénario fictif.** Un cadre signale qu'un dossier a été consulté sans raison apparente. La procédure confirme le périmètre, préserve les traces pertinentes, vérifie l'identité et le rôle de l'utilisateur, puis fait examiner le contexte par les responsables habilités. L'analyse n'est pas diffusée à un comité général ; les conclusions et suites sont communiquées aux seules personnes qui doivent agir, selon les règles de confidentialité et de procédure.

### Organiser la revue et la réponse

La surveillance peut être assurée en interne, par une équipe mutualisée ou par un prestataire de centre opérationnel de sécurité (SOC). Le contrat précise les sources couvertes, horaires, seuils, délais d'escalade, contacts d'astreinte, accès autorisés, conservation, notification d'incident et restitution des données en fin de contrat. La réception d'une alerte ne signifie pas que quelqu'un a pris la responsabilité de l'investiguer.

Chaque alerte a un niveau de priorité, un propriétaire, une procédure et une condition d'escalade. Les équipes distinguent faux positif, événement attendu, incident à confirmer et incident avéré ; les règles sont ajustées à partir des cas analysés. Les alertes liées au soin sont traitées avec le métier concerné, afin qu'une réponse technique ne compromette pas une prise en charge.

Une investigation établit la chronologie, les systèmes concernés, les décisions prises et les éléments conservés. Les journaux sont transmis de façon contrôlée, sans les modifier ; une copie de travail est séparée de la preuve. Les notifications réglementaires et aux personnes sont évaluées par les fonctions compétentes dans les délais applicables.

### Mesurer sans surveiller excessivement

Les indicateurs utiles comprennent la part des systèmes critiques qui transmettent des traces, le délai de détection et d'escalade, le nombre d'alertes en attente, la proportion d'accès privilégiés revus et la réussite des tests de restauration des journaux. Ils mesurent la capacité du dispositif, pas la productivité individuelle.

> **ATTENTION** — Les journaux d'accès aux dossiers de santé ne doivent pas devenir un outil de classement des professionnels. La finalité, l'information, l'accès aux résultats et les procédures de contrôle doivent être définis avant toute revue nominative.

### À retenir / à faire

- Associer chaque source de traces à une finalité, un responsable, des accès et une durée justifiée.
- Protéger les journaux contre l'altération, les pertes et les accès non autorisés.
- Commencer par des cas d'usage concrets et s'assurer que les alertes sont prises en charge.
- Préserver les preuves selon une procédure et associer les responsables métier en cas d'impact clinique.

**En résumé.** Une journalisation fiable rend les systèmes observables sans collecter sans limite. Sa valeur dépend de la qualité des événements, de leur protection et de la capacité humaine à interpréter et traiter les alertes.
