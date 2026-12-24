## Préface

Un système d'information hospitalier n'est pas un catalogue de logiciels. C'est la capacité d'un établissement à accueillir une personne, à la reconnaître sans erreur, à documenter ce qui est décidé pour elle, à coordonner les professionnels qui s'en occupent, à rendre compte de son activité et à continuer de soigner lorsque le réseau tombe, qu'un rançongiciel chiffre les serveurs ou qu'un cyclone coupe les liaisons. Cette capacité repose sur des applications, mais aussi sur des règles, des référentiels, des contrats, des compétences et des décisions. Elle se conçoit, se pilote et se protège : d'où le titre de cet ouvrage.

Pendant longtemps, ces trois verbes ont été confiés à des mondes distincts. La conception relevait des projets et des éditeurs, le pilotage de la direction et des tutelles, la sécurité de quelques techniciens consultés en fin de parcours, quand ils l'étaient. Les crises des dernières années ont montré le prix de cette séparation : un hôpital dont le système d'information est paralysé ne perd pas seulement des fichiers, il déprogramme des interventions, réoriente des patients et revient au papier pendant des semaines. Ce livre tient les trois verbes ensemble, du parcours de soins jusqu'à la cellule de crise.

### Pourquoi une deuxième édition

La première édition était un manuscrit de travail. Elle posait une méthode — partir des parcours, distinguer le fait de l'hypothèse, gouverner avant d'acheter, mesurer ce qui compte — et l'illustrait par un cas d'étude en santé mentale. Elle restait cependant légère : un ouvrage principal et un complément généraliste totalisant une vingtaine de milliers de mots, des chapitres de quelques pages, un seul chapitre pour la sécurité et un autre pour la continuité d'activité. Confrontée au terrain, elle laissait le lecteur au milieu du gué : la démarche était juste, mais il manquait les ordres de grandeur, les textes, les dispositifs techniques et les livrables qui permettent de passer de l'intention à la décision.

Cette édition comble ces manques sur trois plans.

- **Trois parties consacrées à la sécurité** — Les fondamentaux, la stratégie et l'organisation, puis treize grands projets, de la continuité d'activité à la gestion de crise. Une partie supplémentaire traite de l'économie de la sécurité, de l'externalisation et du passage à l'échelle des groupements hospitaliers de territoire (GHT).
- **Des chapitres applicatifs approfondis** — Identité, dossier patient, plateaux techniques, facturation, interopérabilité, infrastructures, données et intelligence artificielle disposent chacun d'un chapitre complet, avec scénarios, tableaux de décision et, lorsque cela aide, du code.
- **Des annexes opérationnelles** — Principaux textes, organisation d'une cellule de crise et fiches réflexes, cartographie applicative type, tableau de bord de sécurité, métriques de risque, affiche de bonnes pratiques, trames de travail et exercices corrigés.

L'intention, elle, n'a pas changé. Ce livre ne décrit pas un hôpital idéal ; il propose une façon de raisonner, d'arbitrer et de vérifier, applicable à un établissement de santé mentale comme à un centre hospitalier de court séjour, à un établissement isolé comme à un groupement. Chaque chapitre cherche à répondre aux trois questions que se pose un décideur pressé : de quoi s'agit-il, que faut-il faire en premier, et comment saura-t-on que cela fonctionne ?

### À qui s'adresse ce livre

L'ouvrage s'adresse d'abord à ceux qui font vivre le SIH au quotidien : directeurs des systèmes d'information (DSI) et leurs équipes, responsables de la sécurité des systèmes d'information (RSSI), délégués à la protection des données (DPO), chefs de projet applicatifs et d'infrastructure. Il s'adresse aussi à ceux qui en décident ou en dépendent : directeurs d'établissement et directeurs fonctionnels, présidents et membres de commission médicale d'établissement (CME), médecins et équipes soignantes, professionnels du département d'information médicale (DIM), responsables qualité et gestion des risques, cadres de santé, ingénieurs biomédicaux. Il est enfin conçu comme un support de formation pour les étudiants de l'École des hautes études en santé publique (EHESP), des masters de systèmes d'information en santé et des écoles d'ingénieurs qui préparent aux métiers du numérique en santé.

Aucune compétence en programmation n'est requise. Les extraits de code, peu nombreux, illustrent un calcul ou un contrôle (indicateur, empreinte de sauvegarde, revue de droits) et peuvent être sautés sans perdre le fil. À l'inverse, aucune connaissance clinique n'est supposée : les notions de soin nécessaires sont expliquées à leur première apparition. Ce livre n'est ni un traité juridique, ni un manuel de soins, ni un comparatif de produits ; il ne nomme d'ailleurs aucun éditeur de logiciel hospitalier et ne cite que des standards et des outils ouverts.

### Organisation du livre

Le livre comprend huit parties, une conclusion, des annexes et un lexique des sigles.

La partie I, « Comprendre le système d'information hospitalier », pose les notions ({{ch:sih-fondamentaux}}) et l'histoire du domaine ({{ch:histoire-informatique-securite}}), puis présente les acteurs, les parcours, la cartographie et l'architecture technique. La partie II, « Gouverner, financer et conduire le SIH », traite de la gouvernance ({{ch:gouvernance-moa-moe}}), de la maturité, du coût complet, du schéma directeur, des projets et de l'exploitation. La partie III, « Applications, données et interopérabilité », parcourt les domaines fonctionnels, de l'identité ({{ch:identite-admissions}}) à l'intelligence artificielle.

Les trois parties suivantes forment le cœur sécurité de l'ouvrage. La partie IV, « Fondamentaux de la sécurité du SI de santé », établit le vocabulaire du risque ({{ch:dicp-risque}}), le cadre juridique, le corpus normatif, la cryptographie et l'authentification. La partie V, « Stratégie, organisation et management de la sécurité », explique comment bâtir une stratégie ({{ch:strategie-securite}}), positionner le RSSI, conduire un système de management et apprécier les risques. La partie VI, « Les grands projets de sécurité », la plus volumineuse, décrit treize projets, du plan de continuité ({{ch:pca-pra}}) à la gestion de crise ({{ch:incidents-crise}}), selon une trame commune : cadrage, démarche, dispositifs, droit, coûts, externalisation, territoire.

La partie VII, « Économie, domaines connexes et territoire », chiffre la sécurité ({{ch:aspects-financiers-securite}}), sécurise achats, projets et externalisation, puis change d'échelle avec les GHT. La partie VIII, « Le cas Mangot-Vulcin dans la durée », rassemble les fils autour d'un cas complet ({{ch:cas-fil-rouge}}), d'une feuille de route et d'un regard sur la sécurité à travers le temps. Les annexes fournissent les principaux textes ({{ch:textes-jurisprudences}}), l'organisation d'une cellule de crise ({{ch:cellule-de-crise}}), des exemples remplis, des exercices corrigés ({{ch:trames-exercices}}) et les références ({{ch:references}}).

### Parcours de lecture

Le livre se lit dans l'ordre, mais il est conçu pour être consulté. Le tableau suivant propose sept parcours, des chapitres indispensables à ceux qui éclairent les décisions.

| Profil | Lire en priorité | Approfondir ensuite |
|---|---|---|
| Directeur | {{ch:sih-fondamentaux}}, {{ch:gouvernance-moa-moe}}, {{ch:strategie-securite}}, {{ch:incidents-crise}} | {{ch:financement-cout-complet}}, {{ch:aspects-financiers-securite}}, {{ch:ght}} |
| DSI | {{ch:cartographie-processus}}, {{ch:trajectoire-schema-directeur}}, {{ch:achats-exploitation}}, {{ch:pca-pra}} | {{ch:interoperabilite}}, {{ch:infrastructures-dm}}, {{ch:hebergement-hds-cloud}} |
| Médecin ou soignant | {{ch:parcours-travail-reel}}, {{ch:dossier-patient-medicament}}, {{ch:plateaux-techniques-urgences}} | {{ch:conduite-projet-adoption}}, {{ch:ia-innovation}}, {{ch:incidents-crise}} |
| RSSI | {{ch:dicp-risque}}, {{ch:rssi-organisation}}, {{ch:smsi}}, {{ch:appreciation-risques}} | Partie VI, {{ch:tableau-de-bord-securite}} |
| Chef de projet | {{ch:parcours-travail-reel}}, {{ch:conduite-projet-adoption}}, {{ch:interoperabilite}} | {{ch:domaines-connexes}}, {{ch:cas-fil-rouge}} |
| DIM et DPO | {{ch:identite-admissions}}, {{ch:donnees-pilotage}}, {{ch:cadre-juridique}} | {{ch:traces-journalisation}}, {{ch:archivage}}, {{ch:audits-conformite}} |
| Étudiant | Partie I, {{ch:dicp-risque}} | {{ch:cas-fil-rouge}}, {{ch:trames-exercices}} |

Le directeur cherche d'abord à comprendre ce qu'il gouverne et ce qu'il risque : la répartition des responsabilités, la stratégie de sécurité et ce qu'il aura à décider dans les premières heures d'une attaque, puis les ordres de grandeur financiers et les leviers d'une politique de groupement. Le DSI trouve dans la cartographie, la trajectoire et l'exploitation les outils de son pilotage courant, et dans le plan de continuité la discipline qui conditionne tous les autres projets. Le RSSI parcourt la partie VI comme un catalogue de projets structurés de la même façon, ce qui facilite la comparaison et la programmation pluriannuelle.

Le médecin ou le soignant suit les informations d'un patient, de la prescription à la restitution des résultats, puis examine ce qui change en cas de panne. Le chef de projet part du travail réel et finit par le cas fil rouge, qui applique toute la démarche à une situation unique. Le médecin du DIM étudie la qualité et les usages de l'information médicale ; le DPO y apporte son regard sur les finalités et les droits des personnes. L'étudiant suit la partie I dans l'ordre, puis s'exerce sur les cas corrigés. Les responsables qualité trouveront leurs repères dans les chapitres sur la maturité ({{ch:modeles-maturite}}) et le système de management ({{ch:smsi}}) ; les ingénieurs biomédicaux dans ceux consacrés aux dispositifs médicaux connectés ({{ch:infrastructures-dm}}) et à la sécurisation du parc ({{ch:securisation-parc}}).

### Lire par thèmes : gouvernance, architecture et usages

Le lecteur qui aborde le SIH par ses grandes questions — comment il se gouverne, comment il est construit, à quoi et à qui il sert — peut aussi le parcourir par thèmes. Entre l'introduction historique et les perspectives, les quatorze thèmes du tableau forment un parcours de formation. La dernière ligne donne accès aux outils à utiliser en atelier.

| Thème | Ce que le lecteur y trouve | Où le lire |
|---|---|---|
| Transformation et histoire du SIH | De la gestion administrative au dossier patient informatisé, jalons des politiques publiques | {{ch:introduction}}, {{ch:histoire-informatique-securite}} |
| L'hôpital et son écosystème | Missions, criticité vitale, continuité 24 heures sur 24, diversité des métiers, acteurs et attentes | {{ch:sih-fondamentaux}}, {{ch:hopital-acteurs}}, {{ch:parcours-travail-reel}} |
| Stratégie et schéma directeur | Alignement sur le projet médical, SDSI, budget, coût complet, retour sur investissement, financements nationaux | {{ch:modeles-maturite}}, {{ch:financement-cout-complet}}, {{ch:trajectoire-schema-directeur}} |
| Gouvernance et organisation | Instances, CME et directoire, place du DSI, du RSSI, du DIM et du DPO, GHT et convergence | {{ch:gouvernance-moa-moe}}, {{ch:rssi-organisation}}, {{ch:mutualisation-veille}}, {{ch:ght}} |
| Dossier patient et soins | Composantes du DPI, circuit du médicament, urgences, réanimation, bloc opératoire | {{ch:dossier-patient-medicament}}, {{ch:plateaux-techniques-urgences}} |
| Systèmes médico-techniques | RIS et PACS, biologie, anatomopathologie, télémédecine, objets connectés | {{ch:plateaux-techniques-urgences}}, {{ch:infrastructures-dm}}, {{ch:ia-innovation}} |
| Gestion administrative et facturation | Identitovigilance, mouvements, PMSI, CCAM, CIM-10, T2A, facturation | {{ch:identite-admissions}}, {{ch:activite-facturation-supports}} |
| Fonctions support | Finances, achats, logistique, ressources humaines, gestion des temps, biomédical, bâtiment | {{ch:activite-facturation-supports}}, {{ch:infrastructures-dm}} |
| Urbanisation et interopérabilité | HL7, FHIR, DICOM, IHE, moteur d'intégration, Mon espace santé, DMP, MSSanté | {{ch:cartographie-processus}}, {{ch:interoperabilite}} |
| Infrastructures et disponibilité | Hébergement sur site, cloud et hybride, HDS, haute disponibilité, PCA et PRA | {{ch:architecture-technique-osi}}, {{ch:infrastructures-dm}}, {{ch:pca-pra}}, {{ch:hebergement-hds-cloud}} |
| Données et intelligence artificielle | Entrepôts de données, informatique décisionnelle, recherche clinique, cas d'usage de l'IA | {{ch:donnees-pilotage}}, {{ch:ia-innovation}} |
| Cybersécurité | Rançongiciels, menaces persistantes, identités et accès, sensibilisation des soignants, crise et mode dégradé | {{ch:dicp-risque}}, {{ch:iam}}, {{ch:incidents-crise}} et parties IV à VI |
| Droit et conformité | RGPD et DPO, responsabilité médicale, dispositifs médicaux logiciels, hébergement | {{ch:ia-innovation}}, {{ch:cadre-juridique}}, {{ch:corpus-normatif}}, {{ch:textes-jurisprudences}} |
| Conduite de projet | Appel d'offres, choix de l'éditeur, cycle en V et agilité, risques, recette et qualification des interfaces | {{ch:conduite-projet-adoption}}, {{ch:achats-exploitation}}, {{ch:interoperabilite}}, {{ch:domaines-connexes}} |
| Changement et ergonomie | Formation, accompagnement de terrain, référents métiers, ergonomie, fatigue numérique | {{ch:parcours-travail-reel}}, {{ch:conduite-projet-adoption}} |
| Perspectives | Hôpital de demain, numérique responsable, facteurs clés de succès | {{ch:infrastructures-dm}}, {{ch:securite-a-travers-le-temps}}, {{ch:conclusion}} |
| Outils et références | Liste de contrôle du mode dégradé, matrice de risques, bibliographie et glossaire | {{ch:cellule-de-crise}}, {{ch:metriques-risques}}, {{ch:references}}, {{ch:lexique}} |

### Avertissement sur le cas d'étude

Le Centre Hospitalier Maurice Despinoy (CHMD), établissement public de santé mentale en Martinique, est associé au site de Mangot-Vulcin, au Lamentin. Le sigle « CHMV » est employé comme repère éditorial pour désigner le site et le cas d'étude, non comme une dénomination juridique vérifiée. L'auteur n'a disposé d'aucun audit interne, d'aucun schéma directeur, d'aucun inventaire des applications ni d'aucun entretien avec l'établissement. Cet ouvrage ne décrit donc pas son système d'information réel : il n'avance rien sur ses applications, ses fournisseurs, ses effectifs, son budget, son organisation, ses projets ou ses incidents. Les parcours, processus, architectures, incidents et chiffres présentés comme des scénarios sont fictifs et pédagogiques ; tout élément opérationnel doit être confirmé par l'établissement avant usage.

Pour les situations qui supposent des activités de médecine, chirurgie et obstétrique (urgences, bloc opératoire, stérilisation, laboratoire, imagerie), le livre utilise un établissement entièrement fictif, le Centre hospitalier des Alizés (CHA), de 650 lits, membre d'un « GHT fictif des Alizés » qui regroupe le CHA, un établissement de santé mentale et deux hôpitaux de proximité. Toute ressemblance avec un établissement ou un groupement existant serait fortuite. Les cyberattaques réelles évoquées ne le sont qu'à partir d'informations publiques, sans détail technique ni chiffre non établi.

Décembre 2026 est la date de l'édition, pas une garantie d'actualité du droit. Les textes, référentiels, calendriers et programmes de financement cités n'ont pas tous pu être vérifiés en ligne. Avant toute décision, consultez leur version en vigueur et confirmez leur applicabilité à l'établissement. Les montants sont des ordres de grandeur indicatifs, à recaler sur devis. Ce livre ne remplace ni un avis juridique, ni une analyse clinique, ni un audit de sécurité.

### Conventions utilisées dans ce livre

Les conventions suivantes sont utilisées tout au long de l'ouvrage :

- **Typographie** — L'*italique* signale les termes étrangers et les notions au moment de leur définition ; la `chasse fixe` désigne le code, les noms de fichiers, de commandes, de champs et de segments de messages.
- **Scénarios fictifs** — Les paragraphes qui s'ouvrent sur la mention « Scénario fictif » ou « Scénario fictif — Mangot-Vulcin » décrivent des situations inventées, construites pour transformer un principe en questions concrètes.
- **Renvois** — Les références croisées prennent la forme « chapitre N » ou « annexe A ». Les sigles sont développés à leur première occurrence et rassemblés dans le lexique final.
- **Fins de chapitre** — Chaque chapitre se termine par une section « En résumé » ; la plupart comportent aussi une section consacrée aux erreurs fréquentes et une liste de contrôle dont les cases (☐) se cochent pendant une revue.
- **Code** — Les blocs indiquent leur langage. Les extraits Python n'utilisent que la bibliothèque standard, sont annotés de types et respectent le formatage de `ruff format` ; ils illustrent un mécanisme et ne constituent pas un logiciel prêt pour la production.
- **Montants** — Les montants sont exprimés en euros (« 120 k€ », « 1,2 M€ ») et se lisent comme des ordres de grandeur.

Trois types d'encadrés ponctuent le texte :

> **NOTE** — Une précision, un rappel de contexte ou un complément utile, notamment réglementaire.

> **ASTUCE** — Un conseil pratique ou une manière de faire éprouvée sur le terrain.

> **ATTENTION** — Un piège, un risque pour les patients ou une erreur coûteuse à éviter.

### Remerciements

Ce livre doit beaucoup aux professionnels hospitaliers — soignants, cadres, informaticiens, techniciens, ingénieurs biomédicaux, archivistes, juristes — dont les questions concrètes ont orienté ses choix. Les questions qui ont guidé cette édition — « où sont les chiffres ? », « que dit le texte ? », « que fait-on dans les deux premières heures ? » — sont celles que posent chaque jour les équipes ; que celles et ceux qui les formulent en soient remerciés. Merci enfin aux agences publiques et aux communautés qui publient librement leurs doctrines, leurs guides et leurs standards, en santé, en cybersécurité, en protection des données et en interopérabilité : sans elles, un ouvrage comme celui-ci ne pourrait pas être écrit. Les erreurs qui subsistent sont celles de l'auteur ; les signalements sont bienvenus et seront intégrés aux versions suivantes du manuscrit.
