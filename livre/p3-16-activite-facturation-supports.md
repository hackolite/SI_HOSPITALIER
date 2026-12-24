## Activité, facturation et fonctions support

Le système d'information (SI) d'un hôpital ne se limite pas au dossier de soins. Il relie l'activité réalisée, sa description codée, son financement, la facture et les ressources qui rendent le service possible : agents à payer, produits à commander, équipements à entretenir, bâtiments à alimenter. Ces chaînes reposent sur la gestion administrative du patient (GAP) et sur des applications de gestion, parfois réunies dans un progiciel de gestion intégré (PGI, en anglais *enterprise resource planning*, ERP). Le chapitre suit d'abord la chaîne économique — admission, description de l'activité par le programme de médicalisation des systèmes d'information (PMSI), financement, facturation, recouvrement, rapprochements —, puis les fonctions support, leurs référentiels communs, leur continuité et les contrôles qui tiennent l'ensemble. Fil conducteur : ne confondre ni l'activité avec son codage, ni la recette avec la qualité des soins.

### Du soin à la recette : une chaîne de production de données

Une prise en charge produit des événements : admission, mouvements, consultations, actes, prescriptions, sortie. Saisis dans la GAP, le dossier patient informatisé (DPI) et les applications médico-techniques, ils alimentent facturation, recueils d'activité, pilotage et déclarations obligatoires. Le chapitre décrit surtout l'établissement public de santé ; les règles de financement et de facturation, révisées presque chaque année, se vérifient pour l'exercice concerné.

```text
Événement de prise en charge (admission, acte, mouvement, sortie)
  -> saisie et validation dans les outils métier
  -> rapprochement identité / venue / activité
  -> codage et contrôle médical
  -> transmission réglementaire ou préparation de la facture
  -> rejets, corrections et rapprochements
  -> recouvrement, clôture et analyse des écarts
```

Le département d'information médicale (DIM) organise la qualité du codage et des transmissions ; les équipes cliniques et administratives répondent des informations qu'elles produisent ; la direction des finances porte la facturation et, avec le comptable public, le recouvrement ; la direction des systèmes d'information (DSI) exploite les flux. « Transmis » ne veut pas dire « accepté » : chaque rejet a un propriétaire, une échéance et un mécanisme de correction, et la chaîne conserve la version de règle appliquée, les contrôles réalisés et les preuves de rapprochement.

| Étape | Responsable principal à identifier | Contrôle utile |
|---|---|---|
| Événement clinique ou administratif | Équipe réalisant l'activité | Exhaustivité, identité et date |
| Venue et mouvements | Bureau des admissions, unités de soins | Saisie à l'heure réelle, venues complètes |
| Codage | DIM et professionnels selon les données | Cohérence avec les règles applicables |
| Constitution et transmission des flux | Équipe métier et DSI | Totaux, doublons, accusés de réception, rejets |
| Facturation ou valorisation | Finances et bureau concerné | Rapprochement avec les pièces sources |
| Recouvrement | Comptable public, finances | Rejets, relances, restes à recouvrer |
| Clôture et pilotage | Direction financière, DIM, métiers | Écarts documentés et corrigés à la source |

Corollaire : une admission mal créée, un mouvement saisi en retard ou une unité mal paramétrée produisent, des semaines plus tard, un séjour non valorisé ou une facture rejetée ; corriger le fichier transmis ou la facture fait disparaître le symptôme, pas la cause.

### La gestion administrative du patient, point de départ

La GAP, souvent appelée gestion administrative du malade (GAM), ouvre la chaîne économique. L'identification des patients, l'identité nationale de santé (INS), l'identitovigilance, la saisie des mouvements et la gestion des lits relèvent du {{ch:identite-admissions}} ; on s'attache ici à ce que la GAP apporte à la valorisation et à la facture.

#### La venue, unité de compte de la chaîne

Chaque contact avec l'établissement donne lieu à une venue (ou séjour, ou dossier administratif) rattachée à l'identité du patient. Sa nature commande la suite : hospitalisation complète ou partielle, séances (dialyse, chimiothérapie, radiothérapie), consultation ou acte externe, passage aux urgences, hospitalisation à domicile, prise en charge ambulatoire en psychiatrie. Une séance ouverte comme consultation externe fausse le recueil, le tarif et la part due par le patient.

La venue est localisée dans la structure de l'établissement : l'unité fonctionnelle (UF), maille de gestion, porte lits, recettes, consommations et effectifs ; l'unité médicale (UM), maille du recueil PMSI, peut regrouper plusieurs UF. Leur correspondance, tenue par la direction des finances et le DIM, est un référentiel à part entière : un changement non propagé suffit à bloquer la valorisation d'un service.

Les mouvements — admission, mutation, transfert, sortie — découpent le séjour. En médecine, chirurgie et obstétrique (MCO), chaque passage dans une UM produit un résumé, les journées passées dans une unité de réanimation ou de soins intensifs reconnue conditionnent des suppléments, et la date de sortie fixe les journées facturables et le forfait journalier. Un mouvement saisi en fin de poste plutôt qu'à l'heure réelle se retrouve donc dans la valorisation.

#### Couverture sociale et pièces administratives

La part de chaque payeur dépend de la couverture du patient à la date des soins : régime d'assurance maladie obligatoire (AMO), exonérations du ticket modérateur, complémentaire santé solidaire, aide médicale de l'État, assurance maladie complémentaire (AMC). Des téléservices de l'Assurance maladie permettent de consulter les droits depuis la GAP. Le résultat, conservé avec la venue, aide à justifier la facture en cas de contestation. Si les droits ne sont pas établis, le bureau des admissions examine les justificatifs, les accords de prise en charge et les aides mobilisables, au besoin avec le service social. Ces vérifications ne doivent pas retarder les soins urgents.

Les pièces — attestation de droits, accord de la complémentaire, engagement de payer une chambre particulière, déclaration d'accident causé par un tiers, qui ouvre le recours de l'Assurance maladie — sont rattachées à la venue, non au dossier médical, et le commentaire libre de la GAP ne devient pas un dossier clinique parallèle.

#### Le bureau des admissions

Le bureau des admissions crée ou complète les venues, contrôle les droits, recueille les pièces, encaisse provisions et sommes dues dans le cadre d'une régie de recettes contrôlée par le comptable public, et traite les premières anomalies de facturation. Les admissions de nuit et de week-end sont complétées le premier jour ouvré ; la part de venues incomplètes à J+1 mesure la qualité de ces reprises. Ses agents ont des droits sur l'identité et la venue, pas sur le contenu clinique.

### Décrire l'activité : le PMSI et les nomenclatures

Le PMSI décrit l'activité des établissements de santé par des résumés standardisés, codés selon des nomenclatures nationales et transmis à l'Agence technique de l'information sur l'hospitalisation (ATIH). Il couvre quatre champs : MCO, soins médicaux et de réadaptation (SMR), hospitalisation à domicile (HAD) et psychiatrie, avec le recueil d'informations médicalisé en psychiatrie (RIM-P). Ses données servent au financement, à la planification et aux études ; leur usage pour le pilotage relève du {{ch:donnees-pilotage}}.

#### En MCO, du résumé d'unité médicale au groupe homogène de séjours

Le recueil part du résumé d'unité médicale (RUM), produit pour chaque passage dans une UM. Outre des données administratives (âge, sexe, code postal, dates et modes d'entrée et de sortie), il porte le diagnostic principal (DP), problème de santé qui a motivé l'admission dans l'unité, déterminé à sa sortie ; le diagnostic relié (DR), qui précise le DP lorsque celui-ci ne suffit pas — pour une séance de chimiothérapie, le DP décrit la séance, le DR le cancer traité ; les diagnostics associés significatifs (DAS), qui ont pesé sur la prise en charge. Les diagnostics sont codés selon la dixième révision de la Classification internationale des maladies (CIM-10) à usage PMSI, les actes techniques selon la Classification commune des actes médicaux (CCAM). Consultations et nombre d'actes cliniques ou paramédicaux relèvent de la nomenclature générale des actes professionnels (NGAP), surtout en activité externe.

Les RUM d'un séjour forment le résumé de sortie standardisé (RSS). La fonction de groupage de l'ATIH le classe dans un groupe homogène de malades (GHM). Selon les cas, le classement tient compte de la catégorie majeure de diagnostic (CMD), des actes, des complications et comorbidités, de l'âge et de la durée du séjour. À chaque GHM correspondent un ou plusieurs groupes homogènes de séjours (GHS), qui portent le tarif. Le classement décrit le séjour ; le choix du GHS et les règles tarifaires permettent de le valoriser.

Pour la transmission, l'établissement produit à partir du RSS un résumé de sortie anonyme (RSA), selon la terminologie du PMSI. Un identifiant de chaînage permet de relier les séjours d'un même patient sans transmettre son nom. Malgré l'intitulé du RSA, cette opération ne suffit pas à garantir l'anonymat au sens du RGPD : les données chaînables restent à protéger (voir {{ch:donnees-pilotage}}). L'établissement transmet ses fichiers sur e-PMSI, la plateforme de l'ATIH, puis suit leur validation avec l'agence régionale de santé (ARS).

```text
RUM : un par passage en unité médicale (DP, DR, DAS, actes CCAM)
  -> RSS : ensemble des RUM du séjour
       |-> Classement : GHM -> GHS applicable -> valorisation
       |-> Transmission : RSA et fichiers associés -> e-PMSI
```

**Scénario fictif.** Un patient passe de médecine à la chirurgie du même établissement, puis revient en médecine sans être sorti de l'hôpital. La GAP enregistre deux mutations internes. Le DIM attend trois RUM, réunis dans un seul RSS : trois passages ne signifient pas trois séjours à facturer. Si la première mutation a été saisie comme une sortie, il faut corriger le mouvement à la source puis refaire les contrôles, et non simplement supprimer la seconde facture.

#### Les autres champs du PMSI

En SMR, un résumé hebdomadaire standardisé (RHS) décrit morbidité, dépendance et actes. Le DIM vérifie dans le guide de la campagne la nomenclature de rééducation applicable et ses évolutions par rapport au catalogue spécifique des actes de rééducation et de réadaptation (CSARR). En HAD, le séjour est découpé en séquences décrites par un mode de prise en charge principal, des modes associés et la dépendance du patient. En psychiatrie, le RIM-P combine des résumés par séquence (RPS) pour l'hospitalisation à temps complet ou partiel et des résumés d'activité ambulatoire (RAA) précisant la nature des actes, les intervenants et le lieu, par exemple un centre médico-psychologique (CMP) ou le domicile. Pour mesurer la file active, on compte les patients distincts vus au cours de la période, pas le nombre de contacts.

> **NOTE** — En HAD, le sigle GHT désigne le groupe homogène de tarifs, qui valorise les séquences, et non le groupement hospitalier de territoire : un glossaire partagé entre DIM, finances et DSI évite bien des contresens.

#### Transmettre, valider, contrôler

L'ATIH publie les nomenclatures à usage PMSI, les guides méthodologiques, la fonction groupage et des outils de contrôle, et administre e-PMSI. En MCO, les données sont transmises chaque mois de façon cumulative : chaque envoi reprend l'année depuis janvier et remplace le précédent, ce qui permet d'ajouter ou de corriger un séjour. Périodicités et calendriers diffèrent selon les champs et se vérifient chaque année ; l'exercice clos, corriger devient difficile.

L'Assurance maladie contrôle a posteriori le codage et la facturation, selon un programme régional arrêté avec l'ARS. Ces contrôles, dits « contrôles T2A » en référence à la tarification à l'activité (T2A), s'appuient sur le dossier patient, qui doit justifier chaque diagnostic et acte codés, et peuvent aboutir à la récupération d'indus et à des sanctions financières (modalités à vérifier). La meilleure préparation reste un dossier complet et un codage documenté au fil de l'eau.

#### Organiser le codage

Trois organisations coexistent, souvent dans un même établissement selon les spécialités.

| Organisation | Principe | Atouts | Risques |
|---|---|---|---|
| Décentralisée | Les médecins codent leurs séjours ; le DIM forme et contrôle | Proximité clinique, responsabilisation | Hétérogénéité, retards, codage minimal |
| Centralisée | Des techniciens de l'information médicale (TIM) codent à partir du dossier, sous la responsabilité du médecin DIM | Homogénéité, maîtrise des règles, délais tenus | Dépendance au contenu du dossier, éloignement des équipes |
| Mixte | Les médecins saisissent diagnostics et actes ; les TIM complètent et vérifient | Connaissance clinique et maîtrise des règles | Partage des responsabilités à écrire |

Quelle que soit l'organisation, le codage ne vaut que ce que vaut le dossier : sans compte rendu opératoire ni lettre de liaison, on ne code pas juste. Les actes du bloc, de l'imagerie ou de l'endoscopie remontent idéalement des applications médico-techniques, ce qui suppose des catalogues d'actes à jour et des interfaces supervisées (voir {{ch:plateaux-techniques-urgences}}). Le DIM suit l'exhaustivité — part des séjours sortis dont le résumé est codé et groupé —, les délais et les séjours en erreur. Des aides au codage fondées sur l'analyse automatique des documents se diffusent : elles proposent, le codeur décide (voir {{ch:ia-innovation}}).

L'Organisation mondiale de la santé (OMS) a adopté en 2019 la onzième révision (CIM-11), en vigueur au plan international depuis 2022. Son usage pour le PMSI suppose une adaptation française, de nouveaux algorithmes de groupage et la formation des codeurs, selon un calendrier non arrêté à la date de rédaction (à vérifier) ; les entrepôts de données devront alors faire coexister deux classifications.

### Valoriser et financer

La tarification à l'activité (T2A), introduite à partir de 2004, finance une partie de l'activité MCO selon le volume et la nature des séjours décrits par le PMSI. Pour valoriser un séjour, le logiciel retient le tarif du GHS applicable au secteur et à la date des soins. Il tient compte, selon les règles de la campagne, d'un coefficient géographique dans certains territoires, de bornes de durée et de suppléments soumis à conditions, notamment pour les soins critiques. Certains médicaments onéreux et dispositifs médicaux implantables, inscrits sur des listes nationales, peuvent être pris en charge « en sus » et déclarés dans des fichiers complémentaires. Les actes et consultations externes (ACE) sont valorisés selon la CCAM, la NGAP et des forfaits.

Une partie du financement ne dépend pas, ou pas seulement, du nombre de séjours. On retrouve dans les historiques les dotations pour missions d'intérêt général et d'aide à la contractualisation (MIGAC), dont les missions d'enseignement, de recherche, de référence et d'innovation (MERRI). Le fonds d'intervention régional (FIR), géré par l'ARS, soutient notamment la prévention et la transformation de l'offre. L'incitation financière à l'amélioration de la qualité (IFAQ) s'appuie sur des indicateurs nationaux. Les réformes des urgences, de la psychiatrie et des SMR ont introduit des financements mixtes. En psychiatrie, le pilotage suit notamment la population desservie, la file active et la qualité du recueil. Pour comparer deux exercices, on rapproche les périmètres des dotations et les règles de campagne avant d'interpréter une variation de recettes.

| Mode de financement | Ce qui le déclenche | Données SI mobilisées | Responsable |
|---|---|---|---|
| GHS (MCO) | Séjour sorti, groupé, transmis | Mouvements, diagnostics, actes, RSS et RSA | DIM, finances |
| Suppléments journaliers | Journées dans une unité reconnue, critères remplis | Mouvements, type d'autorisation de l'UM, actes, scores de gravité | DIM, chef de service |
| Liste en sus | Administration ou pose d'un produit inscrit | Dispensations nominatives, traçabilité des implants | Pharmacie, DIM |
| ACE et forfaits externes | Consultation, acte externe, passage aux urgences | Agendas, actes CCAM et NGAP, droits | Finances, services |
| Dotation de psychiatrie | Population desservie, file active, qualité du recueil | RPS, RAA, structure | DIM, direction générale |
| MIGAC, dont MERRI ; FIR | Mission reconnue, action contractualisée avec l'ARS | Déclarations, publications, essais, indicateurs du contrat | Direction générale, recherche |
| IFAQ | Résultats d'indicateurs nationaux | Dossier patient, recueils qualité | Direction qualité, DIM |

La valorisation résulte d'une chaîne de production de données ; elle ne mesure pas la qualité des soins. Un séjour bien soigné mais mal décrit rapporte moins qu'il ne devrait ; un séjour décrit au-delà de ce que justifie le dossier rapporte davantage, jusqu'au contrôle. Le sous-codage prive l'établissement de recettes et fausse ses statistiques ; le surcodage expose aux indus et aux sanctions, et dégrade les bases nationales qui servent à calculer les tarifs. Le DIM garantit un codage exact, exhaustif et justifié ; la direction des finances anticipe les recettes et explique les écarts. Aucun des deux ne demande à un médecin de modifier un diagnostic pour une raison financière.

> **ATTENTION** — Fixer à une équipe de codage un objectif de recettes, ou de part des niveaux de sévérité élevés, crée une incitation au surcodage. Les objectifs portent sur l'exhaustivité, les délais et la conformité aux règles ; l'évolution des niveaux de sévérité s'analyse, elle ne se commande pas.

### Facturer et recouvrer

Le circuit dépend du payeur et du statut de l'établissement. Dans les établissements publics, les séjours n'ont longtemps pas été facturés un à un à l'Assurance maladie : la part obligatoire est valorisée à partir des données PMSI validées et versée par une caisse pivot, les parts du patient et de sa complémentaire étant facturées individuellement. Le programme de facturation individuelle des établissements de santé (FIDES), appliqué d'abord aux ACE, doit s'étendre aux séjours selon un calendrier plusieurs fois révisé (à vérifier). Les factures à l'Assurance maladie suivent la norme B2 ; paiements et rejets reviennent par des flux à la norme ouverte d'échanges entre la maladie et les intervenants extérieurs (NOEMIE), dont l'intégration automatique conditionne le rapprochement des encaissements (versions à vérifier).

Pour la part complémentaire, l'établissement facture l'organisme, en tiers payant après accord de prise en charge, ou le patient. Le dispositif de remboursement des organismes complémentaires (ROC) dématérialise ces échanges, de la consultation des droits au paiement ; son déploiement est progressif (à vérifier). La part du patient comprend selon les cas le ticket modérateur — calculé dans le public sur des tarifs journaliers de prestations, en cours de réforme (à vérifier) —, le forfait journalier hospitalier, des participations forfaitaires et les prestations pour exigence particulière, comme la chambre particulière.

L'ordonnateur, le directeur, constate les créances et émet les titres de recettes ; le comptable public, agent de la direction générale des finances publiques (DGFiP), les prend en charge, encaisse, relance et poursuit. Titres et mandats lui parviennent dématérialisés selon le protocole d'échange standard (PES, version à vérifier). Les rejets viennent de la caisse (droits fermés, doublon), de la complémentaire (accord manquant) ou du comptable (pièce absente, débiteur mal identifié) ; chacun a sa file de travail, son délai et son responsable, car une facture rejetée puis oubliée finit en créance prescrite. Les créances irrécouvrables sont admises en non-valeur par une procédure formelle, jamais effacées dans l'application.

Quatre indicateurs surveillent la chaîne : le délai de facturation, de la sortie à l'émission de la facture ; le taux de rejet par payeur et par motif ; les restes à recouvrer et leur ancienneté ; la part des séjours non codés ou non facturés un mois après la sortie. Calculés à une date d'arrêté explicite, ils distinguent les séjours qu'attend encore le codage de ceux, déjà codés, que bloque la facturation : les deux files n'appellent pas les mêmes actions. Un séjour codé mais non facturé depuis plus de trois mois appelle une analyse individuelle : droits introuvables, rejet non retraité, venue en doublon.

### Rapprocher sans transformer le soin en indicateur

Les rapprochements entre dossier, mouvements, actes, codage et factures détectent les oublis, incohérences et doublons. Ils reposent sur des règles compréhensibles : période, périmètre, source, tolérances, exclusions, traitement des cas tardifs et autorité de correction. Un écart statistique appelle une analyse ; il ne prouve pas automatiquement une erreur individuelle ou une fraude.

| Rapprochement | Écart typique | Correction à la source |
|---|---|---|
| Venues de la GAP et résumés PMSI | Séjour sans résumé, résumé sans venue | Codage en attente, venue annulée à tort |
| Actes réalisés et actes codés | Acte du bloc ou de l'imagerie non codé | Catalogue d'actes, interface |
| Dispensations et fichiers complémentaires | Produit en sus non déclaré | Rattachement de la dispensation au séjour |
| Mouvements et journées | Journées différentes selon la source | Heure réelle des mouvements, définition de la période |
| Séjours valorisés et factures | Séjour jamais facturé | File de facturation, droits, paramétrage |
| Agendas et actes ambulatoires | Acte réalisé non saisi | Saisie sur le lieu du soin |

Les indicateurs qui en découlent s'interprètent avec le DIM, les responsables médicaux et les équipes financières, et se restituent aux équipes qui saisissent : elles peuvent alors contester un chiffre et corriger leur pratique. Aucun objectif budgétaire ou de codage ne justifie de modifier une décision de soin ou de saisir une information inexacte.

**Scénario fictif.** Un service constate un écart entre les journées enregistrées dans la gestion administrative et le tableau d'activité. L'analyse trouve des mouvements saisis après la clôture et une différence de définition de la période. Le groupe documente la règle, corrige les données à la source lorsqu'elle est erronée et ajoute un indicateur sur les mouvements non rapprochés. Il ne modifie pas les chiffres pour faire disparaître l'écart.

**Scénario fictif — Mangot-Vulcin.** Le nombre d'actes ambulatoires enregistrés par un CMP baisse de 15 % en un an alors que l'équipe se dit débordée. Le DIM et le cadre constatent que l'activité s'est déplacée vers les visites à domicile : notées sur un carnet faute de réseau, elles sont saisies au retour, ou oubliées ; le lieu proposé par défaut est le CMP ; les visites à deux ne mentionnent qu'un intervenant. Le recueil sous-estime l'activité, sans que l'on puisse en déduire une baisse équivalente de la file active ou du financement. L'établissement fournit des tablettes chiffrées et gérées (voir {{ch:securisation-parc}}) permettant une saisie hors connexion, supprime la valeur par défaut du lieu et rapproche chaque semaine agendas et actes saisis. Aucun objectif individuel n'est fixé : le tableau mensuel rend visible l'activité hors les murs et sert à discuter l'organisation des tournées.

### Les fonctions support : progiciels de gestion et référentiels partagés

Les fonctions support couvrent finances, achats, stocks et logistique, pharmacie, ressources humaines et paie, gestion des temps, biomédical, bâtiments et énergie, restauration, téléphonie et support informatique. Elles ne relèvent ni d'un même logiciel ni d'une même direction, mais leur indisponibilité peut empêcher le soin : accès manquant, livraison absente, équipement en panne, équipe injoignable. Deux modèles d'architecture s'opposent.

| Modèle | Principe | Avantages | Risques |
|---|---|---|---|
| PGI | Un progiciel couvre finances, achats, stocks, parfois ressources humaines, sur une base commune | Référentiels partagés, moins d'interfaces, clôtures cohérentes | Dépendance à un éditeur, couverture hospitalière inégale, montées de version lourdes |
| Applications spécialisées interfacées | Chaque domaine choisit son outil ; un moteur d'intégration relie les flux | Adéquation au métier, remplacement par morceaux | Interfaces à maintenir, référentiels dupliqués, rapprochements permanents |

La plupart des établissements combinent un socle intégré pour finances, achats et stocks, des applications métiers et des interfaces avec la GAP et le DPI. Le choix relève du schéma directeur et, dans un groupement hospitalier de territoire (GHT), de la convergence des applications (voir {{ch:trajectoire-schema-directeur}} et {{ch:ght}}) ; il ne dispense jamais de gouverner les référentiels.

#### Les référentiels partagés

Le référentiel de structure — pôles, centres de responsabilité, UF, UM, lits et places, avec leurs dates d'effet — est consommé par presque toutes les applications : GAP, codage, facturation, finances, système d'information des ressources humaines (SIRH), gestion des temps, stocks, restauration, annuaire. La direction des finances en est propriétaire, avec le DIM pour les UM ; la DSI le diffuse, et son historisation pour le décisionnel est décrite au {{ch:donnees-pilotage}}. D'autres référentiels sont partagés : tiers et coordonnées bancaires, articles, professionnels issus du SIRH et des affaires médicales, complétés par le répertoire partagé des professionnels intervenant dans le système de santé (RPPS) (voir {{ch:iam}}). Chacun a un propriétaire, un circuit de création et une revue des doublons : un fournisseur créé deux fois, c'est bientôt une facture payée deux fois.

#### Gestion économique et financière

La gestion économique et financière (GEF) tient budget, comptabilité et engagements. Le cadre budgétaire — état des prévisions de recettes et de dépenses (EPRD), sections d'exploitation et d'investissement — est présenté au {{ch:financement-cout-complet}} ; les établissements publics de santé appliquent l'instruction budgétaire et comptable M21 (version à vérifier). La dépense suit quatre temps : engagement à la commande, liquidation après constat du service fait, mandatement par l'ordonnateur, paiement par le comptable ; les profils applicatifs reflètent cette séparation. Les factures des fournisseurs arrivent par Chorus Pro, la plateforme publique de facturation électronique, et sont rapprochées de la commande et de la réception. L'inventaire comptable des immobilisations doit concorder avec l'inventaire physique, ce que vérifie la certification des comptes là où elle s'applique (voir {{ch:cadre-juridique}}) ; comptabilité analytique et compte de résultat analytique (CREA) relèvent du {{ch:donnees-pilotage}}.

> **ATTENTION** — La fraude au changement de coordonnées bancaires vise directement la GEF : un faux fournisseur, ou un faux agent, demande par courriel de modifier son relevé d'identité bancaire avant une échéance. Toute modification passe par un contre-appel à un numéro déjà connu et une double validation ; qui crée ou modifie un tiers ne saisit pas ses factures.

#### Achats, approvisionnements et logistique

La chaîne va du besoin à la consommation : marché passé selon les règles de la commande publique (voir {{ch:achats-exploitation}}), commande qui engage la dépense, réception qui atteste le service fait, stockage ou livraison directe, distribution, imputation de la consommation à l'UF. Dans un GHT, l'établissement support assure la fonction achat des établissements parties, avec des référentiels communs. La pharmacie à usage intérieur (PUI) achète, stocke et dispense médicaments et dispositifs médicaux stériles et se raccorde au circuit du médicament (voir {{ch:dossier-patient-medicament}}) : lots et péremptions, chaîne du froid, rappels exécutés en quelques heures, traçabilité jusqu'au patient des médicaments dérivés du sang et des implants. La restauration dépend des mouvements, pour le nombre de repas, et du dossier de soins, pour régimes et allergies : une interface défaillante sert un plateau standard à un patient allergique. Blanchisserie, transports et stérilisation complètent la logistique, avec leur propre traçabilité.

#### Ressources humaines et SIRH

La gestion des ressources humaines (GRH) s'appuie sur le SIRH : dossier de l'agent, carrière, paie et déclarations sociales, formation, effectifs et masse salariale, de l'ordre des deux tiers des charges d'exploitation (ordre de grandeur indicatif). Le personnel non médical relève de la direction des ressources humaines (DRH), le personnel médical — praticiens, internes, docteurs juniors — de la direction des affaires médicales, souvent avec des outils distincts. Le SIRH est la source d'autorité des arrivées, mobilités et départs des agents, qui alimentent l'annuaire et les habilitations ; intérimaires, étudiants et prestataires exigent une source dédiée (voir {{ch:iam}}). Ses données sensibles — rémunération, sanctions, situation familiale, absences pour raison de santé — ont leurs propres finalités : un cadre voit le planning de son équipe, pas le dossier administratif de chaque agent. Le dossier médical en santé au travail reste hors du SIRH, et ni la paie ni la gestion des temps n'ouvrent l'accès au dossier patient.

#### Gestion des temps et des activités

La gestion des temps et des activités (GTA) organise trames, roulements, plannings prévisionnels et réalisés, absences et compteurs. Elle applique, pour le personnel non médical, le décret n° 2002-9 du 4 janvier 2002 relatif au temps de travail dans la fonction publique hospitalière et les accords locaux ; pour le personnel médical, les règles de gardes, d'astreintes et de temps de travail additionnel. Ses éléments variables — heures supplémentaires, gardes, nuits, dimanches — alimentent chaque mois la paie. La GTA sait aussi qui est en poste cette nuit, quel médecin est d'astreinte, quels intérimaires sont en mission : reliée à l'annuaire, elle borne leurs comptes à la durée de la mission. Son indisponibilité se compense par un planning papier, exporté chaque semaine pour les deux semaines à venir.

#### Ingénierie biomédicale

L'ingénierie biomédicale gère le parc des dispositifs médicaux dans une gestion de maintenance assistée par ordinateur (GMAO) : inventaire, localisation, contrats, maintenance préventive et curative, historique de chaque équipement. Pour certains dispositifs, le code de la santé publique impose maintenance et contrôle de qualité, dont la GMAO conserve la preuve. La matériovigilance — signalement des incidents par le correspondant local à l'Agence nationale de sécurité du médicament et des produits de santé (ANSM) — et les rappels supposent un inventaire exact : on ne retire pas un modèle qu'on ne sait pas localiser. L'intégration au réseau et la cybersécurité des équipements relèvent du {{ch:infrastructures-dm}}.

#### Services techniques et gestion technique du bâtiment

La gestion technique du bâtiment (GTB) supervise chauffage, ventilation et climatisation (CVC), énergie (groupes électrogènes, onduleurs), fluides médicaux et eau, et renvoie les alarmes vers l'astreinte technique ; l'oxygène médical, qui est un médicament, relève de la pharmacie, son réseau des services techniques. Ces systèmes dépendent du réseau, de serveurs de supervision et de télémaintenances de prestataires, dont la sécurité est traitée au {{ch:infrastructures-dm}} et au {{ch:securite-reseau}}. La GTB produit aussi des données de gestion : consommations d'énergie, suivies au titre des décrets n° 2019-771 du 23 juillet 2019 (bâtiments tertiaires) et n° 2020-887 du 20 juillet 2020 (automatisation des bâtiments), dont seuils et échéances se vérifient ; heures de fonctionnement, qui déclenchent la maintenance préventive.

#### Vue d'ensemble

| Fonction | Application type | Données de référence | Interfaces clés | Responsable | Criticité indicative |
|---|---|---|---|---|---|
| Gestion administrative du patient | GAP | Identités, venues, structure | DPI, codage, facturation, téléservices | Direction des finances | A |
| Codage | Codage et groupage | Nomenclatures, UM | GAP, DPI, bloc, e-PMSI | DIM | C |
| Facturation | Facturation, recouvrement | Tarifs, payeurs, droits | GAP, codage, payeurs, comptable | Direction des finances | C |
| Finances | GEF | Structure, plan comptable, tiers | Achats, paie, Chorus Pro, comptable | Direction des finances | C |
| Achats et stocks | Approvisionnements | Articles, marchés, fournisseurs | GEF, PUI, unités | Achats, logistique | C, B pour les produits critiques |
| Pharmacie | Gestion pharmaceutique | Produits de santé, lots | DPI, achats, PMSI | Pharmacien gérant | B |
| Restauration | Gestion des repas | Menus, régimes | Mouvements, dossier de soins | Logistique, diététique | B |
| Ressources humaines et paie | SIRH | Agents, grades, structure | GTA, GEF, annuaire | DRH, affaires médicales | C, B avant la paie |
| Temps de travail | GTA | Trames, règles statutaires | SIRH, paie, annuaire, standard | DRH, direction des soins | B |
| Biomédical | GMAO biomédicale | Inventaire, contrats | GEF, achats, vigilances | Ingénierie biomédicale | C |
| Services techniques | GMAO technique, GTB | Équipements, points de mesure | Alarmes, astreinte, prestataires | Services techniques | B |

Les classes reprennent l'échelle de l'{{ch:cartographie-applicative}} : A vitale, B critique, C importante, D différable ; indicatives, elles se recalent sur l'analyse d'impact locale.

### Dépendances et continuité des fonctions support

Une fonction classée « importante » peut compromettre les soins en quelques jours : un produit non commandé manque, une installation non surveillée s'arrête. Chaque fonction a donc ses solutions de continuité, décrites dans le plan de continuité et éprouvées en exercice (voir {{ch:pca-pra}}).

| Fonction support | Dépendance fréquente | Question de continuité | Procédure de secours |
|---|---|---|---|
| Ressources humaines et paie | Identités, temps, affectations | Comment payer à date et connaître les effectifs autorisés ? | Procédure de paie de secours validée avec le comptable |
| Gestion des temps | Plannings, astreintes | Qui est en poste et qui appeler ? | Planning papier, astreintes affichées au standard |
| Finances et achats | Engagements, fournisseurs, budgets | Comment suivre les commandes urgentes et les contrats ? | Bons de commande papier numérotés |
| Stocks et logistique | Médicaments, consommables, équipements | Quel seuil et quelle procédure de réapprovisionnement ? | Stocks de sécurité, inventaire de crise |
| Facturation | GAP, codage, téléservices | Quel retard la trésorerie supporte-t-elle ? | Saisie différée, rattrapage priorisé |
| Maintenance technique | Énergie, bâtiment, équipements | Qui peut intervenir si la supervision est indisponible ? | Rondes techniques, alarmes locales |
| Téléphonie et collaboration | Annuaire, réseau, opérateur | Quel canal de secours est testé ? | Lignes sur un autre réseau, annuaire imprimé |
| Service informatique | Inventaire, tickets, changements | Comment prioriser les demandes pendant une crise ? | Priorités fixées par la cellule de crise |

Ces procédures se préparent à froid : la solution de secours pour la paie suppose un accord écrit avec le comptable, des données protégées et un contrôle des mouvements de personnel et des doubles paiements. Le planning papier doit intégrer les changements de dernière minute. Le retour à la normale se planifie aussi : ressaisies, reprise des factures, rapprochements. Dans le cas fictif de Mangot-Vulcin, les stocks de sécurité tiennent compte des délais d'approvisionnement maritime et de la saison cyclonique.

Le support utilisateur fait partie du service rendu. Un point de contact commun facilite les demandes à condition de distinguer urgence de soin, incident de sécurité, panne générale et demande ordinaire. Les tickets ne contiennent que les données nécessaires au diagnostic.

### Maîtriser interfaces, contrôles et clôtures

Les échanges entre applications support utilisent des identifiants, des nomenclatures et des dates d'effet qui doivent rester cohérents. Une modification de structure, d'affectation ou de fournisseur précise qui la publie, quand elle prend effet, comment les systèmes consommateurs sont informés et comment les rejets sont rapprochés. Les flux principaux — mouvements vers la facturation, actes vers le codage, variables de la GTA vers la paie, paie et réceptions vers la GEF, titres et mandats vers le comptable — passent de plus en plus par le moteur d'intégration (voir {{ch:interoperabilite}}) ; chacun a un contrat d'interface, une supervision et un contrôle des totaux émis et reçus.

Les clôtures rythment la gestion : chaque mois, transmission PMSI, arrêté des éléments variables de paie, rapprochement des factures et des encaissements ; chaque année, inventaires, rattachement des charges et des produits à l'exercice, compte financier et, le cas échéant, certification des comptes. Une clôture suppose des traitements, des droits et des personnes disponibles, et aucun changement applicatif pendant qu'elle se déroule.

> **ASTUCE** — Tenir un calendrier unique des clôtures (paie, PMSI, facturation, comptabilité, inventaires), partagé entre directions et DSI, avec des périodes de gel : ni montée de version, ni changement de structure la semaine de la paie ou de la dernière transmission de l'exercice.

La séparation des tâches s'applique dans chaque chaîne : qui crée un fournisseur ne saisit pas ses factures, qui saisit les variables de paie ne valide pas la paie, qui paramètre les tarifs n'émet pas les factures. Ces incompatibilités se traduisent en profils et se vérifient lors des revues de droits (voir {{ch:iam}}) ; une piste d'audit conserve, pour chaque donnée de référence et chaque opération sensible, auteur, date, ancienne et nouvelle valeur. Les accès aux données financières, de personnel et cliniques sont séparés selon les fonctions. Les exports temporaires — tableurs de séjours, listes d'agents — échappent aux contrôles des applications : ils sont protégés et supprimés à échéance.

**Scénario fictif — CHA.** Au 1er janvier, le Centre hospitalier des Alizés (CHA), établissement fictif, érige ses soins intensifs de cardiologie en UF distincte. La direction des finances crée l'UF dans la GEF et la GAP, la GTA reçoit les affectations ; mais ni la correspondance avec l'UM et son type d'autorisation dans le logiciel de codage, ni le tarif de prestation dans la facturation ne sont créés. Pendant un mois, les séjours concernés restent bloqués : résumés en erreur, suppléments non générés, parts du patient et de la complémentaire incalculables. La première transmission de l'année révèle une exhaustivité anormalement basse en cardiologie. Corrigés, les séjours sont repris dans l'envoi cumulatif suivant, sans perte de recettes mais avec plusieurs semaines de retard de trésorerie. L'établissement adopte une fiche de modification de structure : systèmes consommateurs, responsable de chaque mise à jour, date d'effet, test avec un patient fictif, contrôle le premier jour ouvré.

### Erreurs fréquentes

- **Confondre « transmis » et « accepté »** — Sans lecture des retours ni propriétaire des rejets, des séjours restent non valorisés.
- **Modifier la structure sans la propager** — Une UF oubliée dans le codage ou la facturation bloque la valorisation d'un service pendant des semaines.
- **Piloter le codage par la recette** — Un objectif de valorisation incite au surcodage et expose aux contrôles.
- **Oublier l'activité hors les murs** — Visites à domicile et équipes mobiles échappent au recueil si la saisie n'est pas possible là où le soin a lieu.
- **Confier toute une chaîne à une seule personne** — Créer un fournisseur et saisir ses factures, ou saisir et valider la paie, ouvre la voie aux erreurs et aux fraudes.
- **Tenir les fonctions support pour secondaires** — Paie, commandes urgentes, gestion des temps ou GTB peuvent arrêter les soins en quelques jours.
- **Mélanger données de personnel et données de santé** — Des informations médicales d'agents dans le SIRH, ou un dossier patient ouvert aux gestionnaires, sortent chaque traitement de ses finalités.

### Liste de contrôle

- [ ] La chaîne venue, codage, transmission, facture et recouvrement est cartographiée, avec un responsable et un contrôle par étape.
- [ ] Les règles de l'exercice sont vérifiées et tracées ; chaque rejet de transmission ou de facturation a un propriétaire, une échéance et un suivi.
- [ ] Exhaustivité du codage, délai de facturation, taux de rejet et restes à recouvrer sont suivis chaque mois et restitués aux équipes.
- [ ] Le référentiel de structure a un propriétaire, des dates d'effet et une procédure de modification qui liste les systèmes consommateurs.
- [ ] Les référentiels de tiers et d'articles sont dédoublonnés ; toute modification de coordonnées bancaires est contre-vérifiée.
- [ ] Les incompatibilités de tâches sont traduites dans les profils et revues périodiquement.
- [ ] Le SIRH, les affaires médicales et une source dédiée aux intérimaires alimentent l'annuaire, avec désactivation à la date de fin.
- [ ] Chaque fonction support a une procédure de secours testée : paie reconduite, commandes urgentes, planning papier, rondes techniques.
- [ ] Un calendrier unique des clôtures, avec périodes de gel des changements, est partagé entre directions et DSI.

### En résumé

La chaîne de financement commence à l'admission. La GAP crée la venue et vérifie les droits. Le PMSI décrit l'activité selon les règles de chaque champ : en MCO, les diagnostics codés en CIM-10 et les actes en CCAM contribuent au classement du séjour en GHM et à sa valorisation en GHS. La facturation répartit la dépense entre Assurance maladie, complémentaire et patient ; dans le secteur public, le comptable assure le recouvrement. Les financements évoluent à chaque campagne. La valorisation ne mesure pas la qualité des soins : le codage doit être exact et exhaustif, et les écarts se corrigent à la source.

Les fonctions support partagent des référentiels de structure, de tiers, d'articles et de professionnels dont la cohérence conditionne le reste. Intégrées dans un PGI ou interfacées, elles exigent des propriétaires, une séparation des tâches, une piste d'audit et des clôtures protégées. Souvent classées « importantes » plutôt que vitales, elles peuvent pourtant arrêter les soins en quelques jours : leurs procédures de secours se préparent et s'exercent comme celles des applications cliniques.
