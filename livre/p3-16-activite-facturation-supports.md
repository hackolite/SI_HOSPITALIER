## Activité, facturation et fonctions support

Le système d'information hospitalier ne se limite pas au dossier de soin. Il relie l'activité réalisée, sa description, son financement, les factures et les ressources qui rendent le service possible. Ces chaînes mêlent données cliniques, administratives, financières et humaines, chacune ayant ses règles, ses responsables et ses échéances. Ce chapitre explique comment les suivre sans confondre activité, codage, recette et qualité des soins.

### De l'activité à la facture : une chaîne à plusieurs étapes

Une prise en charge produit des événements : admission, mouvements, consultations, actes, prescriptions, résultats, sortie et codage. Ces informations peuvent alimenter la facturation, les recueils d'activité, le pilotage et les obligations de reporting. Les applications et les règles varient selon le statut de l'établissement, ses activités et les textes en vigueur.

Dans les établissements concernés, le programme de médicalisation des systèmes d'information (PMSI) et les recueils propres aux activités — dont le recueil d'information médicalisée en psychiatrie (RIM-P) — s'appuient sur des informations décrites et codées selon des consignes applicables. Le département de l'information médicale (DIM) organise la qualité du codage et des transmissions ; les équipes cliniques et administratives restent responsables de la qualité des informations qu'elles produisent dans leur champ. Les modalités de financement et les nomenclatures doivent être vérifiées pour l'exercice et l'activité concernés.

```text
Événement de prise en charge
  -> saisie et validation dans les outils métier
  -> rapprochement identité / venue / activité
  -> codage et contrôle métier
  -> transmission réglementaire ou préparation de facturation
  -> rejets, corrections et rapprochements
  -> clôture et analyse des écarts
```

Le statut « transmis » ne prouve pas qu'un fichier a été accepté ; un rejet doit avoir un propriétaire, une échéance et un mécanisme de correction. La chaîne conserve la version de règle appliquée, les contrôles réalisés et les preuves de rapprochement.

| Étape | Responsable principal à identifier | Contrôle utile |
|---|---|---|
| Événement clinique ou administratif | Équipe réalisant l'activité | Exhaustivité, identité et date |
| Codage | DIM et professionnels selon les données | Cohérence avec les règles applicables |
| Constitution du flux | Équipe métier et DSI | Totaux, doublons, champs obligatoires |
| Transmission | Équipe désignée | Accusé, rejet, délai de reprise |
| Facturation ou valorisation | Finances et bureau concerné | Rapprochement avec les pièces sources |
| Clôture et pilotage | Direction financière, DIM, métiers | Écarts documentés et corrigés à la source |

### Rapprocher sans transformer le soin en indicateur

Les rapprochements entre dossier, mouvements, actes, codage et factures détectent les oublis, incohérences et doublons. Ils doivent être conçus avec des règles compréhensibles : période, périmètre, source, tolérances, exclusions, traitement des cas tardifs et autorité de correction. Un écart statistique appelle une analyse ; il ne prouve pas automatiquement une erreur individuelle ou une fraude.

Les chiffres de financement sont des résultats d'une chaîne de production, pas des mesures directes de la qualité clinique. Un objectif budgétaire ou de codage ne doit pas conduire à modifier la décision de soin ni à saisir une information inexacte. Les indicateurs sont interprétés avec le DIM, les responsables médicaux, les équipes financières et les contrôleurs concernés.

**Scénario fictif.** Un service constate un écart entre les journées enregistrées dans la gestion administrative et le tableau d'activité. L'analyse trouve des mouvements saisis après la clôture et une différence de définition de la période. Le groupe documente la règle, corrige les données à la source lorsqu'elle est erronée et ajoute un indicateur sur les mouvements non rapprochés. Il ne modifie pas les chiffres pour faire disparaître l'écart.

### Les fonctions support, dépendances du parcours

Les fonctions support couvrent les ressources humaines, la paie, les finances, les achats, les stocks, les équipements, la logistique, la maintenance, la restauration, la téléphonie, les agendas et le support informatique. Toutes ne sont pas présentes dans un même logiciel ni gérées par la même direction. Leur indisponibilité peut néanmoins empêcher une activité de soin : absence d'accès, livraison manquante, panne d'un équipement, impossibilité de joindre une équipe.

Pour chaque fonction, identifier le processus, les données de référence, l'application, les interfaces, le propriétaire et les solutions de continuité. Les données RH et les données de santé ne se mélangent pas par défaut ; l'accès aux informations de personnel suit ses propres finalités et règles. La paie ou la gestion des temps peuvent être critiques pour le maintien des effectifs, mais ne doivent pas fournir un accès indu au dossier patient.

| Fonction support | Dépendance fréquente | Question de continuité |
|---|---|---|
| Ressources humaines | Identités professionnelles, temps, affectations | Comment connaître les effectifs et habilitations autorisés ? |
| Finances et achats | Engagements, fournisseurs, budgets | Comment suivre les commandes urgentes et les contrats ? |
| Stocks et logistique | Médicaments, consommables, équipements | Quel seuil et quelle procédure de réapprovisionnement ? |
| Maintenance technique | Énergie, bâtiment, équipements | Qui peut intervenir si la supervision est indisponible ? |
| Téléphonie et collaboration | Annuaire, réseau, opérateur | Quel canal de secours est testé ? |
| Service informatique | Inventaire, tickets, changements | Comment prioriser les demandes pendant une crise ? |

Le support utilisateur fait partie du service rendu. Un point de contact commun peut faciliter les demandes, à condition de distinguer incidents de sécurité, urgence de soin, panne générale et demande ordinaire. Les tickets ne doivent contenir que les données personnelles nécessaires au diagnostic.

### Maîtriser interfaces, contrôles et clôtures

Les échanges entre applications support utilisent des identifiants, des nomenclatures et des dates effectives qui doivent rester cohérents. Une modification de structure, d'affectation ou de fournisseur doit préciser qui la publie, quand elle prend effet, comment les systèmes consommateurs sont informés et comment les rejets sont rapprochés. Le référentiel des employés n'est pas nécessairement la source d'autorité pour les professionnels de santé externes.

Les rapprochements sont périodiques et proportionnés : contrôles de complétude, d'unicité, de période, de cohérence des totaux et de traitement des corrections. Les accès aux données financières, RH et cliniques sont séparés selon les fonctions. Les exports temporaires sont protégés, limités dans le temps et supprimés selon les règles définies.

### À retenir / à faire

- Représenter la chaîne activité–codage–transmission–facturation et attribuer un responsable à chaque étape.
- Vérifier les règles de financement et de recueil pour l'activité et la période concernées.
- Traiter les rejets et écarts à la source, avec une piste d'audit et des délais.
- Inclure les fonctions support dans l'analyse de continuité et limiter les croisements de données.

**En résumé.** L'activité hospitalière dépend autant des fonctions support que des applications cliniques. Une chaîne de facturation maîtrisée repose sur des données fiables, des règles explicites et des contrôles qui n'altèrent pas la réalité des soins.
