## Partir des parcours et du travail réel

Un projet SIH commence souvent par une demande de logiciel, alors que le problème se situe dans une transition, une règle ou une information manquante. Observer un parcours de bout en bout permet de comprendre qui agit, ce qui doit être connu, où l'information se perd et ce qui se passe lorsque le cas n'est pas nominal. Ce chapitre propose une méthode d'observation respectueuse des personnes, de représentation des parcours et de conception avec les équipes.

### Le parcours comme unité d'analyse

Un parcours relie des événements vécus par une personne et des activités réalisées par plusieurs équipes : demande de prise en charge, admission, évaluation, décision, soins, transition, suivi et clôture. Les étapes peuvent traverser des services, des sites, des partenaires ou des systèmes qui n'ont pas le même propriétaire. Le parcours clinique n'est pas identique au parcours administratif ni au parcours de la donnée ; il faut les représenter séparément avant de les relier.

Pour chaque étape, décrire :

1. le déclencheur et le résultat attendu ;
2. les personnes et fonctions qui agissent, ainsi que leur responsabilité ;
3. l'information indispensable, sa source et son destinataire ;
4. l'outil, le support et le lieu de travail ;
5. le délai, les décisions et les validations ;
6. les exceptions fréquentes et les modes dégradés ;
7. la preuve que l'étape est terminée et que le relais a été accepté.

Une carte commence par un cas concret et suffisamment courant pour être compris par les équipes. Elle distingue le chemin nominal, les variantes importantes et les ruptures à risque. Elle n'essaie pas de montrer toutes les règles d'un établissement sur une seule page.

### Observer le travail sans mettre les personnes en cause

Les entretiens indiquent ce que les équipes pensent faire ; l'observation révèle aussi les gestes invisibles qui compensent les limites du système : appels, listes personnelles, double saisie, impressions, vérifications et ressaisies après erreur. L'observation doit être annoncée, limitée à l'objectif, organisée avec l'encadrement et conduite sans notation individuelle. Le but est d'améliorer le processus, pas de surveiller les professionnels.

Les ateliers réunissent des personnes qui réalisent réellement les tâches, les métiers qui reçoivent le relais, les fonctions support et, selon le projet, des représentants des usagers. Les groupes doivent inclure les horaires et sites moins visibles, les remplaçants, l'ambulatoire et les activités mobiles. Les témoignages sont consignés sans identifiant patient inutile ; les documents de cas réels ne sont pas projetés ou copiés dans un espace non autorisé.

| Technique | Ce qu'elle révèle | Précaution |
|---|---|---|
| Entretien individuel | Décisions, irritants, responsabilités perçues | Comparer les rôles, ne pas généraliser un témoignage |
| Observation contextualisée | Étapes réelles, interruptions, contournements | Informer, minimiser les données personnelles |
| Atelier de parcours | Variantes et désaccords entre équipes | Donner la parole aux fonctions de terrain |
| Analyse d'incidents | Ruptures déjà survenues et facteurs contributifs | Séparer apprentissage et recherche de faute |
| Analyse de traces agrégées | Délais, rejets et volumes | Vérifier la finalité et la qualité des données |

### Modéliser simplement et faire valider

Une représentation en couloirs (« swimlanes ») place les acteurs en lignes et les activités dans l'ordre du temps. Les événements, décisions, documents et transferts sont identifiés par des formes ou des couleurs cohérentes. BPMN peut être utile pour des processus détaillés, mais un diagramme compréhensible par les utilisateurs vaut mieux qu'une notation formelle que personne ne sait lire.

Pour chaque transfert, montrer l'émetteur, le destinataire, le contenu minimal, le canal, la confirmation de réception, le traitement des rejets et le responsable de la reprise. Un clic sur « envoyer » n'est pas la preuve que le destinataire a reçu ou compris l'information. Les points où une identité est vérifiée, une décision clinique prise ou une habilitation contrôlée méritent d'être visibles.

**Scénario fictif — transition vers l'ambulatoire.** Une personne quitte une unité d'hospitalisation et doit rencontrer une équipe ambulatoire. L'atelier cartographie cinq événements : décision de transition, préparation du document utile, validation, transmission et prise en compte par le destinataire. Il découvre que l'envoi ne confirme pas la réception et que les changements de rendez-vous ne sont pas toujours remontés à l'équipe d'origine. Le besoin porte donc autant sur les responsabilités et le suivi des erreurs que sur l'interface entre applications.

La carte est relue séparément par les personnes qui envoient et celles qui reçoivent le travail. Les écarts ne sont pas effacés : ils peuvent refléter une variation légitime, une procédure obsolète ou un risque. On décide ensuite lesquels harmoniser et lesquels préserver.

### Concevoir la solution et le mode dégradé

Une exigence utile décrit un résultat observable, non une fonction d'écran. « Le destinataire sait qu'un document attendu manque » est testable ; « ajouter une notification » ne précise ni destinataire, ni délai, ni action. Les exigences incluent les cas d'erreur, les droits d'accès, l'accessibilité, les délais de réponse, les journaux et la reprise.

Le mode dégradé est dessiné avec le processus nominal. Pour une panne, préciser les informations minimales à conserver, les personnes autorisées, les supports, le lieu de stockage, la durée d'utilisation, la réconciliation lors du retour au fonctionnement normal et la destruction des copies temporaires. Un mode papier non testé peut créer des erreurs d'identité ou des divergences de prescriptions.

Prototyper les écrans et tester des tâches représentatives avant le paramétrage définitif. Mesurer le temps, les erreurs, les interruptions et le nombre de ressaisies ; observer les utilisateurs dans leurs conditions réelles. Toute évolution importante de l'interface doit être revalidée avec les métiers. La recette vérifie des scénarios nominaux, des exceptions, des droits inadaptés et une interruption réseau.

> **ASTUCE** — Demander à une équipe de rejouer un parcours avec un cas fictif, en précisant à voix haute ce qu'elle attend du système. Les silences et les appels vers une autre équipe montrent souvent les points de rupture.

### À retenir / à faire

- Choisir un parcours précis et le suivre du déclencheur au résultat, y compris les relais.
- Observer les gestes réels sans transformer l'étude en évaluation individuelle.
- Séparer les faits observés, les règles écrites, les hypothèses et les variantes locales.
- Transformer les irritants en exigences testables et concevoir le mode dégradé en même temps.
- Faire valider la carte par les équipes émettrices, réceptrices et les responsables concernés.

**En résumé.** Le travail réel révèle le besoin que la demande initiale ne formule pas toujours. Un parcours bien compris évite d'automatiser une rupture ou de déplacer une erreur d'un service vers un autre.
