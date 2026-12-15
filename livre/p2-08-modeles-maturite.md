## Modèles de maturité et référentiels de pilotage

« Où en sommes-nous ? » est la question que posent tour à tour le directeur qui arrive, l'agence régionale de santé qui instruit un financement, l'auditeur qui prépare sa mission et l'équipe qui veut savoir si ses efforts produisent un effet. Un modèle de maturité y répond par une échelle ordonnée, des critères observables et des preuves, à condition d'être employé comme un instrument de diagnostic et non comme un palmarès. Ce chapitre explique à quoi sert un tel modèle, propose une lecture en trois stades de la réalisation d'une capacité, présente les référentiels généralistes (COBIT 2019, CMMI, ITIL 4), les modèles et programmes propres à la santé (HIMSS EMRAM, Hôpital numérique, HOP'EN, Ségur, CaRE) et les échelles de maturité de la sécurité (NIST CSF 2.0, repères de l'ANSSI). Il décrit ensuite une méthode d'auto-évaluation honnête, l'applique à une grille fictive pour le cas Mangot-Vulcin et recense les pièges qui transforment la mesure en fin en soi. L'usage de la maturité dans la durée, par l'audit, le retour d'expérience et la revue annuelle, est repris au {{ch:maturite-amelioration}}.

### À quoi sert un modèle de maturité

Un modèle de maturité décrit, sur une échelle ordonnée, la manière dont une organisation réalise une activité : de l'improvisation dépendante des personnes à une pratique définie, mesurée et améliorée. L'idée remonte à la grille de maturité de la gestion de la qualité proposée par Philip Crosby à la fin des années 1970, puis au *Capability Maturity Model* développé pour le logiciel au Software Engineering Institute de l'université Carnegie Mellon. Quatre notions voisines doivent être distinguées. La capacité qualifie un processus particulier : la gestion des changements est-elle exécutée, définie, mesurée ? La maturité qualifie un ensemble de processus ou une organisation. La conformité est binaire et se rapporte à une exigence externe : la règle est respectée ou ne l'est pas. La performance, enfin, mesure un résultat : délai de restauration obtenu, taux d'identités qualifiées, nombre d'incidents.

> **NOTE** — Un processus mature n'est pas forcément utile ni performant. Une procédure de sauvegarde parfaitement documentée, révisée et mesurée échoue si elle protège les mauvais systèmes. La maturité décrit le « comment » ; la pertinence du « quoi » relève de l'analyse des risques et de la gouvernance.

Un modèle de maturité rend quatre services. Il aide à diagnostiquer, en remplaçant les impressions par une photographie fondée sur des preuves. Il oriente, en indiquant la prochaine marche plutôt qu'un idéal lointain. Il fournit un langage commun entre la direction, les métiers, la DSI, les tutelles et les auditeurs. Il permet de comparer, surtout dans le temps pour un même établissement, et avec beaucoup plus de précautions entre établissements. Ses limites sont symétriques : chaque niveau a un coût, toutes les capacités ne justifient pas le niveau le plus élevé, et la cible doit être proportionnée à la criticité. La restauration du dossier patient appelle un niveau élevé ; la gestion des demandes de toner, beaucoup moins.

### Trois stades pour réaliser une capacité

Les échelles des référentiels comptent cinq ou six niveaux, mais elles décrivent au fond trois stades, faciles à reconnaître sur le terrain. Au stade initial ou artisanal, la capacité existe grâce à des personnes : un administrateur qui sait restaurer la base de la pharmacie, une secrétaire qui connaît les règles de fusion des dossiers. Les résultats sont variables, le savoir est dans les têtes, l'absence d'une personne suffit à rompre la chaîne. Au stade défini ou organisé, la capacité repose sur des règles écrites, des rôles attribués, des outils et une formation ; elle est reproductible, mais personne ne sait vraiment si elle fonctionne, faute de mesure. Au stade piloté ou optimisé, la capacité est mesurée, contrôlée, testée ; les écarts déclenchent des actions et les résultats sont revus périodiquement.

| Stade | Signes observables | Preuves typiques | Risque dominant |
|---|---|---|---|
| Initial, artisanal | Savoir individuel, réponse après incident | Témoignages, courriels | Départ d'une personne clé |
| Défini, organisé | Procédures, rôles, outils partagés | Procédures validées, formations | Écart entre écrit et réel |
| Piloté, optimisé | Indicateurs, tests, revues, actions | Tableaux de bord, comptes rendus de test | Mesure détournée de son but |

La gestion des départs de personnel illustre la progression. Au stade artisanal, la DSI apprend un départ par hasard, souvent quand l'agent appelle pour signaler que son compte fonctionne encore à distance. Au stade défini, une procédure prévoit une fiche transmise par la direction des ressources humaines et les affaires médicales, avec un délai de désactivation. Au stade piloté, le système de gestion des ressources humaines alimente l'annuaire, un indicateur mensuel compte les comptes actifs sans contrat en cours, une recertification trimestrielle des droits est conduite par les responsables de service et les écarts sont suivis en comité de sécurité. Les deux premiers stades se distinguent par l'écrit ; les deux derniers par la mesure.

### COBIT 2019 : gouverner et manager l'informatique

#### Quarante objectifs en cinq domaines

COBIT, référentiel publié par l'ISACA, est l'outil de référence pour la gouvernance et le management de l'informatique ; sa version actuelle, dite COBIT 2019, est parue fin 2018. Il distingue un domaine de gouvernance et quatre domaines de management, qui regroupent quarante objectifs. Chaque objectif est décrit par des pratiques, des activités, des structures organisationnelles, des flux d'information et des indicateurs, ce qui en fait davantage une bibliothèque qu'une méthode.

| Domaine | Nombre d'objectifs | Exemples utiles à l'hôpital |
|---|---|---|
| EDM — évaluer, diriger, surveiller | 5 | Optimisation des risques, des ressources |
| APO — aligner, planifier, organiser | 14 | Portefeuille, budget, fournisseurs, sécurité, données |
| BAI — bâtir, acquérir, implémenter | 11 | Exigences, changements, actifs, configuration |
| DSS — délivrer, servir, soutenir | 6 | Incidents, continuité, services de sécurité |
| MEA — surveiller, évaluer, apprécier | 4 | Contrôle interne, conformité externe |

COBIT 2019 introduit des facteurs de conception — stratégie de l'organisation, profil de risque, menaces, exigences de conformité, rôle de l'informatique, mode d'approvisionnement, taille — qui servent à sélectionner et pondérer les objectifs pertinents. Il insiste aussi sur les composantes d'un système de gouvernance, qui ne se limitent pas aux processus : structures organisationnelles, politiques et procédures, information, culture et comportements, compétences, services et infrastructures.

#### Des niveaux de capacité de 0 à 5

Pour chaque processus, COBIT 2019 utilise une échelle de capacité inspirée de CMMI, de 0 à 5. Au niveau 0, la capacité de base fait défaut. Au niveau 1, l'objectif du processus est plus ou moins atteint par un ensemble incomplet d'activités. Au niveau 2, les activités de base sont réalisées et l'objectif est atteint. Au niveau 3, il l'est de manière organisée, en s'appuyant sur des actifs de l'organisation : procédures, modèles, outils communs. Au niveau 4, le processus est bien défini et sa performance est mesurée. Au niveau 5, il fait l'objet d'une amélioration continue. Une échelle de maturité de même forme s'applique à un domaine d'intérêt, comme la sécurité ou les risques, en agrégeant les capacités des processus concernés.

#### Un usage proportionné à l'hôpital

Aucun établissement de santé n'a besoin d'évaluer les quarante objectifs. Une sélection de dix à quinze objectifs, guidée par les facteurs de conception, suffit à éclairer la gouvernance : optimisation des risques et des ressources, portefeuille, budget et coûts, fournisseurs, risques, sécurité, données, changements, actifs, incidents, continuité, services de sécurité et conformité externe. Cette sélection présente un avantage pratique : les contrôles généraux informatiques examinés lors de la certification des comptes portent sur des sujets voisins (accès, changements, exploitation, sauvegardes), et une partie des preuves sert aux deux exercices. COBIT donne enfin à la gouvernance décrite au {{ch:gouvernance-moa-moe}} un vocabulaire reconnu par les auditeurs et les directions financières.

### CMMI et ITIL 4 : maturité des processus et des services

#### CMMI

CMMI (*Capability Maturity Model Integration*) prolonge les travaux du Software Engineering Institute sur la maturité des processus de développement ; il est aujourd'hui maintenu par l'ISACA. Sa représentation étagée compte cinq niveaux de maturité : initial, géré, défini, géré quantitativement et en optimisation. Une représentation continue évalue la capacité domaine par domaine. Peu d'établissements de santé ont une raison de viser une évaluation CMMI formelle, puisqu'ils développent peu. Le modèle reste utile à deux titres : il est à l'origine du vocabulaire de presque toutes les échelles de maturité, et il fournit des questions pertinentes pour juger un éditeur ou un intégrateur. Un fournisseur qui ne sait pas décrire sa gestion des exigences, de la configuration et des tests ne deviendra pas plus fiable parce que son logiciel est vendu à l'hôpital.

#### ITIL 4

ITIL 4, publié en 2019 par AXELOS, aujourd'hui propriété de PeopleCert, décrit la gestion des services numériques comme un système de valeur : des principes directeurs, une gouvernance, une chaîne de valeur des services, des pratiques et une amélioration continue. Ses sept principes directeurs — se concentrer sur la valeur, commencer là où l'on est, progresser par itérations avec retour d'information, collaborer et rendre visible, penser et travailler de manière holistique, rester simple et pratique, optimiser et automatiser — conviennent particulièrement à une DSI hospitalière qui ne peut tout refaire d'un coup. Les trente-quatre pratiques couvrent le centre de services, les incidents, les demandes, les problèmes, les changements, la configuration, les niveaux de service ou la gestion des fournisseurs ; leur déclinaison concrète est présentée au {{ch:achats-exploitation}}. AXELOS a associé au référentiel un modèle de maturité qui évalue la capacité de chaque pratique et la maturité d'ensemble ; les évolutions annoncées du référentiel par son propriétaire actuel sont à suivre.

| Référentiel | Objet | Échelle | Usage à l'hôpital |
|---|---|---|---|
| COBIT 2019 | Gouvernance et management | Capacité 0 à 5 | Gouvernance, audit, comptes |
| CMMI | Processus d'ingénierie | Maturité 1 à 5 | Évaluer éditeurs et intégrateurs |
| ITIL 4 | Gestion des services | Capacité par pratique | Exploitation, support, changements |
| ISO/IEC 20000-1 | Système de management des services | Certification | Prestataires, infogérance |

### Modèles et indicateurs propres à la santé

#### HIMSS et le modèle EMRAM

L'association américaine HIMSS (*Healthcare Information and Management Systems Society*) diffuse depuis longtemps des modèles d'adoption du numérique en santé. Le plus connu, EMRAM (*Electronic Medical Record Adoption Model*), classe les établissements en huit stades, de 0 à 7 : les premiers correspondent à l'informatisation des plateaux techniques, les suivants introduisent la documentation clinique, la prescription connectée, l'administration sécurisée des médicaments et l'aide à la décision, et le stade 7 correspond à un environnement sans papier où les données alimentent le pilotage et l'amélioration. HIMSS propose des modèles voisins pour l'infrastructure (INFRAM), l'analytique (AMAM) ou l'imagerie (DIAM), et révise périodiquement ses critères.

EMRAM a deux mérites : il décrit l'adoption par les usages cliniques et non par l'achat de logiciels, et il repose sur une validation externe. Ses limites sont tout aussi nettes pour un établissement français. Ses critères reflètent l'organisation des soins et les priorités nord-américaines, la validation a un coût, et le modèle ignore les obligations nationales (INS, DMP, messagerie sécurisée, PMSI). Il sert donc d'inspiration et de grille de questions plutôt que de cible.

#### Hôpital numérique, HOP'EN, Ségur et CaRE

En France, les programmes nationaux de financement ont joué le rôle de modèles de maturité de fait. Le programme Hôpital numérique (2012-2017) a défini trois prérequis — identités et mouvements, fiabilité et disponibilité, confidentialité — et cinq domaines fonctionnels prioritaires : résultats d'imagerie, de biologie et d'anatomopathologie ; dossier patient et communication extérieure ; prescription électronique alimentant le plan de soins ; programmation des ressources et agenda du patient ; pilotage médico-économique. Chaque prérequis et chaque domaine étaient déclinés en indicateurs à cibles, recueillis notamment par l'observatoire oSIS, et le financement dépendait de leur atteinte. HOP'EN (2019-2023) a repris cette logique en ajoutant des domaines tournés vers l'extérieur — échanges avec les partenaires, services en ligne aux patients — et en renforçant les prérequis, notamment de sécurité.

Le Ségur du numérique en santé, lancé en 2021, a financé d'une part la mise à niveau des logiciels par les éditeurs, d'autre part les établissements selon une logique de financement à l'usage : son volet hospitalier, souvent désigné sous le nom de SUN-ES, a conditionné les versements à des taux d'usage mesurés, comme la part des documents de sortie envoyés au DMP ou par messagerie sécurisée et la part des identités qualifiées. Le programme CaRE (Cybersécurité accélération et Résilience des Établissements), lancé fin 2023 pour la période 2023-2027, applique une logique comparable à la cybersécurité, avec des financements liés à des prérequis et à des cibles portant notamment sur les exercices de crise, les sauvegardes et la résilience ; le détail des domaines, des indicateurs et du calendrier est à vérifier dans les instructions en vigueur.

| Programme | Période | Logique | Ce qui est mesuré |
|---|---|---|---|
| Hôpital numérique | 2012-2017 | Prérequis et domaines à cibles | Socle, informatisation des processus |
| HOP'EN | 2019-2023 | Même logique, élargie | Ouverture, échanges, sécurité |
| Ségur, volet établissements | Depuis 2021 | Financement à l'usage | DMP, messagerie, INS qualifiée |
| CaRE | 2023-2027 | Prérequis et cibles cyber | Exercices, sauvegardes, résilience |

Ces programmes ont rendu un service considérable : un langage commun, un socle minimal partagé, des données comparables et un levier financier qui a fait progresser des sujets longtemps négligés, comme l'identitovigilance. Ils en ont aussi montré la limite. Un indicateur d'usage mesure un volume, pas la qualité de l'usage : un taux d'alimentation du DMP peut être atteint avec des documents peu utiles, un taux d'identités qualifiées avec des pratiques de qualification hâtives. L'établissement a intérêt à suivre, à côté de l'indicateur national, un indicateur de qualité qui lui est propre.

> **ATTENTION** — Lorsqu'un financement dépend d'un indicateur, la tentation est forte d'optimiser l'indicateur plutôt que la pratique. Documentez la méthode de calcul, conservez les preuves, et faites vérifier par un tiers interne les indicateurs déclarés : une déclaration inexacte expose à une reprise de financement et, surtout, fausse le pilotage.

### Mesurer la maturité de la sécurité

#### NIST CSF 2.0 : profils et niveaux de mise en œuvre

Le *Cybersecurity Framework* du NIST, dans sa version 2.0 publiée en 2024, organise la sécurité en six fonctions : gouverner, identifier, protéger, détecter, répondre, rétablir. La fonction « gouverner », ajoutée dans cette version, rapproche le cadre des préoccupations de direction. Le CSF propose deux outils complémentaires. Les profils décrivent, catégorie par catégorie, la situation actuelle et la situation cible ; l'écart entre les deux constitue un plan d'action. Les niveaux de mise en œuvre (*tiers*) caractérisent la rigueur de la gouvernance et de la gestion des risques : partiel, informé par les risques, reproductible, adaptatif. Le NIST précise que ces niveaux ne sont pas des niveaux de maturité au sens strict, mais ils en jouent souvent le rôle dans les échanges avec une direction.

#### Repères français et articulation avec les normes

Le guide d'hygiène informatique de l'ANSSI (42 mesures, 2017) distingue pour chaque mesure un niveau standard et un niveau renforcé ; la proportion de mesures standard effectivement en place forme une échelle simple et parlante pour un établissement qui débute. L'ANSSI propose également des dispositifs d'autodiagnostic destinés aux structures de petite taille, et les programmes nationaux de cybersécurité en santé s'accompagnent de questionnaires d'autoévaluation dont il faut vérifier la version en vigueur. ISO/IEC 27001, enfin, n'est pas un modèle de maturité : la certification atteste qu'un système de management fonctionne sur un périmètre, sans graduer le niveau des mesures. Rien n'empêche toutefois de coter les mesures de l'annexe A sur une échelle de capacité, ce que font de nombreux SMSI (voir {{ch:smsi}}). Le choix et l'articulation de ces référentiels sont détaillés au {{ch:corpus-normatif}}.

| Cadre | Échelle | Force | Limite |
|---|---|---|---|
| NIST CSF 2.0 | Profils et 4 niveaux | Lisible par la direction | Générique, non sectoriel |
| Guide d'hygiène ANSSI | Standard, renforcé | Concret, technique | Peu de gouvernance |
| ISO/IEC 27001 | Certification | Reconnaissance externe | Ne gradue pas |
| COBIT, sécurité et risques | Capacité 0 à 5 | Lien avec la gouvernance | Lourd à instruire |
| Indicateurs de programmes | Cibles nationales | Financement, comparabilité | Volume plutôt que qualité |

### Mener une auto-évaluation honnête

Une auto-évaluation n'a de valeur que si elle accepte de montrer ce qui ne va pas. La démarche suivante, éprouvée dans de nombreux secteurs, se transpose sans difficulté à l'hôpital.

1. Fixer le but et la décision à éclairer : préparer un schéma directeur, un financement, une certification, un plan de sécurité. Le but détermine le périmètre et la profondeur.
2. Choisir un seul modèle de référence et l'adapter : dix à quinze thèmes, une échelle unique, des libellés en français de l'établissement.
3. Écrire les critères observables de chaque niveau avant de coter, pour éviter que la cotation ne précède la définition.
4. Constituer un panel mixte : DSI, métiers, qualité, RSSI, DPO et, si possible, un pair d'un autre établissement du groupement.
5. Collecter des preuves : documents validés, enregistrements, résultats de tests, échantillons tirés au hasard, observation sur le terrain, y compris la nuit, le week-end et dans les sites éloignés.
6. Coter avec des règles explicites : un niveau n'est atteint que si ses exigences et celles des niveaux inférieurs sont prouvées ; on cote ce qui est, non ce qui est prévu ; deux évaluateurs cotent séparément puis confrontent leurs résultats.
7. Restituer un profil par thème, les écarts à la cible, les incertitudes et les preuves manquantes, sans note globale.
8. Décider la prochaine marche pour chaque thème prioritaire et programmer la réévaluation à un an.

Chaque thème donne lieu à une fiche courte qui rend la cotation contestable et reproductible. L'exemple suivant, fictif, montre le niveau de précision attendu.

```yaml
theme: Habilitations et départs
echelle: 0-4
niveau_cible: 3
niveau_constate: 1
preuves:
  - Procédure de départ validée en 2025, diffusée aux cadres
  - Échantillon de 30 comptes tirés au hasard le 12 novembre 2026
ecarts:
  - 4 comptes sur 30 encore actifs plus de trois mois après le départ
  - Aucune revue périodique des droits par les responsables de service
regle_appliquee: Procédure écrite mais non exécutée, niveau 2 non atteint
incertitude: faible
prochaine_marche: Alimentation de l'annuaire par le SIRH, revue trimestrielle
responsable: responsable-infrastructures-dsi
```

> **ASTUCE** — Échangez les évaluateurs entre établissements d'un même groupement : le pair venu d'ailleurs pose les questions que l'équipe locale ne se pose plus, et la confrontation des cotations calibre l'échelle pour tout le territoire.

### Une grille fictive appliquée au cas Mangot-Vulcin

**Scénario fictif — Mangot-Vulcin.** Supposons qu'un établissement de santé mentale conduise l'auto-évaluation décrite ci-dessus sur dix thèmes, avec l'échelle observable de 0 à 4 (inconnu, réactif, défini, maîtrisé, amélioré). Les niveaux, les preuves et les cibles du tableau suivant sont inventés pour l'exercice et ne décrivent pas la situation réelle du CHMD.

| Thème | Constaté | Cible à 12 mois | Preuve ou écart déterminant |
|---|---|---|---|
| Gouvernance et portefeuille | 1 | 2 | Pas de relevé de décisions |
| Identitovigilance | 2 | 3 | Indicateurs de doublons non suivis |
| Habilitations et départs | 1 | 3 | Comptes actifs d'agents partis |
| Sauvegarde et restauration | 1 | 3 | Aucun test de restauration complet |
| Continuité et modes dégradés | 1 | 2 | Procédures papier non testées |
| Incidents et demandes | 2 | 3 | Outil en place, délais non mesurés |
| Flux et interfaces | 1 | 2 | Rejets découverts par les soignants |
| Fournisseurs et contrats | 2 | 2 | Clauses de réversibilité absentes |
| Protection des données | 2 | 3 | Registre à jour, AIPD incomplètes |
| Formation et sensibilisation | 2 | 2 | Campagne annuelle, sans mesure |

La moyenne de cette grille s'établit à 1,5. Elle ne dit rien d'utile : elle place au même rang un établissement solide partout et un établissement excellent sur la documentation mais incapable de restaurer ses données. Le profil, lui, parle clairement. Trois thèmes cumulent un niveau bas et un impact direct sur la sécurité des patients et la continuité : sauvegarde et restauration, habilitations, continuité. Ils reçoivent une cible ambitieuse et l'essentiel des moyens de l'année. D'autres thèmes conservent volontairement leur niveau : le dialogue avec les fournisseurs attendra le renouvellement des marchés, la formation sera mesurée avant d'être étendue.

Le contexte insulaire pèse sur ces arbitrages. Une saison cyclonique de juin à novembre, une sismicité parmi les plus élevées du territoire national et une connectivité dépendante de câbles sous-marins donnent à la continuité et à la restauration un poids que la même grille n'aurait pas dans un établissement métropolitain. La cible de 2 pour la continuité, modeste en apparence, suppose des procédures dégradées réellement testées par les équipes des unités d'hospitalisation et des structures extrahospitalières, ce qui représente un effort considérable. Un an plus tard, la réévaluation portera d'abord sur les preuves de ces trois thèmes ; les autres ne seront revus que si un événement le justifie.

### Pièges et erreurs fréquentes

- **Le score pour le score** — selon la loi dite de Goodhart, lorsqu'une mesure devient une cible, elle cesse d'être une bonne mesure. Une équipe évaluée sur son niveau apprend à produire les preuves du niveau, pas la pratique.
- **La note globale** — une moyenne masque le maillon faible, qui est précisément ce que cherche un attaquant ou ce que révèle une panne. Conservez le profil par thème.
- **La maturité documentaire** — des procédures nombreuses, validées et jamais appliquées hissent artificiellement le niveau « défini ». Exigez une preuve d'exécution, pas seulement une preuve d'existence.
- **La cible uniforme** — viser le niveau 4 partout épuise les équipes et disperse les moyens. La cible découle de la criticité et du risque.
- **Le benchmark trompeur** — comparer des niveaux entre établissements dont les périmètres, les évaluateurs et les règles de cotation diffèrent produit des classements sans signification.
- **L'évaluation sanction** — si un niveau bas expose une équipe à un reproche, les cotations remonteront d'elles-mêmes. L'auto-évaluation suppose une culture qui récompense la lucidité.
- **Le modèle importé tel quel** — un modèle conçu pour un autre système de santé ou un autre secteur oublie les obligations nationales et valorise des pratiques étrangères au contexte.
- **L'évaluation sans suite** — un diagnostic qui ne débouche ni sur des décisions ni sur une réévaluation consomme du temps et décourage les participants pour la fois suivante.

Les indicateurs qui suivent la progression entre deux évaluations sont décrits dans l'exemple de tableau de bord de l'{{ch:tableau-de-bord-securite}}.

### En résumé

- Un modèle de maturité décrit la manière dont une capacité est réalisée ; il ne mesure ni sa pertinence ni sa performance, et sa cible doit être proportionnée à la criticité.
- Toutes les échelles se ramènent à trois stades : artisanal (dépendant des personnes), défini (écrit et reproductible), piloté (mesuré, testé, amélioré).
- COBIT 2019 organise quarante objectifs en cinq domaines et cote la capacité des processus de 0 à 5 ; une sélection de dix à quinze objectifs suffit à un établissement de santé.
- CMMI fournit le vocabulaire des niveaux et des questions utiles pour juger les fournisseurs ; ITIL 4 structure l'exploitation autour de pratiques et de principes directeurs.
- EMRAM inspire sans s'imposer ; les programmes Hôpital numérique, HOP'EN, Ségur et CaRE ont servi de modèles de maturité de fait, au risque de mesurer des volumes plutôt que la qualité des usages.
- Pour la sécurité, les profils et niveaux du NIST CSF 2.0 et les niveaux standard et renforcé du guide d'hygiène de l'ANSSI offrent des échelles complémentaires ; ISO/IEC 27001 certifie sans graduer.
- Une auto-évaluation honnête définit ses critères avant de coter, exige des preuves d'exécution, croise les évaluateurs et restitue un profil par thème sans note globale.
- Le score pour le score, la note moyenne et la maturité documentaire sont les pièges les plus fréquents ; une évaluation n'a de valeur que si elle débouche sur des décisions et une réévaluation.
