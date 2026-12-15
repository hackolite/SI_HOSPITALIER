## Infrastructures et dispositifs médicaux connectés

Les infrastructures hospitalières réunissent des équipements informatiques, des réseaux, des locaux techniques et des systèmes de soins qui n'ont ni le même cycle de vie ni les mêmes responsables. Les dispositifs médicaux connectés ajoutent des enjeux de sécurité et de disponibilité clinique : leur modification peut exiger l'accord du fabricant et une validation biomédicale. Ce chapitre décrit les dépendances d'infrastructure, l'organisation du cycle de vie des équipements et la coopération entre DSI, biomédical, métiers et fournisseurs.

### Un socle commun, des contraintes différentes

Le socle comprend les postes, serveurs, stockage, réseaux filaires et sans fil, services d'identité, téléphonie, alimentation électrique, climatisation, supervision, sauvegarde et hébergement. Les équipements biomédicaux peuvent inclure automates, modalités d'imagerie, moniteurs, pompes, dispositifs de télésurveillance et consoles de soins. Les systèmes techniques du bâtiment — contrôle d'accès, gestion énergétique, ascenseurs, alarmes — peuvent eux aussi dépendre de réseaux et de prestataires.

Un équipement est inventorié même s'il est loué, géré par un fournisseur ou installé avant l'arrivée d'une équipe. Sa fiche indique le responsable métier, le propriétaire, le fabricant, la version, les interfaces, le niveau de criticité, les accès de maintenance, les contraintes de mise à jour, les dates de support et les mesures compensatoires. Les inventaires de la DSI, du biomédical et des services techniques sont rapprochés régulièrement.

| Population | Responsable métier à associer | Particularité de cycle de vie |
|---|---|---|
| Poste de travail | Service utilisateur, DSI | Renouvellement et correctifs planifiés |
| Serveur et stockage | DSI, exploitation | Capacité, sauvegarde, haute disponibilité |
| Dispositif médical | Biomédical, service clinique | Validation fabricant, maintenance réglementée |
| Équipement bâtiment | Services techniques | Continuité physique et réseau dédié |
| Terminal de fournisseur | Propriétaire du service, DSI | Accès externe, durée et journalisation |

### Dispositifs médicaux : sécurité et sécurité des soins

La sécurité numérique d'un dispositif médical ne se réduit pas à installer les dernières mises à jour. Le fabricant détermine les versions supportées, les conditions d'installation et les fonctions de sûreté ; l'établissement organise l'intégration, l'accès, la supervision et la continuité avec l'ingénierie biomédicale et les équipes cliniques. Toute modification suit le processus de gestion des changements et les exigences réglementaires applicables.

Avant le raccordement, examiner la fonction clinique, les flux nécessaires, les protocoles autorisés, l'identité utilisée, les ports ou services requis, les comptes de maintenance, la collecte des journaux, les dépendances de temps et les effets d'une interruption. Les échanges sont limités au nécessaire et isolés des zones bureautiques lorsque l'analyse le justifie. Les dispositifs non supportés font l'objet d'un plan de remplacement ou de mesures compensatoires datées : segmentation, filtrage, surveillance, restrictions d'accès et procédure d'incident.

Le plan de maintenance précise les notifications, fenêtres, essais, validation clinique, retour arrière et information des équipes. Le biomédical pilote les aspects de maintenance des dispositifs, la DSI les services réseau et d'identité, les métiers l'acceptabilité clinique, et le RSSI conseille sur les risques. Le fournisseur reçoit uniquement l'accès nécessaire, autorisé et traçable.

**Scénario fictif.** Une modalité d'imagerie ne supporte plus la version du système requise par la politique de sécurité. L'équipe ne la met pas à jour de façon autonome : elle vérifie le contrat et le support fabricant, mesure l'exposition, limite les communications, place l'accès de maintenance sous contrôle et établit une échéance de renouvellement. Le plan de continuité précise la solution de repli pendant l'intervention.

### Locaux, énergie et continuité

Un service hébergé sur site dépend du bâtiment : alimentation, onduleurs, groupes électrogènes, refroidissement, protection contre l'incendie, contrôle d'accès et procédures d'intervention. Les responsabilités de surveillance et les délais de remplacement sont écrits et exercés. Les sites insulaires et les établissements exposés aux aléas doivent vérifier l'autonomie réelle des équipements, le stock de pièces et les délais logistiques, plutôt que supposer qu'un contrat garantit une intervention immédiate.

La redondance électrique ou réseau est évaluée de bout en bout. Deux unités d'alimentation reliées au même circuit, deux chemins passant dans la même gaine ou deux services dépendant d'un opérateur commun ne constituent pas une séparation suffisante. Les tests de transfert et de restauration ont un périmètre, une fenêtre, des responsables et des critères de succès.

Le recours au cloud ou à un hébergeur externe ajoute des dépendances de connectivité, d'identité, de contrat, de localisation et de réversibilité. Pour les données de santé, déterminer les obligations d'hébergement applicables et vérifier le périmètre exact des garanties et de la chaîne de sous-traitance. La certification d'un hébergeur ne remplace pas l'analyse des responsabilités, des accès, des flux ou de la continuité.

### Cycle de vie et financement

L'acquisition comprend le coût d'intégration, les interfaces, la maintenance, les mises à jour, la formation, le support, le renouvellement, le stockage, la fin de vie et la réversibilité. Un équipement ne devrait pas être mis en service sans propriétaire, fiche d'inventaire, règle d'accès, contrat de maintenance et procédure de support. Les exigences de sécurité et d'interopérabilité sont insérées au marché et vérifiées en recette.

La fin de vie impose un effacement adapté des données, la révocation des certificats et comptes, le retrait des règles réseau, la restitution des éléments prêtés et l'archivage des dossiers de maintenance. Les données nécessaires à la continuité et aux obligations documentaires sont conservées selon des règles validées, pas sur un disque oublié dans un local.

### À retenir / à faire

- Rapprocher les inventaires DSI, biomédical et services techniques.
- Associer les compétences cliniques et biomédicales à chaque changement touchant un dispositif.
- Documenter les accès de maintenance, versions supportées et dérogations avec une échéance.
- Tester les dépendances physiques, les secours, la restauration et la sortie des équipements.

**En résumé.** Les infrastructures et dispositifs médicaux sont des services interdépendants. La sécurité durable associe fabricant, biomédical, DSI et équipes de soins, avec des décisions documentées qui préservent les fonctions cliniques.
