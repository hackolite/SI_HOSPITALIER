## Données, indicateurs et pilotage

Un hôpital produit chaque jour des volumes considérables de données sans avoir jamais décidé de les produire, et il est tentant de croire qu'il suffit de les verser dans un entrepôt pour piloter. Ce chapitre défend la démarche inverse : partir d'une question de décision, définir l'indicateur qui y répond, remonter la chaîne de production jusqu'à la saisie, mesurer la qualité et protéger les personnes que les données décrivent. Il couvre les fiches d'indicateur et de donnée, la chaîne de production, la qualité, le rôle du DIM, les entrepôts de données de santé, la recherche clinique et la réutilisation secondaire des données, la confidentialité des analyses — avec un calcul qui masque les petits effectifs —, l'informatique décisionnelle et le pilotage médico-économique, les tableaux de bord et le pilotage du portefeuille. Un indicateur mal défini déplace les efforts vers ce qui se compte ; une statistique mal protégée peut révéler une hospitalisation aussi sûrement qu'un dossier ouvert.

### Une même donnée, deux usages

Le dossier patient informatisé (DPI), la gestion administrative du malade (GAM) ou l'agenda de consultation sont des systèmes opérationnels : ils servent la prise en charge d'une personne identifiée, à un instant donné. Les entrepôts et les tableaux de bord sont des systèmes de pilotage : ils agrègent, comparent et suivent dans le temps, au service de décisions d'organisation, de financement, de qualité ou de recherche. La même donnée change de nature en passant de l'un à l'autre, parce que sa finalité change ; or c'est la finalité qui fonde un traitement de données personnelles. Alimenter un tableau de bord à partir du dossier constitue donc un traitement distinct, avec sa finalité, sa base légale, ses destinataires et sa durée de conservation (voir {{ch:cadre-juridique}}). L'absence de nom dans un fichier ne le soustrait pas au RGPD.

Le rapport au temps diffère aussi : le système opérationnel se corrige en continu, le système de pilotage photographie un état à une date d'extraction. Les controverses de chiffres en conseil de pôle opposent rarement deux erreurs, bien plus souvent deux dates d'extraction ou deux définitions.

| Famille | Exemples | Source d'autorité | Contrôles de départ |
|---|---|---|---|
| Administrative | Identité, venues, rendez-vous | GAM, agendas | Doublons, dates, identifiants |
| Clinique | Prescriptions, résultats | DPI, SGL, RIS | Bon patient, complétude utile |
| Activité | Séjours, actes ambulatoires | PMSI, RIM-P (DIM) | Règles de codage, exhaustivité |
| Ressources | Effectifs, lits, plages | GRH, gestion des lits | Période, définition des absences |
| Technique | Disponibilité, incidents | Supervision, support | Horodatage, couverture |

Pour chaque donnée, un seul système fait foi et reçoit les corrections ; lorsque deux systèmes revendiquent la même donnée — les lits ouverts dans la gestion des lits et dans le planning soignant —, l'écart finit dans un indicateur.

### De la question de décision à l'indicateur

Un indicateur répond à une question que quelqu'un doit trancher. « Combien de personnes attendent plus de six semaines un premier rendez-vous en centre médico-psychologique (CMP), et faut-il redéployer une plage d'accueil ? » est une question de décision ; « suivre l'activité des CMP » n'en est pas une. Avant toute extraction, il faut écrire qui décide, quelle décision est en jeu, à quel rythme et à partir de quel seuil une action serait déclenchée. Sans décision identifiable, l'indicateur est décoratif : il coûte en maintenance, encombre les écrans et justifie des saisies dont personne ne fera usage.

#### La fiche d'indicateur

La fiche est le contrat entre ceux qui produisent le chiffre et ceux qui l'utilisent. Elle se rédige avant le tableau de bord, se valide avec les équipes mesurées et se versionne : toute modification de règle porte une date, faute de quoi les séries deviennent incomparables sans que personne ne s'en aperçoive. Elle est conservée avec le code de calcul, par exemple en YAML.

```yaml
indicateur: taux_rdv_non_honores_cmp
version: 3 (2026-09-01)
question: "Faut-il renforcer les rappels avant rendez-vous, et dans quels CMP ?"
decideur: chef de pôle de psychiatrie adulte
numerateur: rendez-vous individuels « non honoré, non excusé »
denominateur: rendez-vous honorés + non honorés (annulations exclues)
exclusions:
  - annulation par l'établissement ou par le patient avant la veille 12 h
  - activités de groupe (CATTP), suivies par un autre indicateur
periode: mois civil, extraction à M+10 jours
source: agenda du DPI, contrôle de cohérence avec le RIM-P
proprietaire: cadre supérieur de pôle
diffusion: {seuil_petits_effectifs: 11, destinataires: [bureau de pôle]}
limites: statut saisi a posteriori ; visites à domicile mal tracées
```

Chaque terme du taux cache un choix : une annulation la veille au soir, une téléconsultation échouée pour raison technique, une visite à domicile où la personne est absente. Selon les réponses, deux CMP qui vivent la même réalité affichent 8 % et 15 % ; la comparaison n'a de sens qu'entre structures appliquant la même version de la fiche.

#### Typologie des indicateurs

La distinction entre indicateurs de structure, de processus et de résultat, héritée des travaux sur la qualité des soins, protège de la confusion entre moyens et effets ; on y ajoute activité, efficience et expérience des patients. Les indicateurs de qualité et de sécurité des soins (IQSS) nationaux obéissent à des cahiers des charges précis et ne se recalculent pas librement depuis l'entrepôt local.

| Type | Question | Exemple | Piège fréquent |
|---|---|---|---|
| Structure | Avons-nous les moyens ? | ETP infirmiers par CMP | Confondre moyens et service |
| Processus | Faisons-nous ce qui est prévu ? | Délai de premier rendez-vous | Mesurer ce qui s'extrait |
| Résultat | Quel effet pour le patient ? | Réhospitalisation à 30 jours | Conclure à une causalité |
| Activité | Combien ? | File active, journées | Lire un volume comme une qualité |
| Efficience | À quel coût ? | Coût d'une journée | Périmètres différents |
| Expérience | Comment est-ce vécu ? | Réclamations, enquêtes | Faible taux de réponse |

> **ASTUCE** — Avant de publier un premier chiffre, recalculez l'indicateur à la main sur une vingtaine de dossiers tirés au hasard et relus avec un professionnel du service : la plupart des erreurs de définition apparaissent dès ce contrôle.

### La chaîne de production et ses responsables

Entre l'acte de soin et la décision du directoire, l'information traverse une dizaine d'étapes, et chacune peut introduire une erreur : saisie tardive, champ détourné de son usage, jointure mal construite, filtre oublié, graphique trompeur, interprétation hâtive.

```text
Question -> source d'autorité -> extraction autorisée -> transformation versionnée
-> contrôles de qualité -> calcul -> règles de diffusion -> visualisation
-> interprétation métier -> décision -> correction des données à la source
```

Trois principes rendent la chaîne maîtrisable. La provenance : chaque chiffre publié se relie à une version de règle, une date d'extraction et des sources. La reproductibilité : les transformations vivent dans des scripts ou des requêtes versionnés, jamais dans des manipulations de tableur que personne ne saura refaire le mois suivant. La légitimité des rapprochements : croiser agenda, PMSI et données RH crée un traitement nouveau, qui exige une finalité et des contrôles d'accès explicites.

| Étape | Réalise | Garant | Consultés |
|---|---|---|---|
| Définition | Contrôle de gestion, DIM | Décideur métier | Équipes, DPO |
| Saisie à la source | Professionnels | Chef de service, cadre | DSI (ergonomie) |
| Extraction, calcul | DSI, équipe data | Propriétaire de la donnée | DIM |
| Contrôles de qualité | Équipe data | Référent de donnée | Équipes |
| Diffusion | Contrôle de gestion | Direction | DPO (seuils) |

Le référent de donnée — le *data steward* des anglophones — est le maillon le plus souvent absent : il connaît le sens métier d'une donnée, arbitre les cas limites et porte les corrections auprès des équipes. Cadre, médecin du DIM, pharmacien ou responsable administratif selon la donnée, il n'exige pas un temps plein, mais il doit être nommé.

### Fiche de donnée et qualité

#### Décrire chaque donnée

Ce que la fiche d'indicateur fait pour un calcul, la fiche de donnée le fait pour chaque élément élémentaire : nom, définition en langage métier, type et unité, valeurs autorisées, système d'autorité, propriétaire, fréquence de mise à jour, contrôles appliqués, provenance, habilitations et durée de conservation. Pour le « mode de sortie » d'un séjour, par exemple, elle précise la liste des valeurs, qui la renseigne (médecin ou secrétariat), à quel moment, et comment elle se rapproche du codage PMSI. Rassemblées dans un dictionnaire de données ou un catalogue, ces fiches évitent qu'un même mot recouvre deux réalités et rendent visible la donnée sans propriétaire. Elles servent aussi à la sécurité : on ne peut fixer le niveau de confidentialité ni les droits d'accès d'une donnée que l'on n'a pas décrite.

#### Mesurer et corriger la qualité

La qualité d'une donnée est son aptitude à servir un usage donné : complète mais fausse, exacte à une date mais périmée, suffisante pour le soin mais pas pour la facturation. Les dimensions usuelles permettent de poser des contrôles précis plutôt que de déplorer une « mauvaise qualité » générale.

| Dimension | Contrôle type | Exemple hospitalier |
|---|---|---|
| Exactitude | Rapprochement avec une source | Date de sortie différente du courrier |
| Complétude | Taux de champs vides | Mode de sortie absent |
| Cohérence | Règles croisées | Sortie antérieure à l'entrée |
| Unicité | Recherche de doublons | Deux identités pour un patient |
| Actualité | Âge de la donnée | Lit affiché libre mais occupé |
| Validité | Listes de valeurs | Code diagnostic inexistant |

Chaque contrôle désigne qui traite l'écart et dans quel délai ; sinon il produit une liste d'erreurs que personne ne lit. La correction se fait dans le système d'autorité et non dans l'entrepôt, car corriger en aval crée deux vérités et prive les équipes du retour qui leur permettrait d'ajuster leur saisie. La qualité se suit par ses propres indicateurs : taux d'anomalies, délai de correction, part des séjours codés à M+1. Les doublons d'identité, qui faussent à la fois file active, délais et réhospitalisations, relèvent de l'identitovigilance (voir {{ch:identite-admissions}}). En santé mentale, l'activité ambulatoire — entretiens, visites à domicile, appels — est souvent saisie avec retard : mieux vaut des délais d'extraction réalistes et une saisie mobile ergonomique qu'une exigence d'exhaustivité immédiate.

### Le DIM, pivot de l'information médicale

Le département d'information médicale, placé sous la responsabilité d'un médecin, organise le recueil des données d'activité : PMSI en médecine, chirurgie et obstétrique, en soins médicaux et de réadaptation et en hospitalisation à domicile, et recueil d'information médicalisé en psychiatrie (RIM-P), qui couvre le temps complet, le temps partiel et l'ambulatoire. Transmises à l'ATIH selon les règles en vigueur, ces données fondent une part du financement et sont contrôlées par l'Assurance maladie. Les informations nominatives traitées par le DIM restent couvertes par le secret médical ; leur sortie vers d'autres services n'est jamais automatique.

Le DIM apporte au pilotage son expertise sur le codage, l'exhaustivité et les biais connus. Les données PMSI, consolidées avec retard, se prêtent mal au pilotage au jour le jour ; les données brutes du dossier, immédiates, n'ont pas la qualité d'un recueil contrôlé : un bon tableau de bord combine les deux et affiche la source de chaque chiffre. En psychiatrie, la réforme du financement engagée en 2022 a renforcé l'enjeu d'un recueil fiable ; ses modalités évoluent et se vérifient auprès du DIM.

> **NOTE** — Le DIM n'est pas un service d'extraction à la demande. Ses ressources sont rares et ses données sensibles : les demandes d'analyse passent par le circuit de priorisation des projets, avec une question, un demandeur et une finalité vérifiée.

### Entrepôts de données de santé : cadre et gouvernance

Un entrepôt de données de santé (EDS) rassemble sur une longue période des données du dossier, du PMSI, du laboratoire ou de la pharmacie pour les réutiliser en pilotage, en évaluation ou en recherche. Ce n'est ni une sauvegarde ni un système d'archivage (voir {{ch:archivage}}) : on n'y soigne personne. Sa valeur tient à la profondeur historique et aux croisements possibles ; son risque aussi, car il concentre l'histoire médicale de dizaines de milliers de personnes.

#### Le cadre juridique en bref

Pour constituer un EDS, le responsable du traitement documente à la fois une base légale (article 6 du RGPD) et une exception à l'interdiction de traiter des données de santé (article 9). La CNIL a publié en 2021 un référentiel pour certains entrepôts fondés sur une mission d'intérêt public. Si toutes ses conditions sont remplies, le responsable adresse à la CNIL une déclaration de conformité ; sinon, il examine la procédure d'autorisation applicable. Constituer l'entrepôt et mener une étude sont deux traitements distincts : l'accès technique à l'EDS ne vaut pas autorisation de réutiliser les données. L'information des patients, l'exercice de leurs droits et la transparence sur les projets se préparent dès la conception.

#### Gouvernance, architecture et coûts

La gouvernance d'un entrepôt se juge à sa capacité de dire non. Un comité scientifique et éthique examine chaque projet : intérêt, finalité, données strictement nécessaires, méthode. Lorsque l'établissement détermine seul les finalités et les moyens de l'entrepôt, il est responsable du traitement ; le directeur le représente. Le DPO conseille et contrôle la conformité sans décider des finalités ; le RSSI définit les mesures de sécurité avec les équipes ; le DIM éclaire le sens des données. Les représentants des usagers gagnent à être associés. Les accès sont nominatifs, limités au projet et dans le temps, journalisés. Dans le modèle décrit ici, seuls des résultats agrégés vérifiés sortent de l'espace sécurisé de travail.

L'architecture type sépare une zone de collecte, identifiante, d'une zone d'analyse alimentée après pseudonymisation, la table de correspondance étant gardée par une équipe distincte. Un modèle commun comme OMOP, porté par la communauté ouverte OHDSI, facilite le partage des méthodes. Si un tiers héberge l'entrepôt, le régime HDS s'applique (voir {{ch:hebergement-hds-cloud}}). Le coût, surtout humain — ingénieurs de données, référents, juriste, temps du DIM —, atteint plusieurs centaines de milliers d'euros par an pour un entrepôt d'établissement (ordre de grandeur, à recaler sur devis). Pour un établissement moyen ou de santé mentale, rejoindre un entrepôt de GHT, régional ou universitaire est souvent plus réaliste.

### Recherche clinique et réutilisation secondaire des données

On parle d'usage primaire lorsqu'une donnée sert la prise en charge de la personne qu'elle concerne, d'usage secondaire lorsqu'elle est réutilisée à d'autres fins : recherche, évaluation, pilotage, entraînement d'un algorithme. En recherche, l'hôpital peut conduire une étude auprès de patients ou détenir des dossiers qu'une équipe veut réutiliser. Deux questions se posent avant toute extraction : quel régime s'applique à la recherche et quelles formalités s'appliquent au traitement des données ? La délégation à la recherche clinique et à l'innovation (DRCI) aide à qualifier le projet ; le DPO conseille le responsable du traitement.

#### Les recherches impliquant la personne humaine

Le promoteur, industriel ou établissement, prend l'initiative de la recherche et en répond ; l'investigateur la dirige sur le lieu où elle se déroule. Ils identifient d'abord les régimes européens particuliers : règlement (UE) n° 536/2014 pour les essais cliniques de médicaments à usage humain, règlement (UE) 2017/745 pour les investigations cliniques de dispositifs médicaux entrant dans son champ. Le circuit d'évaluation éthique et scientifique, les autorisations et les notifications dépendent du texte et du protocole. On ne classe pas automatiquement ces projets en catégorie 1 du régime national.

Dans le champ du régime national issu de la loi n° 2012-300 du 5 mars 2012, dite loi Jardé, les recherches impliquant la personne humaine (RIPH) se répartissent en trois catégories. Les recherches interventionnelles comportant une intervention non justifiée par la prise en charge habituelle relèvent de la catégorie 1 ; celles à risques et contraintes minimes figurant sur une liste fixée par arrêté, de la catégorie 2 ; les recherches non interventionnelles satisfaisant aux conditions légales, de la catégorie 3. En principe, après information de la personne, on recueille respectivement son consentement écrit, son consentement exprès ou sa non-opposition. Il faut l'avis favorable d'un comité de protection des personnes (CPP) et, pour la catégorie 1, l'autorisation de l'Agence nationale de sécurité du médicament et des produits de santé (ANSM).

#### Les recherches sur données existantes et les méthodologies de référence

Une étude reposant exclusivement sur la réutilisation de dossiers existants, sans intervention auprès des personnes, relève en général des recherches n'impliquant pas la personne humaine. Le responsable du traitement examine les formalités prévues par la loi Informatique et Libertés : conformité à une méthodologie de référence (MR) homologuée par la CNIL ou, à défaut et hors exception, autorisation de la CNIL après avis du comité éthique et scientifique pour les recherches, les études et les évaluations dans le domaine de la santé (CESREES). Pour une RIPH, l'avis favorable du CPP ne dispense pas des formalités relatives aux données. Le consentement à participer à une recherche n'est pas nécessairement la base légale du traitement au sens du RGPD.

À titre de repères, la MR-001 vise notamment des recherches avec recueil du consentement, la MR-003 certaines recherches reposant sur l'information et la non-opposition, la MR-004 certaines réutilisations de données. Le type de recherche ne suffit pas à choisir : il faut comparer le protocole à toutes les conditions de la méthodologie en vigueur — données, durées, information, sécurité, destinataires. Le responsable déclare sa conformité à la méthodologie retenue auprès de la CNIL et documente chaque étude dans son registre. Pour la MR-004, il inscrit aussi le projet dans le répertoire public avant son démarrage.

#### SNDS, Plateforme des données de santé et espace européen

Le système national des données de santé (SNDS), créé par la loi du 26 janvier 2016 et élargi en 2019, réunit notamment les remboursements de l'Assurance maladie, le PMSI et les causes médicales de décès : il éclaire le devenir des patients après leur sortie. Pour l'apparier à une cohorte ou à un entrepôt hospitalier, l'équipe vérifie la voie d'accès applicable au projet, le référentiel de sécurité et le circuit autorisé des identifiants. Un accès à l'entrepôt ne donne pas le droit de procéder à un tel rapprochement. La Plateforme des données de santé (*Health Data Hub*) sert de guichet pour les demandes d'accès sur projet et tient le répertoire public des projets.

Le règlement (UE) 2025/327 sur l'espace européen des données de santé change d'échelle. Chaque État membre désigne des organismes responsables de l'accès aux données de santé, qui délivrent des autorisations pour des finalités énumérées et ouvrent les données dans des environnements de traitement sécurisés ; les détenteurs de données, dont les hôpitaux, décrivent leurs jeux de données et les fournissent à la demande, et les personnes peuvent s'opposer à l'usage secondaire. En vigueur depuis mars 2025, le texte s'applique par étapes, l'essentiel de l'usage secondaire étant attendu vers la fin de la décennie (calendrier et désignation française à vérifier). Documenter dès maintenant ses jeux de données, leur qualité et leurs conditions d'accès prépare l'échéance.

#### Informer et rendre l'opposition effective

L'information générale dès l'admission — livret d'accueil, affichage, site internet — prépare l'information propre à chaque étude. Un portail de transparence ne remplace pas, à lui seul, l'information individuelle requise : toute dérogation doit être justifiée et documentée. Pour rendre le droit d'opposition effectif, le système d'information (SI) enregistre l'opposition et son périmètre dans des champs structurés, les propage à l'entrepôt et les vérifie à chaque extraction. Une opposition consignée dans un courrier scanné n'arrête aucune requête.

#### L'organisation de la recherche et ses outils

Dans les centres hospitaliers universitaires (CHU) et certains centres hospitaliers, la DRCI promeut les recherches institutionnelles, conduit les démarches réglementaires et contractuelles et suit budgets et vigilance ; ailleurs, l'établissement s'appuie sur le CHU de sa région ou sur un groupement interrégional de recherche clinique et d'innovation (GIRCI). Les investigateurs sont épaulés par des attachés de recherche clinique (ARC), qui organisent et contrôlent le recueil, et par des techniciens d'études cliniques (TEC), qui saisissent les données et coordonnent les visites. Leurs outils forment un système d'information à part entière : cahiers d'observation électroniques (eCRF, pour *electronic case report form*), souvent fournis par le promoteur, logiciels de gestion des essais, outils de randomisation.

Trois contacts avec le DPI demandent de l'attention. L'ARC du promoteur, extérieur à l'établissement, vérifie l'eCRF contre le dossier source : il lui faut un compte nominatif limité aux patients inclus et à la durée de l'étude, journalisé, jamais un compte générique (voir {{ch:iam}}). La double saisie du DPI vers l'eCRF coûte du temps et des erreurs : le préremplissage, fondé sur les standards d'interopérabilité (voir {{ch:interoperabilite}}) et sur ceux du consortium CDISC (*Clinical Data Interchange Standards Consortium*), la réduit si chaque correspondance est validée et tracée. Enfin, l'inclusion dans un essai doit être visible dans le dossier : un traitement expérimental ou une levée d'insu en urgence concernent toute l'équipe.

#### La qualité des données réutilisées

Une donnée produite pour soigner ou facturer ne devient pas une donnée de recherche par simple extraction. Le codage PMSI suit les règles de financement : un diagnostic sans effet sur la valorisation est moins souvent codé, et les consignes changent d'une année à l'autre. Les données manquantes ne le sont pas au hasard : un patient grave a plus de mesures qu'un patient stable. Un changement de logiciel crée des ruptures de série invisibles dans la base. Un profil des données — complétude par variable, période et unité, valeurs aberrantes, doublons — et la relecture d'un échantillon de dossiers avec un clinicien et le DIM évitent de publier un artefact. Quant à la sécurité, environnement cloisonné, pseudonymisation, accès limités et sorties contrôlées s'appliquent comme le décrit la section suivante ; les partenaires extérieurs travaillent dans cet environnement ou reçoivent des résultats agrégés, jamais des fichiers.

#### Qualifier un projet : synthèse et cas

| Projet | Cadre à examiner | Point de contrôle avant de commencer |
|---|---|---|
| Essai clinique de médicament | Règlement (UE) n° 536/2014 | Autorisation de l'essai selon la procédure européenne |
| Investigation clinique de dispositif | Règlement (UE) 2017/745 et droit national | Vérifier le marquage, la destination, le protocole et la procédure applicable |
| RIPH de catégorie 1 | Régime national | Avis favorable du CPP et autorisation de l'ANSM |
| RIPH de catégorie 2 ou 3 | Régime national | Avis favorable du CPP ; consentement ou non-opposition selon la catégorie |
| Étude rétrospective sur dossiers | Réutilisation de données | Examiner le champ de la MR-004 et les autres voies possibles |
| Étude sur un EDS | Gouvernance de l'EDS et régime de l'étude | Distinguer accord d'accès à l'EDS et formalités propres au projet |
| Appariement avec le SNDS | Règles d'accès au SNDS | Vérifier le périmètre des données et la procédure d'appariement autorisée |

Les lignes peuvent se cumuler. Dans chaque cas, le responsable du traitement documente séparément les formalités relatives aux données. L'exception pour une étude interne est étroite : elle suppose notamment que les données recueillies pour le suivi des patients soient utilisées par les professionnels assurant ce suivi, pour leur usage exclusif. Le simple fait que les chercheurs travaillent dans le même hôpital ne suffit pas.

**Scénario fictif.** Une équipe d'orthopédie du Centre hospitalier des Alizés (CHA) veut étudier le délai entre l'arrivée aux urgences et l'intervention chez les plus de 75 ans opérés d'une fracture du fémur au cours des cinq dernières années. L'interne demande à la DSI un tableur avec noms, dates de naissance et comptes rendus opératoires. Avec l'aide de la DRCI, l'équipe précise la population et les variables nécessaires : une tranche d'âge et un délai calculé suffisent, sans nom ni compte rendu en texte libre. Le projet repose exclusivement sur des données existantes de l'entrepôt du GHT.

Le comité de l'entrepôt examine le protocole. Le CHA, responsable du traitement dans cet exemple, documente la conformité de l'étude à la MR-004 avec l'appui du DPO, organise l'information des personnes et inscrit le projet au répertoire public. L'extraction écarte les patients opposés ; la table pseudonymisée reste dans l'espace d'analyse. L'heure d'entrée au bloc manque pour près d'un séjour sur cinq avant la migration du logiciel de bloc. Plutôt que de la confondre avec l'heure d'induction anesthésique, l'équipe restreint l'analyse principale à la période où l'horodatage est fiable et documente cette limite.

### Protéger la confidentialité des analyses

#### Pseudonymiser n'est pas anonymiser

Une donnée pseudonymisée demeure personnelle tant qu'une réidentification reste possible par des moyens raisonnables, via la table de correspondance ou par croisement. L'anonymisation suppose l'impossibilité d'isoler un individu, de relier des enregistrements concernant la même personne et d'en déduire une information nouvelle : ce sont les trois critères retenus par les autorités européennes de protection des données. Dates précises, commune, âge exact, diagnostic rare ou profession sont des quasi-identifiants : aucun ne désigne seul une personne, leur combinaison le fait souvent. Le texte libre est le cas le plus difficile, car il cite proches, lieux et employeurs.

#### Petits effectifs et recoupements

Une statistique agrégée peut révéler une personne : « un patient de 15 ans hospitalisé sans consentement, domicilié dans telle commune, en mars » est identifié par tous ceux qui le connaissent. Les règles de diffusion fixent donc un seuil sous lequel un effectif n'est pas publié ; les seuils pratiqués se situent couramment entre 5 et 11, et le choix se fait avec le DPO selon la sensibilité et le public. Si le total d'une ligne est publié, une cellule masquée se déduit par soustraction, d'où le masquage secondaire ; deux publications sur des périmètres voisins créent le même risque par différence.

| Technique | Principe | Limite |
|---|---|---|
| Masquage primaire | Ne pas publier sous le seuil | Insuffisant si totaux publiés |
| Masquage secondaire | Masquer une autre cellule | Perte d'information |
| Regroupement | Classes d'âge, trimestres | Lisibilité réduite |
| Arrondi, bruit | Perturber les valeurs | Totaux incohérents |
| Contrôle de sortie | Revue humaine avant diffusion | Coût, délai |

La santé mentale cumule les facteurs de risque : petites structures, mesures rares comme les soins sur décision du représentant de l'État, mineurs ; un territoire insulaire, où chacun se connaît, accentue l'effet. Un chef de pôle peut voir des effectifs fins pour organiser son activité, mais un tableau présenté au conseil de surveillance respecte les seuils.

#### Exemple : un taux qui protège les petits effectifs

Le code suivant, limité à la bibliothèque standard, calcule le taux de rendez-vous non honorés par CMP selon la fiche ci-dessus, puis applique les règles de diffusion. Le premier bloc compte numérateurs et dénominateurs.

```python
from collections import Counter
from dataclasses import dataclass

SEUIL = 11  # à fixer avec le DPO : aucun effectif publié entre 1 et 10


@dataclass(frozen=True)
class RendezVous:
    cmp: str
    statut: str  # "honore", "non_honore" ou "annule"


def compter(rdvs: list[RendezVous]) -> dict[str, tuple[int, int]]:
    """Numérateur et dénominateur par CMP, selon la fiche d'indicateur."""
    eligibles = Counter(r.cmp for r in rdvs if r.statut != "annule")
    absents = Counter(r.cmp for r in rdvs if r.statut == "non_honore")
    return {cmp: (absents[cmp], n) for cmp, n in eligibles.items()}
```

Le second bloc masque les cellules sous le seuil, ajoute un masquage secondaire lorsqu'une seule ligne est masquée alors que le total est publié, et formate avec la virgule décimale.

```python
def a_masquer(num: int, den: int) -> bool:
    return 0 < num < SEUIL or den < SEUIL


def formater(num: int, den: int) -> str:
    taux = f"{100 * num / den:.1f}".replace(".", ",")
    return f"{num}/{den} ({taux} %)"


def publier(comptes: dict[str, tuple[int, int]]) -> dict[str, str]:
    masques = {c for c, (n, d) in comptes.items() if a_masquer(n, d)}
    if len(masques) == 1 and len(comptes) > 1:
        # Masquage secondaire : sinon, total moins les autres lignes = cellule.
        autres = {c: v for c, v in comptes.items() if c not in masques}
        masques.add(min(autres, key=lambda c: autres[c][1]))
    lignes = {
        c: "masqué (< seuil)" if c in masques else formater(n, d)
        for c, (n, d) in sorted(comptes.items())
    }
    total_n = sum(n for n, _ in comptes.values())
    total_d = sum(d for _, d in comptes.values())
    lignes["Total"] = formater(total_n, total_d)
    return lignes
```

Un jeu fictif vérifie le comportement.

```python
VOLUMES = {  # non honorés, honorés, annulés (données fictives)
    "CMP Nord": (18, 160, 12),
    "CMP Ouest": (25, 210, 9),
    "CMP Sud": (4, 35, 3),
}

rdvs: list[RendezVous] = []
for cmp, (absents, honores, annules) in VOLUMES.items():
    rdvs += [RendezVous(cmp, "non_honore")] * absents
    rdvs += [RendezVous(cmp, "honore")] * honores
    rdvs += [RendezVous(cmp, "annule")] * annules

for cmp, valeur in publier(compter(rdvs)).items():
    print(f"{cmp:<10} {valeur}")
```

```text
CMP Nord   masqué (< seuil)
CMP Ouest  25/235 (10,6 %)
CMP Sud    masqué (< seuil)
Total      47/452 (10,4 %)
```

Le CMP Sud est masqué parce que ses quatre absences sont sous le seuil ; le CMP Nord l'est par masquage secondaire, sans quoi le total moins la ligne du CMP Ouest révélerait le CMP Sud. Seul leur cumul, 22 sur 217, reste déductible, et il dépasse le seuil. Une version de production traiterait aussi les tableaux à double entrée, où le masquage secondaire porte sur lignes et colonnes.

#### Environnements, accès et exports

L'accès aux données d'analyse s'attribue au besoin d'en connaître et se revoit périodiquement (voir {{ch:iam}}). Développement et recette utilisent des données fictives ou dûment protégées, jamais une copie brute de la production sur un serveur moins surveillé. Les exports individuels restent l'exception, tracés et limités dans le temps : le tableur nominatif posé sur le bureau d'un poste partagé demeure l'une des fuites les plus banales. Les accès aux espaces d'analyse se journalisent comme les accès aux dossiers (voir {{ch:traces-journalisation}}).

> **ATTENTION** — « Sans nom » ne signifie pas « anonyme ». Une extraction qui conserve date de naissance, commune et dates de séjour permet souvent de retrouver une personne en quelques minutes : traitez-la comme une donnée de santé identifiante.

### Informatique décisionnelle et pilotage médico-économique

L'informatique décisionnelle — la *business intelligence* des anglophones — désigne les outils et l'organisation qui transforment les données de production en information de gestion. Les principes de la chaîne de production décrits plus haut s'y appliquent ; cette section en présente l'architecture, les usages médico-économiques et la gouvernance.

#### Une architecture en couches

Les sources sont les applications de production : GAM, DPI, recueil PMSI, gestion économique et financière (GEF), paie et gestion des temps et des activités (GTA), gestion des lits. Des traitements d'extraction, de transformation et de chargement (ETL, pour *extract, transform, load*) les versent chaque nuit dans un entrepôt décisionnel, puis dans des magasins de données (*data marts*) thématiques.

```text
Sources : GAM, DPI, PMSI, GEF, paie et GTA, gestion des lits
  -> extraction, transformation, chargement (ETL ou ELT), journalisés
  -> zone de préparation : copies brutes historisées, contrôles de volume
  -> entrepôt décisionnel : données intégrées, référentiels communs
  -> magasins de données : activité, finances, ressources humaines, qualité
  -> restitution : tableaux de bord, rapports, analyses libres
```

Dans la variante ELT (*extract, load, transform*), on charge d'abord les données brutes puis on les transforme dans la plateforme cible : l'historique reste disponible et une règle corrigée se rejoue sur le passé, à condition que les transformations soient des scripts versionnés. Chaque chargement se journalise — volumes, rejets, durée — et un échec doit se voir : un tableau de bord qui affiche sans prévenir les chiffres de l'avant-veille trompe davantage qu'une page vide. Le décisionnel est en général classé différable dans le plan de continuité (voir {{ch:pca-pra}}), ce qui suppose que le pilotage au jour le jour, comme la gestion des lits, ne dépende pas de lui.

L'entrepôt décisionnel de gestion et l'entrepôt de données de santé partagent des techniques, pas des finalités.

| Critère | Entrepôt décisionnel de gestion | Entrepôt de données de santé |
|---|---|---|
| Finalité | Gestion, pilotage, dialogue de gestion | Recherche, études, évaluation |
| Données | Séjours, actes, finances, effectifs | Données cliniques détaillées, textes, résultats |
| Granularité habituelle | Séjour, unité, mois | Patient, événement, document |
| Utilisateurs | Direction, pôles, contrôle de gestion, DIM | Équipes de projets autorisés |
| Cadre | Traitement de gestion inscrit au registre | Référentiel CNIL ou autorisation, formalités par étude |
| Instance clé | Comité des indicateurs | Comité scientifique et éthique |

Les deux peuvent partager une plateforme et des flux d'alimentation, jamais les droits d'accès : le contrôleur de gestion n'a pas à lire de comptes rendus, et une étude conduite depuis l'entrepôt de gestion contournerait le comité de l'EDS.

#### Référentiel de structure et dictionnaire de données

Tout chiffre décisionnel s'appuie sur le référentiel de structure : entités juridiques et géographiques identifiées dans le fichier national des établissements sanitaires et sociaux (FINESS), pôles, services, unités fonctionnelles (UF), unités médicales du PMSI, centres de responsabilité, sections d'analyse comptables, lits et places, chacun avec ses dates d'effet. Qu'une UF change de pôle en juillet ou qu'un service se scinde, et un référentiel sans historique recalcule toute l'année sur la nouvelle organisation : les comparaisons deviennent fausses. Ce référentiel a un propriétaire, souvent la direction des finances avec le DIM, une procédure de modification et un calendrier ; GAM, GEF et paie en consomment les mêmes codes. Le dictionnaire de données décrit chaque table et chaque champ de l'entrepôt, sa source et ses règles de transformation, en s'appuyant sur les fiches de donnée présentées plus haut.

#### Le pilotage médico-économique

La comptabilité analytique hospitalière répartit les charges de la comptabilité générale sur des sections d'analyse — cliniques, médico-techniques, logistiques et générales —, puis déverse les sections de soutien vers les sections cliniques au moyen d'unités d'œuvre : journée, repas, kilo de linge, acte pondéré. L'établissement en transmet chaque année une synthèse à l'ATIH au titre du retraitement comptable (modalités à vérifier ; pour le cadre budgétaire, voir {{ch:financement-cout-complet}}). Le compte de résultat analytique (CREA) par pôle rapproche des charges directes et indirectes les recettes attribuables : valorisation des séjours et des actes, dotations. C'est un support de dialogue, non un verdict : une activité structurellement déficitaire peut relever d'une mission de service public.

Lorsque l'établissement est organisé en pôles, le contrat de pôle fixe objectifs, moyens, indicateurs et délégations de gestion, et le tableau de bord de pôle en suit l'exécution chaque mois (cadre réglementaire à vérifier). À l'échelle nationale, l'étude nationale de coûts (ENC), conduite par l'ATIH auprès d'un échantillon d'établissements volontaires, mesure des coûts par séjour qui éclairent la construction des tarifs ; y participer suppose de rattacher au séjour médicaments, dispositifs et actes, bon test de maturité du SI. Des outils publics, comme la plateforme ScanSanté de l'ATIH ou Hospi Diag de l'Agence nationale d'appui à la performance des établissements de santé et médico-sociaux (ANAP), restituent des indicateurs d'activité, de qualité, de ressources humaines et de finances comparables entre établissements (périmètres et dénominations à vérifier) ; fondés sur des données consolidées d'une ou deux années antérieures, ils éclairent la stratégie plus que le pilotage du mois.

| Indicateur | Définition | Source | Piège d'interprétation |
|---|---|---|---|
| Durée moyenne de séjour (DMS) | Journées rapportées aux séjours d'un périmètre donné | PMSI, GAM | Séjours de zéro jour, séances et mutations inclus ou non |
| Indice de performance de la DMS (IP-DMS) | Journées réalisées rapportées aux journées attendues si chaque séjour avait la DMS nationale de son groupe homogène de malades (GHM) | PMSI, référentiels nationaux | Un indice élevé peut refléter un aval saturé, non une équipe lente |
| Taux d'occupation | Journées réalisées rapportées aux journées-lits disponibles | Gestion des lits, GAM | Lits installés ou ouverts, heure de comptage, lits supplémentaires |
| Case-mix | Répartition des séjours par GHM et niveau de sévérité | PMSI | Codage et versions de classification changent le profil sans changer l'activité |
| Valorisation | Recettes estimées des séjours et actes aux tarifs en vigueur | PMSI, facturation | Mois non clos, séjours non codés, tarifs révisés en cours d'année |
| Délai de facturation | Délai entre la sortie et l'émission de la facture | GAM, facturation | Une moyenne qui masque les dossiers bloqués |
| Résultat analytique de pôle | Recettes attribuables moins charges du pôle | CREA | Clés de répartition des charges indirectes |

La production de ces données — codage, groupage, facturation, valorisation — est décrite dans {{ch:activite-facturation-supports}}.

#### Gouverner le décisionnel

Un catalogue d'indicateurs recense chaque chiffre publié avec sa fiche, son propriétaire métier, son statut — en projet, certifié, retiré — et ses usages. « Une seule version de la vérité » ne signifie pas un indicateur unique pour tout, mais une règle : un nom, une définition ; deux calculs différents ne portent jamais le même nom. Certifier un chiffre, c'est l'avoir recalculé et fait relire par son propriétaire et par le DIM ; seul un chiffre certifié va au directoire, à la commission médicale d'établissement (CME) ou à la tutelle.

L'analyse en libre-service rend l'exploration accessible aux pôles et soulage la DSI ; elle s'appuie sur des magasins certifiés et sur une couche sémantique où les règles métier sont codées une seule fois, et ses résultats restent « exploratoires » tant qu'ils ne sont pas certifiés. L'export vers un tableur est le point faible récurrent : le chiffre perd sa source et sa date, se recalcule à la main, circule par messagerie et, s'il contient des séjours, devient une fuite potentielle (voir la section « Protéger la confidentialité des analyses »). Un export répété chaque mois mérite de devenir un rapport.

> **ASTUCE** — Faites figurer sur chaque restitution un cartouche : source, date d'extraction, version de la fiche, statut certifié ou exploratoire. Un chiffre sans cartouche ne se présente pas en instance.

**Scénario fictif.** Au directoire du CHA, la directrice des finances présente une durée moyenne de séjour de 5,6 jours pour le pôle de médecine, en baisse ; le président de la CME cite 7,1 jours et un IP-DMS de 1,08, tirés d'une note du DIM, qui suggèrent des séjours trop longs. La séance s'enlise. L'analyse révèle deux définitions : le contrôle de gestion calcule depuis la GAM, inclut les séjours de zéro jour et rattache chaque séjour à l'unité de sortie ; le DIM part du PMSI, hors séances et séjours de zéro jour. Un groupe réunissant finances, DIM et DSI tranche : « DMS » désigne désormais le calcul PMSI, certifié ; celui de la GAM, utile au suivi quotidien, devient la « durée moyenne de présence », avec sa propre fiche. Le catalogue démarre avec quinze indicateurs, chacun doté d'un propriétaire. Trois mois plus tard, le débat porte enfin sur le fond : l'indice tient surtout aux patients qui attendent une place en soins médicaux et de réadaptation, et la réponse passe par un partenariat avec l'aval du GHT plutôt que par un reproche aux équipes.

### Tableaux de bord et pilotage de portefeuille

#### Trois niveaux de tableau de bord

Un tableau de bord se conçoit pour un destinataire, un rythme et un type de décision. Mélanger sur le même écran les lits disponibles à 14 h et l'avancement du schéma directeur produit un outil que personne n'utilise vraiment.

| Niveau | Destinataire | Rythme | Exemples |
|---|---|---|---|
| Stratégique | Directoire, conseil | Trimestriel | File active, délais d'accès |
| Tactique | Bureau de pôle | Mensuel | Occupation, délais CMP |
| Opérationnel | Unité, gestion des lits | Quotidien | Lits libres, attente aux urgences |
| Service numérique | Comité SI | Mensuel | Disponibilité, flux en erreur |

Quelques règles évitent la plupart des déceptions : cinq à dix indicateurs par tableau, des tendances plutôt que des valeurs isolées, la distribution plutôt que la seule moyenne pour les délais, la date d'extraction, la version de la fiche et les limites connues visibles à côté du chiffre.

#### De l'indicateur à l'amélioration

Un indicateur déclenche une question, pas une conclusion. Si le taux d'absence augmente, il faut examiner définitions, mode de contact, saisonnalité et pratiques de saisie avant d'attribuer une cause. Dès qu'un indicateur devient un objectif assorti d'enjeux, les comportements s'adaptent à la mesure : un délai de premier rendez-vous s'améliore parce qu'un bref entretien d'accueil est désormais compté comme tel. La parade consiste à suivre des indicateurs qui se surveillent mutuellement et à écouter les équipes mesurées.

Un service numérique se mesure avec la même rigueur. Disponible 99 % du temps sur 30 jours, il cumule environ 7 h 12 min d'indisponibilité si la mesure couvre toutes les heures ; le chiffre ne dit rien de la répartition des coupures, ni de leur effet à 3 h ou pendant la visite du matin. On y ajoute incidents perçus, délais de rétablissement, flux en erreur et recours au mode dégradé (voir {{ch:achats-exploitation}}).

#### Piloter le portefeuille de projets

Le portefeuille applique au SI la discipline de l'indicateur. Chaque projet a une fiche : objectif, sponsor, bénéfices mesurables, coût complet, risques, dépendances, échéance, critères d'arrêt. Le comité compare les demandes à la capacité réelle des équipes ; un projet réglementaire urgent peut en déplacer un autre si la décision est explicite. Une revue des bénéfices quelques mois après la mise en service vérifie que l'indicateur visé a bougé, et conduit parfois à retirer une fonction ou une extraction inutilisée : chaque flux supprimé est aussi une surface d'exposition en moins.

### Cas fictif : le délai d'accès aux CMP

**Scénario fictif — Mangot-Vulcin.** La direction veut présenter au conseil de surveillance le délai d'accès aux CMP adultes. Une première extraction de l'agenda affiche un délai moyen de 21 jours entre demande et premier rendez-vous ; les équipes contestent aussitôt ce chiffre, éloigné de ce qu'elles vivent au téléphone. La cheffe de projet suspend la diffusion et réunit un cadre par CMP, un médecin du DIM, une secrétaire médicale et le contrôle de gestion. Trois problèmes apparaissent. Dans un CMP, la demande n'est saisie qu'au moment où un rendez-vous est proposé, les demandes en attente restant sur un cahier : le délai y est invisible. Le « premier rendez-vous » mélange évaluation infirmière téléphonique et première consultation médicale. Enfin, la moyenne masque une distribution étalée : la plupart des personnes sont vues en moins de deux semaines, une minorité attend plus de trois mois.

Le groupe réécrit la fiche : date de demande saisie dès le premier contact, deux délais distincts, médiane et part des attentes de plus de six semaines, extraction à M+10 jours. Le DPO valide seuil de 11, regroupement des mineurs et absence de ventilation par commune. Trois mois plus tard, la part d'attente longue est nettement plus élevée dans un CMP privé de médecin depuis plusieurs semaines ; le bureau de pôle redéploie une demi-journée de consultation et organise un rappel des personnes en attente. Effet durable : parce que l'indicateur est discuté chaque mois, la saisie des demandes s'est améliorée partout, et le cahier a disparu sans consigne.

### Erreurs fréquentes et liste de contrôle

- **Le tableau de bord avant la question** — Visualiser ce qui est disponible, puis chercher à qui cela pourrait servir.
- **La moyenne seule** — Résumer un délai par une moyenne qui masque précisément les attentes longues.
- **La comparaison sans définition commune** — Classer des services qui n'appliquent pas la même version de la fiche.
- **La correction dans l'entrepôt** — Rectifier en aval, créer deux vérités et priver les équipes de retour.
- **« Sans nom, donc anonyme »** — Diffuser extractions pseudonymisées et petits effectifs comme s'ils étaient sans risque.
- **L'indicateur devenu cible** — Attacher des enjeux forts à un chiffre unique, qui s'améliore sans que la réalité change.
- **Deux chiffres sous un même nom** — Présenter en instance des indicateurs homonymes calculés différemment, faute de catalogue et de certification.
- **L'export pour une étude** — Extraire du DPI un fichier nominatif pour une recherche, sans qualification par la DRCI ni formalité, et sans écarter les patients opposés.

Avant de publier un indicateur :

- [ ] La question, le décideur et le seuil d'action sont écrits.
- [ ] La fiche est versionnée, validée par les équipes mesurées et accessible depuis le tableau de bord.
- [ ] L'indicateur figure au catalogue avec un propriétaire et un statut, certifié ou exploratoire.
- [ ] La source d'autorité, la date d'extraction et le degré de consolidation sont affichés.
- [ ] Le calcul a été vérifié à la main sur un échantillon de dossiers.
- [ ] Finalité, base légale, destinataires et règles de diffusion ont été validés avec le DPO.
- [ ] Les limites connues accompagnent le chiffre, et une date de revue est fixée.

Avant de réutiliser des données de soins pour une étude :

- [ ] Le régime de la recherche et les formalités relatives aux données sont documentés séparément, avec l'appui de la DRCI et les conseils du DPO.
- [ ] L'étude est inscrite au registre et rendue publique lorsque c'est requis ; les oppositions sont exclues automatiquement.
- [ ] Les données restent dans un environnement d'analyse sécurisé, d'où ne sortent que des résultats agrégés et contrôlés.

### En résumé

- Passer du soin au pilotage change la finalité : c'est un traitement distinct, avec base légale, destinataires et durée.
- Un indicateur répond à une question de décision ; sa fiche versionnée fixe numérateur, dénominateur, exclusions, période, source et règles de diffusion.
- La chaîne de production exige provenance, reproductibilité et un responsable par étape, à commencer par le référent de donnée.
- Chaque donnée se décrit dans une fiche ; sa qualité se contrôle par dimensions et se corrige à la source.
- Le DIM apporte l'expertise du PMSI et du RIM-P ; ses données restent couvertes par le secret médical.
- Un entrepôt de données de santé repose sur le cadre de la CNIL, une gouvernance capable de refuser et des sorties agrégées contrôlées.
- Une recherche autorisée n'ouvre pas tous les accès : le responsable du traitement vérifie les formalités propres aux données et rend l'opposition des patients effective dans le SI.
- Pseudonymiser n'est pas anonymiser ; les petits effectifs se protègent par seuil, masquage secondaire et regroupement.
- Le décisionnel repose sur des chargements journalisés, un référentiel de structure historisé et un catalogue d'indicateurs certifiés : un nom, une définition.
- Un tableau de bord sert un destinataire et un rythme, montre distributions et limites, et ses indicateurs se retirent lorsqu'ils ne servent plus.
