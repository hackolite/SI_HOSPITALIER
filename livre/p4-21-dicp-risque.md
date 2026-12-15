## Disponibilité, intégrité, confidentialité, preuve : penser le risque en santé

Une infirmière ouvre le dossier d'un patient à 3 heures du matin pour vérifier une allergie avant d'administrer un antibiotique. Pour que ce geste soit sûr, quatre conditions doivent être réunies : le dossier répond (disponibilité), l'allergie notée est exacte et complète (intégrité), seules les personnes qui soignent ce patient peuvent la lire (confidentialité), et l'on saura plus tard qui a consulté et modifié quoi (preuve). Ces quatre critères, résumés en DICP, forment la grammaire commune de la sécurité de l'information. Ce chapitre les définit, montre comment exprimer un besoin de sécurité avec des échelles partagées, pose le vocabulaire du risque et les options pour le traiter, puis explique pourquoi l'hôpital hiérarchise ses besoins autrement qu'une banque ou un ministère. Il défend enfin une idée qui traverse tout le livre : on raisonne mieux en conséquences pour les patients qu'en incidents techniques.

### Quatre critères pour décrire un besoin de sécurité

Les normes de la famille ISO/IEC 27000 retiennent trois propriétés de base ; la pratique française y ajoute volontiers une quatrième, la preuve, que l'on rencontre aussi sous le nom de traçabilité (DICT). Les quatre se définissent par rapport à un usage légitime, et non dans l'absolu.

#### Disponibilité

La disponibilité est la propriété d'une information ou d'un service d'être accessible et utilisable, au moment voulu, par une personne autorisée. Elle se mesure en durée : combien de temps peut-on se passer de la prescription informatisée avant qu'un patient soit en danger ? Deux grandeurs l'outillent : la durée maximale d'interruption admissible (DMIA, souvent désignée par l'acronyme anglais RTO) et la perte de données maximale admissible (PDMA ou RPO), c'est-à-dire la quantité de saisies que l'on accepte de ressaisir après restauration. Leur traduction en architecture et en procédures relève de la continuité (voir {{ch:pca-pra}}).

#### Intégrité

L'intégrité est la propriété d'exactitude et de complétude : l'information n'a pas été altérée, ni par malveillance, ni par erreur, ni par défaut technique. À l'hôpital, l'intégrité est d'abord clinique : une dose, une unité, un résultat de kaliémie, une allergie, un rattachement de document au bon patient. Les collisions et doublons d'identité sont des atteintes à l'intégrité aussi graves qu'une modification malveillante, et bien plus fréquentes.

#### Confidentialité

La confidentialité est la propriété d'une information de n'être accessible qu'aux personnes, entités ou processus autorisés. En santé, elle prolonge le secret professionnel et le droit du patient au respect de sa vie privée : l'accès se justifie par la participation à la prise en charge, et non par la seule appartenance à l'établissement. Certaines informations appellent une protection renforcée : santé mentale, addictions, infection par le VIH, interruption volontaire de grossesse, dossiers de personnels soignés dans leur propre établissement ou de personnalités.

#### Preuve

La preuve regroupe la traçabilité (enregistrer les actions), l'imputabilité (les rattacher à une personne identifiée), l'authenticité (s'assurer de l'origine d'un document) et la non-répudiation (empêcher l'auteur de nier). Elle sert à reconstituer une prise en charge en cas de contentieux, à contrôler les accès a posteriori, à établir la date d'une prescription ou d'un certificat, et à enquêter après un incident. Elle suppose des identités nominatives : une session partagée ruine l'imputabilité de tout ce qui s'y fait (voir {{ch:iam}} et {{ch:traces-journalisation}}).

| Critère | Question posée | Événement redouté typique | Exemple hospitalier |
|---|---|---|---|
| Disponibilité | Puis-je y accéder quand j'en ai besoin ? | Interruption, lenteur, perte de données récentes | Plateau d'imagerie sans accès aux examens antérieurs |
| Intégrité | Puis-je me fier à ce que je lis ? | Altération, erreur, mauvais rattachement | Résultat de laboratoire affecté au mauvais patient |
| Confidentialité | Qui d'autre peut le lire ? | Divulgation, consultation injustifiée, fuite | Consultation du dossier d'un collègue hospitalisé |
| Preuve | Saura-t-on qui a fait quoi, quand ? | Trace absente, falsifiable ou non imputable | Prescription saisie sous la session d'un autre médecin |

### Exprimer les besoins : échelles partagées et héritage

Dire qu'une application est « critique » ne permet ni de dimensionner une architecture ni d'arbitrer un budget. Il faut une échelle par critère, commune à tout l'établissement, dont chaque niveau est décrit en termes compréhensibles par les métiers. Quatre niveaux suffisent ; au-delà, les évaluations se dispersent sans gagner en précision.

| Niveau | Disponibilité (interruption tolérable) | Intégrité | Confidentialité | Preuve |
|---|---|---|---|---|
| 1 — faible | Plus de 72 heures | Erreurs tolérées, corrigées à l'occasion | Information publique ou interne non sensible | Aucune trace exigée |
| 2 — modéré | De 24 à 72 heures | Erreurs détectables et corrigibles sans dommage | Réservée aux personnels de l'établissement | Traces techniques conservées |
| 3 — fort | De 4 à 24 heures | Altération pouvant nuire à un patient | Données de santé, réservées à l'équipe de soins | Traces nominatives, revue périodique |
| 4 — très fort | Moins de 4 heures | Altération pouvant entraîner un dommage grave | Données sensibles à accès restreint et contrôlé | Preuve opposable, horodatée et protégée |

Les seuils de ce tableau sont un exemple : chaque établissement les fixe, et une maternité ou un service d'urgence placera la barre du niveau 4 bien plus bas. Pour donner un ordre de grandeur, un service disponible à 99 % sur un an peut être indisponible environ 87 heures ; à 99,9 %, un peu moins de 9 heures ; à 99,99 %, moins d'une heure. Promettre un niveau 4 à une application dont l'infrastructure ne garantit que 99 % est une incohérence que l'expression des besoins doit révéler.

Les besoins s'expriment sur les processus et les informations, que la méthode EBIOS Risk Manager appelle valeurs métier : « prescrire et administrer les médicaments », « suivre les mesures de soins sans consentement ». Ils ne s'expriment pas sur les serveurs. Les composants qui portent ces valeurs, les biens supports, héritent ensuite du besoin le plus élevé des valeurs qu'ils servent : un serveur de base de données partagé par la pharmacie et la restauration prend le niveau de la pharmacie. Ce principe du maximum a deux corollaires. La mutualisation élève les besoins : regrouper des applications sur une même plateforme améliore souvent l'exploitation, mais concentre l'exigence. L'agrégation aussi : une liste de mille patients avec leurs diagnostics est plus sensible que chaque dossier pris isolément.

```yaml
fiche_de_besoins:
  valeur_metier: Prescription et administration des médicaments
  responsable: Président de la COMEDIMS, avec le pharmacien gérant
  disponibilite:
    niveau: 4
    dmia: 2 heures avant passage en mode dégradé papier
    pdma: 15 minutes de saisies
  integrite:
    niveau: 4
    justification: Une dose ou une allergie altérée peut causer un dommage grave
  confidentialite:
    niveau: 3
  preuve:
    niveau: 4
    justification: Prescription et administration doivent être imputables et datées
  biens_supports: [DPI, serveur de base de données, postes des unités, réseau]
  date_de_revue: 2026-06
```

La fiche se remplit en atelier avec les responsables du processus, pas par l'équipe informatique seule : c'est la condition pour qu'elle soit crue et qu'elle tienne au moment d'arbitrer. Elle alimente la cartographie applicative (voir {{ch:cartographie-applicative}}) et l'appréciation des risques.

> **ASTUCE** — Demandez « que se passe-t-il pour le patient si ce service s'arrête une heure, une journée, une semaine ? » plutôt que « quel est votre besoin de disponibilité ? » ; la seconde question obtient presque toujours la réponse « maximal ».

### Le vocabulaire du risque

Le mot risque désigne dans la langue courante aussi bien une menace qu'une probabilité ou un dommage. La norme ISO 31000 le définit comme l'effet de l'incertitude sur les objectifs ; la sécurité de l'information le décline en un scénario par lequel une source de menace exploite une vulnérabilité pour porter atteinte à un critère DICP d'une valeur métier. Un vocabulaire stable évite des comités où chacun parle d'autre chose.

| Terme | Définition | Exemple hospitalier |
|---|---|---|
| Valeur métier (actif primordial) | Processus ou information à protéger | Suivi des soins sans consentement |
| Bien support (actif support) | Composant qui porte la valeur métier | Serveur de fichiers, poste, réseau, prestataire |
| Source de risque | Personne, groupe ou phénomène à l'origine du risque | Groupe criminel, salarié négligent, inondation |
| Menace | Cause potentielle d'un incident | Rançongiciel, vol de portable, erreur de paramétrage |
| Vulnérabilité | Faiblesse exploitable d'un bien support | Logiciel sans correctif, compte partagé |
| Événement redouté | Atteinte à un critère d'une valeur métier | Indisponibilité du DPI pendant 48 heures |
| Impact et gravité | Conséquences de l'événement et leur ampleur sur une échelle | Perte de chance pour des patients |
| Vraisemblance | Possibilité que le scénario se réalise | Attaque déjà observée dans le secteur |

On combine classiquement gravité et vraisemblance pour obtenir un niveau de risque, souvent sur une matrice quatre par quatre. Cette multiplication est une convention de tri, pas une mesure : elle ne dit rien de l'incertitude sur les estimations, et deux risques au même score peuvent appeler des réponses très différentes. Un risque de gravité 4 et de vraisemblance 1 ne vaut pas un risque de gravité 2 et de vraisemblance 2. On distingue enfin le risque brut, avant mesures, et le risque résiduel, celui qui subsiste une fois les mesures appliquées et qu'il faut accepter explicitement.

La norme ISO/IEC 27005, dans sa version de 2022, admet deux approches. L'approche par les actifs part de l'inventaire des biens supports et de leurs vulnérabilités ; elle est exhaustive mais produit vite des centaines de lignes. L'approche par les événements part des scénarios redoutés et des sources de risque ; elle parle davantage aux directions et colle à la méthode EBIOS Risk Manager publiée par l'ANSSI, qui raisonne en sources de risque, objectifs visés, scénarios stratégiques puis opérationnels. La conduite d'une appréciation complète est détaillée plus loin (voir {{ch:appreciation-risques}}) ; ce chapitre n'en pose que la grammaire.

### Traiter un risque : quatre options et un propriétaire

Une fois un risque apprécié, quatre options de traitement existent. Elles se combinent souvent pour un même risque.

| Option | Principe | Exemple hospitalier | Limite |
|---|---|---|---|
| Réduire | Mesures qui baissent la vraisemblance ou la gravité | Authentification multifacteur, sauvegardes hors ligne, mode dégradé | Coût, et nouveaux risques induits par la mesure |
| Partager ou transférer | Confier une partie du risque à un tiers | Assurance cyber, hébergeur certifié HDS, clauses contractuelles | La responsabilité envers les patients reste à l'établissement |
| Éviter | Renoncer à l'activité ou la modifier | Ne pas exposer un serveur sur internet, abandonner une application obsolète | Peut priver d'un service utile |
| Accepter | Maintenir le risque en connaissance de cause | Tolérer un DM non corrigeable mais isolé | Exige une décision formelle, datée, revue |

Chaque risque a un propriétaire : la personne qui en porte les conséquences et dispose de l'autorité pour décider. C'est le plus souvent un responsable de processus ou un membre de la direction, rarement le RSSI, dont le rôle est d'éclairer et de suivre. L'acceptation d'un risque résiduel est un acte de direction, consigné, motivé et assorti d'une date de revue. Pour un système exposé, cette acceptation prend la forme d'une homologation : une autorité désignée atteste qu'elle connaît les risques résiduels et les accepte. Le référentiel général de sécurité (RGS) l'impose aux systèmes par lesquels les autorités administratives, dont les établissements publics de santé, échangent avec les usagers et entre elles ; même hors obligation, la démarche structure utilement les mises en service.

Le transfert mérite une prudence particulière. Une assurance couvre une partie des pertes financières, des frais d'expertise ou de notification ; elle ne rend ni les jours de soins perturbés, ni la confiance des patients, ni la responsabilité de l'établissement. Les polices comportent des exclusions et des conditions, et la loi encadre désormais l'indemnisation des pertes liées aux cyberattaques, notamment en la subordonnant au dépôt d'une plainte au plus tard 72 heures après la connaissance de l'attaque (code des assurances, depuis la loi d'orientation du ministère de l'Intérieur de 2023). De même, confier un hébergement à un prestataire certifié transfère des tâches et une partie de la responsabilité contractuelle, pas la responsabilité de responsable de traitement (voir {{ch:cadre-juridique}}).

> **NOTE** — L'appétence au risque, c'est-à-dire le niveau de risque qu'une direction accepte de prendre pour atteindre ses objectifs, se formule à l'avance : « aucun risque de gravité 4 n'est accepté sans plan de réduction financé » est une règle simple qui évite de renégocier chaque arbitrage.

### Hiérarchies de besoins : chaque secteur a sa priorité

Aucune organisation ne peut porter tous ses critères au niveau maximal : les mesures coûtent, et certaines se contredisent. Chaque secteur hiérarchise donc ses besoins selon ce qu'il redoute le plus.

| Secteur | Critère dominant | Raison | Conséquence sur les mesures |
|---|---|---|---|
| Défense, renseignement | Confidentialité | La divulgation est irréversible et peut coûter des vies | Classification, cloisonnement strict, besoin d'en connaître |
| Banque, assurance | Intégrité et preuve | Une écriture fausse ou contestée détruit la confiance | Contrôles croisés, journaux opposables, séparation des tâches |
| Industrie, énergie | Disponibilité et sûreté | L'arrêt ou le dérèglement d'un procédé met en danger | Redondance, mises à jour planifiées, systèmes isolés |
| Commerce en ligne | Disponibilité | Chaque minute d'arrêt est une vente perdue | Répartition de charge, reprise automatique |

Le contraste entre informatique de gestion et informatique industrielle est instructif. Dans un bureau, on applique un correctif de sécurité dès que possible quitte à redémarrer ; dans une usine, redémarrer un automate peut arrêter une ligne ou provoquer un accident, et l'on accepte une vulnérabilité connue en la compensant par l'isolement. L'hôpital vit les deux logiques à la fois : un pousse-seringue connecté ou un système d'imagerie relèvent de la seconde, la bureautique et la messagerie de la première (voir {{ch:infrastructures-dm}}).

### À l'hôpital : la sécurité du patient d'abord

En santé, la hiérarchie découle de la finalité de l'établissement : soigner sans nuire. On peut l'énoncer ainsi, du plus prioritaire au moins prioritaire en situation de tension.

1. La sécurité du patient : aucun choix technique ne doit l'exposer à un dommage évitable.
2. La continuité des soins, qui accepte des modes dégradés pourvu qu'ils soient préparés.
3. L'intégrité des données cliniques, sur lesquelles reposent diagnostics et traitements.
4. La confidentialité, droit du patient et obligation pénalement sanctionnée.
5. La preuve, qui permet de rendre compte, de contrôler et de se défendre.
6. La conformité, qui découle des cinq précédentes plus qu'elle ne s'y ajoute.

Deux nuances évitent les contresens. La première : l'intégrité vient après la continuité parce qu'on arbitre rarement entre elles, mais une altération silencieuse d'une donnée clinique remonte aussitôt au premier rang. Une panne se voit et déclenche des procédures connues ; une donnée fausse est utilisée en confiance. Mieux vaut un dossier indisponible qu'un dossier qui affiche le mauvais groupe sanguin. La seconde : placer la confidentialité après la continuité ne signifie pas qu'elle pèse peu, mais qu'en cas de conflit immédiat avec un soin urgent, l'accès l'emporte, sous condition de mesures compensatoires. Le patient qui arrive inconscient aux urgences doit être soigné même si son dossier est réservé à un autre service ; on trace l'accès et on le contrôle ensuite.

#### Arbitrages concrets

| Situation | Tension | Arbitrage courant | Mesure compensatoire |
|---|---|---|---|
| Urgence vitale, dossier hors périmètre de l'équipe | Confidentialité contre disponibilité | Accès par « bris de glace » avec motif | Trace renforcée, revue systématique a posteriori |
| Postes partagés au bloc et aux urgences | Preuve contre rapidité d'accès | Session nominative rapide par badge | Verrouillage court, réouverture en quelques secondes |
| Correctif urgent sur un dispositif médical | Intégrité du système contre disponibilité et qualification | Attendre la validation du fabricant | Segmentation réseau, surveillance des flux |
| Attaque en cours | Disponibilité contre intégrité et confidentialité | Isoler le réseau d'internet | Mode dégradé papier, décision tracée en cellule de crise |
| Photos de plaies par messagerie grand public | Praticité contre confidentialité | Offrir une messagerie sécurisée de santé | Formation, retrait des photos des téléphones personnels |

Chaque ligne de ce tableau illustre une règle : on n'interdit pas un usage nécessaire au soin sans proposer une solution praticable, sinon on obtient un contournement invisible. La sécurité qui ralentit le soin est contournée, et la sécurité contournée ne protège plus rien.

> **ATTENTION** — Le bris de glace sans revue a posteriori devient une porte ouverte : si personne ne lit jamais les accès d'urgence, il suffit de cocher la case pour consulter n'importe quel dossier.

### Raisonner en conséquences plutôt qu'en incidents

« Le serveur de fichiers est chiffré » est un incident ; « les infirmiers de secteur ne savent plus quels patients visiter aujourd'hui » est une conséquence. Les directions décident sur les conséquences, et les soignants les vivent. Un même incident technique peut être anodin ou grave selon ce qu'il porte, le moment où il survient et sa durée. Une panne de messagerie un dimanche matin n'a pas la gravité d'une panne du serveur de résultats un lundi en pleine épidémie hivernale.

La gravité croît de façon non linéaire avec la durée. Pendant les premières heures, les procédures dégradées tiennent : les équipes connaissent le papier, les stocks d'imprimés suffisent. Au troisième jour, la fatigue s'installe, les retranscriptions multiplient les erreurs, les résultats de biologie arrivent par téléphone et se perdent. Après une ou deux semaines, l'établissement ne facture plus, peine à payer ses fournisseurs, et la reprise elle-même demande des semaines de ressaisie et de contrôle. Les attaques par rançongiciel subies par plusieurs hôpitaux français ces dernières années ont montré cette dynamique : l'impact principal n'a pas été la donnée perdue, mais la désorganisation durable des soins.

Pour rendre ces conséquences comparables, l'établissement adopte une échelle de gravité unique, utilisée par la sécurité, la qualité et la gestion des risques. Elle décrit chaque niveau selon plusieurs dimensions ; le niveau retenu est le plus élevé atteint par l'une d'elles.

| Niveau | Patients | Continuité des soins | Données et droits | Établissement |
|---|---|---|---|---|
| 1 — mineur | Aucune conséquence clinique | Gêne, contournement de moins d'une heure | Consultation interne injustifiée isolée | Aucun impact externe |
| 2 — significatif | Retard de soin sans perte de chance | Mode dégradé de quelques heures dans un service | Divulgation limitée à quelques patients | Notification à la CNIL possible |
| 3 — grave | Perte de chance pour quelques patients | Mode dégradé de plusieurs jours, déprogrammations | Divulgation massive ou de données sensibles | Médiatisation, plaintes, surcoûts importants |
| 4 — critique | Atteinte grave ou décès possible | Arrêt prolongé, plan blanc, transferts de patients | Publication de données de tout l'établissement | Mise en cause de la direction, pertes de plusieurs millions d'euros |

Cette échelle rapproche deux mondes qui se parlent peu. Les gestionnaires de risques connaissent les événements indésirables graves et l'analyse des causes ; les équipes de sécurité connaissent les vulnérabilités et les attaques. Le diagramme en nœud papillon les réunit : à gauche les causes et les barrières de prévention (correctifs, authentification, filtrage), au centre l'événement redouté, à droite les conséquences et les barrières de protection (sauvegardes, mode dégradé, cellule de crise). Investir uniquement à gauche, c'est parier que l'événement n'arrivera jamais ; or une attaque déterminée finit souvent par passer, et ce sont les barrières de droite qui décident alors de la gravité (voir {{ch:incidents-crise}}).

### Cas fictif : le serveur de fichiers des CMP

**Scénario fictif — Mangot-Vulcin.** Un lundi à 6 heures, l'équipe informatique de l'établissement public de santé mentale découvre qu'un serveur de fichiers partagé a été chiffré pendant la nuit. Classé « bureautique, besoin modéré » dans la cartographie, il n'était sauvegardé qu'une fois par semaine. L'analyse menée avec les cadres de santé révèle ce qu'il portait réellement :

- Les plannings des visites à domicile des trois centres médico-psychologiques, tenus dans des tableurs, dont les tournées d'injections de traitements retard.
- Les listes de suivi des patients en soins sans consentement, avec les échéances des certificats médicaux et des audiences devant le juge.
- Des courriers en cours de rédaction et des comptes rendus de réunions de synthèse nominatifs.

Raisonnée en critères, la situation change de nature. Disponibilité : sans planning, des injections risquent d'être manquées, avec un risque de rechute et de rupture de suivi, soit un niveau 3 pour les patients. Intégrité : la restauration de la sauvegarde de la semaine précédente rend des échéances fausses sans qu'on sache lesquelles ; une procédure de soins sans consentement irrégulière peut conduire à une mainlevée de la mesure. Confidentialité : les attaquants ont pu copier les listes avant le chiffrement, et la divulgation de l'identité de patients hospitalisés sous contrainte serait de niveau 3 ou 4. Preuve : le partage n'enregistrait aucun accès, de sorte qu'il est impossible de borner la fuite, et la notification à la CNIL comme l'information des patients doivent retenir l'hypothèse la plus défavorable.

La cellule de crise fait reconstituer les plannings à partir du DPI et des agendas papier des infirmiers, contrôle une à une les échéances avec les secrétariats et le bureau des admissions, et notifie la violation. La leçon porte sur l'expression des besoins : le serveur n'avait pas hérité des besoins des processus qu'il servait, parce que ces processus s'étaient installés hors du SI officiel. L'établissement intègre ensuite les tableurs de suivi des soins sans consentement à une application tracée, porte le serveur résiduel au niveau 3 et revoit chaque année, avec les cadres, la liste des fichiers partagés qui portent des données de patients.

### Erreurs fréquentes et liste de contrôle

- **Le besoin exprimé sur l'infrastructure** — Évaluer les serveurs plutôt que les processus, et laisser ainsi des données critiques sur des biens supports jugés secondaires.
- **Le « tout critique »** — Accepter que chaque métier déclare le niveau maximal, ce qui interdit tout arbitrage.
- **La matrice prise pour une mesure** — Traiter le produit gravité × vraisemblance comme un chiffre exact et trier au dixième près.
- **Le RSSI propriétaire des risques** — Faire porter les décisions d'acceptation par celui qui n'a ni l'autorité ni les moyens de les assumer.
- **La confidentialité seule** — Réduire la sécurité en santé au secret, en oubliant que l'intégrité et la disponibilité touchent directement le patient.
- **L'interdiction sans alternative** — Bloquer un usage nécessaire au soin et provoquer un contournement invisible.

Avant de valider la fiche de besoins d'un processus :

- [ ] Le processus et son responsable sont nommés, et la fiche a été remplie avec lui.
- [ ] Chaque critère est coté sur l'échelle de l'établissement, avec une justification en conséquences pour les patients.
- [ ] La DMIA et la PDMA sont chiffrées et confrontées à ce que l'infrastructure garantit.
- [ ] Les biens supports, y compris les fichiers partagés et les prestataires, sont listés et ont hérité du niveau.
- [ ] Le mode dégradé correspondant existe, est écrit et a été exercé.
- [ ] Les risques résiduels sont acceptés par écrit par leur propriétaire, avec une date de revue.

### En résumé

- Disponibilité, intégrité, confidentialité et preuve décrivent tout besoin de sécurité ; chacune se définit par rapport à un usage légitime.
- Les besoins se cotent sur des échelles communes à l'établissement, à partir des processus, et les biens supports héritent du niveau le plus élevé.
- Le vocabulaire du risque distingue valeurs métier, biens supports, sources de risque, vulnérabilités, événements redoutés, gravité et vraisemblance.
- Un risque se réduit, se partage, s'évite ou s'accepte ; son propriétaire décide et l'acceptation du risque résiduel est un acte de direction tracé.
- Une assurance ou un hébergeur transfèrent une partie des pertes et des tâches, jamais la responsabilité envers les patients.
- Chaque secteur hiérarchise ses besoins ; à l'hôpital, la sécurité du patient vient d'abord, puis la continuité des soins, l'intégrité des données cliniques, la confidentialité, la preuve et la conformité.
- La confidentialité cède devant l'urgence vitale seulement avec des mesures compensatoires : trace et contrôle a posteriori.
- On raisonne en conséquences pour les patients, sur une échelle de gravité partagée avec la gestion des risques, et non en incidents techniques.
