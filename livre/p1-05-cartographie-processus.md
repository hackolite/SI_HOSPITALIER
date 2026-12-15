## Cartographier les processus, les applications et les flux

Une cartographie utile aide à décider, à exploiter et à réagir lors d'un incident. Elle relie les activités aux applications, aux données, aux échanges et aux responsabilités sans prétendre inventorier chaque détail du SI. Ce chapitre distingue les vues métier, applicative et technique, propose une fiche minimale pour les processus et les interfaces, et décrit comment maintenir les cartes à jour.

### Trois vues complémentaires

La cartographie des processus décrit les activités, les décisions, les rôles et les résultats attendus. La cartographie applicative représente les fonctions numériques et les systèmes qui les rendent. La cartographie des flux montre les données ou messages échangés, leur sens, leur fréquence, leur transport et leur traitement en cas d'erreur. Un schéma d'infrastructure complète ces vues en précisant les réseaux, environnements, hébergements et dépendances techniques.

Ces vues ne se substituent pas les unes aux autres. Une application peut soutenir plusieurs processus ; un processus peut traverser plusieurs applications ; un flux peut être manuel, automatisé ou mixte. Les représenter dans un unique diagramme crée vite un dessin illisible. On conserve une vue d'ensemble lisible et des fiches de détail reliées par des identifiants stables.

| Vue | Éléments à représenter | Question à laquelle elle répond |
|---|---|---|
| Processus | Événements, tâches, décisions, rôles, exceptions | Comment le service est-il rendu ? |
| Applications | Fonctions, produits, propriétaires, cycle de vie | Quels systèmes soutiennent le service ? |
| Flux | Source, destination, données, transport, accusés, rejets | Comment l'information circule-t-elle ? |
| Technique | Réseaux, serveurs, hébergement, identité, sauvegardes | De quoi dépend le service pour fonctionner ? |

### Une fiche de processus et une fiche d'application

La fiche de processus indique le résultat, le périmètre, le propriétaire métier, les acteurs, les entrées, les sorties, les variantes, les indicateurs, les dépendances et les procédures de continuité. Elle pointe vers les applications et flux concernés, sans recopier leur documentation technique.

La fiche d'application donne au minimum le nom, l'éditeur, la version, la fonction, le propriétaire métier et technique, les utilisateurs et sites, la criticité, les catégories de données, le mode d'hébergement, le contrat, le support, les dépendances, les interfaces, les sauvegardes, la fin de support et le mode dégradé. Les informations déclarées par un fournisseur sont distinguées des vérifications faites par l'établissement.

**Scénario fictif.** Une panne de gestion des admissions affecte les mouvements, les prescriptions, les demandes de transport et la facturation. La fiche de l'application ne suffit pas à mesurer l'impact : la carte de processus montre les services concernés, et la carte des flux révèle que plusieurs applications reçoivent les mouvements par des interfaces distinctes. L'exercice de continuité peut alors déterminer quelles informations sont indispensables et dans quel ordre rétablir les échanges.

### Documenter chaque flux de bout en bout

Une fiche de flux couvre l'événement déclencheur, l'émetteur, le destinataire, les données échangées, le format, le protocole, l'identifiant de rapprochement, la fréquence, le propriétaire, le niveau de sensibilité, le mécanisme d'authentification, les contrôles, la journalisation, les accusés, les rejets et la reprise. Elle indique également si le flux transporte des données de santé personnelles, si un prestataire intervient et quelles règles encadrent la communication.

Un flux n'est pas maîtrisé parce qu'il est dessiné. Vérifier les journaux, les configurations et les responsabilités opérationnelles ; tester une perte de message, un doublon, un retard, un rejet et une reprise après interruption. Les échanges manuels — télécopie, courriel, export tableur, appel téléphonique — sont consignés lorsqu'ils portent une information critique. Ils ne sont pas assimilés à une interface sécurisée.

Les référentiels et normes applicables au flux sont déterminés avec les équipes compétentes. Les choix d'interopérabilité, de formats et de profils sont développés dans le chapitre dédié. Éviter de recopier dans les schémas des données réelles : une représentation anonymisée ou fictive suffit.

### Prioriser par criticité et niveau de confiance

Une cartographie exhaustive est rarement réaliste au premier jour. Commencer par les processus qui touchent directement aux soins, aux identités, aux prescriptions, aux résultats, à la continuité et aux obligations réglementaires ; ajouter ensuite les fonctions support et les dépendances communes. La criticité tient compte des conséquences d'une indisponibilité, d'une altération, d'une divulgation ou d'une perte de traçabilité.

Chaque fiche porte une date de vérification, un propriétaire et un niveau de confiance : déclaré, vérifié par document ou configuration, observé en exploitation, ou périmé. Une cartographie explicitement incomplète est préférable à une carte ancienne présentée comme exhaustive.

| Priorité | Preuve recherchée | Mise à jour à déclencher lors de… |
|---|---|---|
| Processus critique | Validation des métiers, mode dégradé testé | Changement d'organisation ou de parcours |
| Application critique | Contrat, version, responsable, sauvegarde vérifiés | Mise en production, renouvellement, incident |
| Flux sensible | Test de bout en bout et gestion des rejets | Changement d'interface ou de destinataire |
| Dépendance technique | Supervision ou test de restauration | Changement d'hébergement, réseau ou fournisseur |

### Faire vivre la cartographie

La cartographie est conservée dans un référentiel avec contrôle d'accès, historique des versions et date de revue. Un changement applicatif ne se clôt que lorsque les fiches touchées sont actualisées. Les achats demandent les informations nécessaires à la cartographie dès le dossier de consultation ; l'exploitation signale les versions, incidents et évolutions ; le RSSI et le DPO sont associés lorsque le périmètre de risque ou de données change.

Les outils peuvent aller du registre structuré aux solutions d'architecture d'entreprise. Le choix dépend du volume, des intégrations et de la capacité à maintenir les données ; un tableur versionné peut convenir au démarrage si un propriétaire et des règles de revue existent. L'outil ne remplace ni l'arbitrage métier ni le contrôle des sources.

> **ATTENTION** — Une carte de réseau qui omet un accès de maintenance ou un équipement connecté crée une fausse assurance. Confronter les schémas aux journaux, aux contrats, aux équipes biomédicales et aux services techniques.

### À retenir / à faire

- Séparer processus, applications, flux et infrastructure, puis relier ces vues.
- Attribuer un propriétaire et un niveau de confiance à chaque fiche.
- Tester les flux et leurs scénarios d'échec, pas seulement leur fonctionnement nominal.
- Mettre à jour la cartographie lors des changements et avant les exercices de continuité.

**En résumé.** Une cartographie est un outil de décision vivant. Sa qualité se mesure à sa capacité à éclairer un changement, une analyse de risque ou une reprise, pas au nombre de boîtes dessinées.
