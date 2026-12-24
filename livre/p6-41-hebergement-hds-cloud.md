## Héberger des données de santé et maîtriser le cloud

Confier des données de santé à un tiers est devenu banal : dossier patient en mode SaaS, PACS mutualisé, sauvegarde externalisée, plateforme de télésanté, entrepôt de données. Chaque externalisation déplace une partie des risques techniques vers un prestataire, mais aucune ne transfère la responsabilité de l'établissement envers les patients. Le droit français encadre cette délégation depuis 2006, d'abord par un agrément ministériel, puis par une certification délivrée par des organismes accrédités, enfin par un référentiel révisé en 2024 qui fait entrer la souveraineté dans les critères. Ce chapitre retrace cette évolution, décrit la démarche de certification et ce que le client doit exiger, puis élargit au cloud : responsabilité partagée, SecNumCloud, extraterritorialité, réversibilité, GHT et contraintes insulaires. Il se clôt par une grille de choix transposable dans un cahier des charges.

### De l'agrément à la certification

#### Pourquoi un régime propre aux données de santé

L'article L1111-8 du Code de la santé publique, introduit par la loi du 4 mars 2002, pose le principe : quiconque héberge des données de santé à caractère personnel, recueillies à l'occasion d'activités de prévention, de diagnostic, de soins ou de suivi social et médico-social, pour le compte de ceux qui les produisent ou du patient lui-même, doit présenter des garanties particulières. Le législateur visait la multiplication d'acteurs techniques, étrangers au monde du soin et non soumis par nature au secret médical, qui manipulent des volumes croissants d'informations sensibles. Le RGPD impose déjà au responsable de traitement de ne recourir qu'à des sous-traitants présentant des garanties suffisantes (article 28) ; le régime HDS ajoute une vérification préalable, conduite par un tiers indépendant. Il ne se substitue ni au RGPD, ni au secret professionnel, ni à la politique de sécurité de l'établissement : c'est une brique spécialisée d'un dispositif présenté au {{ch:cadre-juridique}}.

L'enjeu est double. Juridiquement, recourir à un prestataire non certifié pour une activité qui l'exige expose les deux parties à des sanctions, y compris pénales. Opérationnellement, la certification garantit un socle commun de pratiques (gestion des accès, journalisation, continuité, incidents, sous-traitance) qui accélère l'évaluation du prestataire. Elle ne dit rien, en revanche, de l'adéquation de l'offre au besoin, de la qualité de service perçue par les soignants, de la solidité financière du fournisseur ni des habilitations que l'établissement paramétrera lui-même. Un certificat est une condition nécessaire, jamais un argument suffisant.

#### Le temps de l'agrément

Le décret n° 2006-6 du 4 janvier 2006 a organisé la première procédure. Le candidat déposait auprès du ministère chargé de la santé un dossier de demande d'agrément, instruit par les services compétents puis, à partir de 2009, par l'ASIP Santé (devenue l'ANS), et soumis aux avis de la CNIL et d'un comité d'agrément. Le dossier décrivait l'organisation de l'hébergeur, ses garanties techniques et financières, sa politique de sécurité et de confidentialité, ses modèles de contrats et les conditions de restitution des données. L'agrément, à durée limitée et renouvelable, portait sur une offre précise et non sur l'entreprise dans son ensemble.

Ce régime a fait émerger un marché d'hébergeurs spécialisés et diffusé une culture contractuelle utile. Ses limites sont apparues avec le temps : instruction jugée longue, évaluation essentiellement documentaire, difficulté à suivre l'évolution d'une offre entre deux renouvellements, inadaptation aux chaînes de sous-traitance du cloud. Le consentement exprès du patient, exigé à l'origine, était difficile à recueillir et à tracer ; la loi de modernisation de notre système de santé de 2016 l'a remplacé par une information de la personne assortie d'un droit d'opposition pour motif légitime (rédaction à vérifier dans la version en vigueur).

#### Que signifie « version 2 » dans un dossier ancien ?

Un marché peut conserver l'expression « agrément version 2 » pour désigner une évolution du dossier d'instruction envisagée ou utilisée à l'époque. Ne pas confondre cette expression avec la deuxième version du référentiel de certification HDS publiée en 2024. Classer les pièces par nature : formulaire du candidat, décision administrative d'agrément, certificat émis par un organisme accrédité, puis contrat qui délimite la prestation achetée. La présence de « v2 » sur une pièce ne permet de déduire ni le régime applicable ni le périmètre couvert.

**Scénario fictif.** Les achats retrouvent un ancien agrément dans le dossier d'un service d'archivage. Depuis sa délivrance, la société a changé de nom et confié la sauvegarde à un partenaire. La direction demande les certificats actuels des entités intervenantes, rapproche leur portée de la chaîne de prestations et conserve les anciennes pièces pour l'historique contractuel. Elle ne redépose pas le formulaire d'agrément numérique d'origine.

#### La bascule vers la certification

L'ordonnance n° 2017-27 du 12 janvier 2017 et le décret n° 2018-137 du 26 février 2018 ont substitué à l'agrément une certification, effective depuis le 1er avril 2018. L'État fixe un référentiel, des organismes certificateurs accrédités (par le COFRAC ou un organisme d'accréditation européen équivalent) auditent les hébergeurs sur pièces et sur site, et l'ANS publie la liste des hébergeurs certifiés. Le certificat est délivré pour trois ans, avec un audit de surveillance annuel, et énumère les activités couvertes. Des contrats anciens font encore référence à un agrément : ils doivent être revus.

| Période | Régime | Contrôle | Point d'attention |
| --- | --- | --- | --- |
| 2002-2006 | Principe posé par la loi | Pas encore de procédure | Consentement exprès |
| 2006-2018 | Agrément ministériel | Dossier, avis de la CNIL | Contrôle documentaire |
| Depuis 2018 | Certification HDS | Audit par un tiers accrédité | Périmètre par activité |
| Depuis 2024 | Référentiel HDS v2 | Audit, exigences renforcées | Localisation, transferts |

#### Qui est hébergeur, et de quelles activités

Le critère décisif est l'intervention d'un tiers. Un établissement qui conserve ses propres données dans ses propres salles n'est pas hébergeur au sens du CSP ; il le devient dès qu'il héberge pour le compte d'un autre producteur de données : clinique, EHPAD, centre de santé. Un éditeur qui fournit son logiciel en SaaS est hébergeur pour les activités qu'il réalise et doit s'appuyer sur des sous-traitants certifiés pour les autres. Un prestataire de télémaintenance n'est en général pas hébergeur, mais reste un sous-traitant au sens du RGPD.

Le CSP distingue six activités d'hébergement numérique (article R1111-9). Elles se répartissent entre deux périmètres : « hébergeur d'infrastructure physique » pour les sites et les matériels, « hébergeur infogéreur » pour les quatre autres activités. Avant de rédiger un marché, on vérifie dans le référentiel en vigueur les intitulés exacts et, sur le certificat de chaque prestataire, les activités effectivement couvertes.

| Activité (rédaction de 2018) | Exemple de prestation | Certificat |
| --- | --- | --- |
| Sites physiques | Salle en colocation, énergie, froid | Infrastructure physique |
| Infrastructure matérielle | Serveurs et baies dédiés | Infrastructure physique |
| Infrastructure virtuelle | Machines virtuelles (IaaS) | Infogéreur |
| Plateforme applicative | Bases de données gérées (PaaS) | Infogéreur |
| Administration et exploitation | DPI exploité en SaaS | Infogéreur |
| Sauvegarde externalisée | Copies hors site | Infogéreur |

Pour une offre SaaS, il faut donc obtenir le certificat de chaque maillon et vérifier que, mis bout à bout, ils couvrent toutes les activités réalisées. Un éditeur certifié pour l'exploitation, adossé à un IaaS certifié, forme une chaîne valide ; s'il confie la sauvegarde à un tiers non certifié, elle ne l'est plus. La chaîne se documente en annexe du contrat, avec obligation d'informer l'établissement de tout changement de sous-traitant.

> **NOTE** — Les données anonymisées sortent du champ HDS ; les données pseudonymisées restent des données personnelles. Un entrepôt alimenté par des extractions « sans nom » mais avec dates de naissance, communes et identifiants de séjour relève du régime de l'hébergement dès qu'il est confié à un tiers.

### Conduire une démarche de certification HDS

Certains établissements deviennent eux-mêmes hébergeurs : établissement support de GHT qui ouvre son dossier de soins à des partenaires extérieurs, CHU qui héberge le PACS d'établissements privés, GCS ou GRADeS qui propose des services mutualisés. Pour eux, la certification est un changement de métier.

#### Aspects managériaux

Devenir hébergeur, c'est passer d'une DSI qui rend service à des collègues à un prestataire engagé contractuellement envers des clients : conventions de service mesurées et opposables, information des clients en cas d'incident, gestion formelle des changements qui proscrit l'intervention « rapide » non tracée, séparation des rôles d'administration, astreinte réellement organisée, capacité à refuser une demande urgente qui compromettrait un engagement pris envers un autre client. La direction générale doit porter la décision, car elle engage l'établissement au-delà de ses murs et suppose des moyens durables. Un projet porté par le seul RSSI échoue presque toujours au premier audit de surveillance, faute de ressources une fois l'élan initial retombé.

Trois questions se tranchent avant de lancer le projet. Stratégique : l'établissement veut-il exercer ce métier, ou peut-il orienter ses partenaires vers un hébergeur certifié en gardant un rôle d'assistance fonctionnelle sans accès aux données ? Économique : la refacturation aux partenaires couvre-t-elle le coût complet, maintien de la certification compris ? Juridique : statut, commande publique et conventions de coopération permettent-ils de fournir ce service dans les formes requises ? Le pilotage s'organise ensuite comme celui d'un système de management de la sécurité : commanditaire de direction, chef de projet (souvent le RSSI), pilotes par processus (exploitation, sauvegarde, accès, fournisseurs), DPO et juriste pour les contrats types, revue de direction alimentée par une dizaine d'indicateurs (incidents, disponibilité, changements en échec, revues d'accès, actions correctives en retard).

#### Les étapes du projet

Le périmètre se définit en activités, en services, en sites et en personnes : trop large, il retarde la certification ; trop étroit, il faut l'étendre au premier nouveau client. L'analyse d'écarts confronte l'existant aux exigences de l'ISO/IEC 27001, dont la mise en œuvre est détaillée au {{ch:certification-iso27001}}, et aux exigences propres à l'hébergement de santé : clauses contractuelles minimales fixées par la partie réglementaire du CSP, information des clients sur la sous-traitance et la localisation, accès des personnels de l'hébergeur, restitution et destruction en fin de contrat, notification des incidents.

Un établissement déjà certifié ISO 27001 capitalise sur sa politique, son appréciation des risques et sa déclaration d'applicabilité ; parti de zéro, il doit compter douze à dix-huit mois. L'organisme certificateur se choisit tôt : accréditation couvrant le référentiel HDS, nombre de jours d'audit, expérience du secteur. Le dossier ne se dépose plus au ministère ; il se constitue au fil du projet et se présente à l'auditeur, qui examine d'abord la documentation et la maturité, puis l'efficacité réelle des mesures par entretiens et échantillons. Les écarts majeurs doivent être levés avant la délivrance du certificat.

| Phase | Durée indicative | Livrables principaux |
| --- | --- | --- |
| Cadrage | 1 à 2 mois | Note de périmètre, activités visées |
| Analyse d'écarts | 1 à 2 mois | Rapport d'écarts, plan d'actions |
| Mise en conformité | 4 à 9 mois | PSSI, procédures, contrats types |
| Audit interne et revue | 1 mois | Rapport d'audit, revue de direction |
| Audit de certification | 1 à 2 mois | Rapport, traitement des écarts |
| Surveillance | Chaque année | Audit, indicateurs, actions |

**Scénario fictif.** Le Centre hospitalier des Alizés (CHA), établissement support du GHT fictif des Alizés, est sollicité par six EHPAD et un centre de santé qui souhaitent utiliser son dossier de soins et son PACS. Les accueillir sur ses serveurs ferait du CHA un hébergeur pour le compte de tiers sur toutes les activités, de la salle à la sauvegarde. L'estimation, indicative, chiffre le projet à 1,5 ETP pendant quatorze mois, 40 k€ d'accompagnement, 30 k€ d'audit initial puis 15 k€ par an, pour sept clients pesant moins de 5 % de l'activité informatique. Le directoire retient une voie intermédiaire : les partenaires contractent avec un hébergeur certifié sélectionné par le GHT, le CHA reste référent fonctionnel sans accès d'administration aux données, et la question reviendra si les partenaires dépassent la vingtaine. La décision motivée est versée au registre des risques.

### Le référentiel HDS v2

Un nouveau référentiel a été publié en 2024, applicable aux nouvelles certifications quelques mois plus tard, avec un délai de l'ordre de deux ans pour les hébergeurs déjà certifiés ; le calendrier exact est à vérifier dans les textes. En décembre 2026, la transition devrait être achevée : un certificat qui ne se réfère pas au nouveau référentiel appelle une question écrite au prestataire.

Trois évolutions comptent pour le client. Le socle s'aligne sur l'ISO/IEC 27001:2022 et ses 93 mesures, ce qui simplifie les audits combinés ; la place des exigences reprises d'autres normes de gestion de services a été revue (à vérifier). Les données de santé doivent être stockées dans l'Espace économique européen : la localisation, jusque-là affaire de contrat, devient une exigence de certification. Enfin, l'hébergeur doit être transparent sur les transferts possibles hors de l'EEE, y compris les accès distants d'administration ou de support, sur les risques d'accès par des autorités de pays tiers en vertu de législations extraterritoriales, et sur les mesures de réduction qu'il applique.

Pour l'établissement client, cela se traduit par une revue des contrats, en commençant par les traitements critiques (DPI, PACS, laboratoire, sauvegarde externalisée) : certificats à jour, déclaration de transferts et de risques extraterritoriaux, mise à jour de l'AIPD et du registre, avenants si la chaîne de sous-traitance change. C'est aussi l'occasion de reprendre les clauses de réversibilité et de notification d'incident, souvent faibles dans les contrats anciens.

> **ATTENTION** — Localisation dans l'EEE ne signifie pas immunité. Un centre de données européen exploité par une société soumise à une législation étrangère à portée extraterritoriale peut faire l'objet d'une injonction de communication. Le référentiel v2 rend ce risque visible sans l'interdire : c'est à l'établissement de l'apprécier et de l'accepter formellement.

### Les aspects financiers

L'hébergement certifié se mesure en coût complet sur la durée du contrat. Côté hébergeur candidat, la certification mobilise du conseil, des audits et surtout du temps interne ; côté client, elle se retrouve dans le prix des offres et dans des coûts annexes souvent oubliés. Les montants ci-dessous sont des ordres de grandeur indicatifs, à recaler sur devis.

| Poste | Ordre de grandeur indicatif | Remarque |
| --- | --- | --- |
| Accompagnement à la certification | 30 à 80 k€ | Selon la maturité ISO 27001 |
| Audit initial de certification | 15 à 40 k€ | Fonction des jours d'audit |
| Audits de surveillance | 8 à 20 k€ par an | Renouvellement à trois ans |
| Effort interne, première année | 1 à 2 ETP | RSSI, exploitation, juridique |
| Maintien du système de management | 0,5 à 1 ETP par an | Revues, audits internes |
| Surcoût d'une offre IaaS certifiée | 10 à 30 % | Par rapport à une offre générique |

Côté client, il faut ajouter à l'abonnement les liaisons réseau redondantes, la migration et ses tests, l'intégration avec l'annuaire et le SIEM, le pilotage du contrat (comités, indicateurs, audits du prestataire), les frais de sortie et la double exploitation pendant la bascule. Provisionner 10 à 20 % du montant annuel pour ces postes, et identifier une enveloppe de réversibilité dès la première année, évite les mauvaises surprises. La comparaison entre maintien sur site, hébergement certifié et SaaS se conduit sur cinq à sept ans, en intégrant le renouvellement évité des salles, mais aussi la perte de compétences internes et le coût d'un retour en arrière. La consolidation avec le budget de sécurité est traitée au {{ch:aspects-financiers-securite}}.

### Protéger les données dans le cloud

#### Contexte et objectifs

Les établissements de santé sont venus au cloud plus tard que d'autres secteurs : contraintes réglementaires, applications anciennes, interfaces nombreuses. Le mouvement s'accélère sous l'effet d'éditeurs qui ne proposent plus que du SaaS, de services collaboratifs et d'IA disponibles uniquement en ligne, et de la difficulté à maintenir des salles conformes avec des équipes réduites. Les risques changent de nature : les erreurs de configuration deviennent une cause majeure d'incident, la compromission d'un compte d'administration de la console équivaut à celle de toute l'infrastructure, la panne d'un fournisseur frappe des milliers de clients à la fois, et la dépendance rend la sortie coûteuse.

Les objectifs de sécurité se formulent en termes de maîtrise conservée :

- **Identités** — Fédérer l'authentification avec l'annuaire de l'établissement, imposer la MFA, séparer les comptes d'administration, garder deux comptes de secours sous coffre-fort.
- **Clés** — Décider qui détient les clés : le fournisseur, l'établissement via le service de clés du fournisseur (BYOK) ou via un module matériel qu'il contrôle (HYOK), selon les arbitrages du {{ch:chiffrement}}.
- **Visibilité** — Exporter les journaux d'administration et d'accès vers le SIEM de l'établissement, avec une durée de conservation fixée par lui.
- **Configuration** — Décrire l'infrastructure sous forme de code et contrôler en continu les écarts au socle.
- **Continuité et sortie** — Répartir les charges critiques sur plusieurs zones, garder une copie restaurable hors du fournisseur, contractualiser et tester la réversibilité.

#### Modèles de service et responsabilité partagée

En IaaS, le fournisseur livre machines virtuelles, stockage et réseau ; en PaaS, il ajoute systèmes, bases de données et intergiciels gérés ; en SaaS, il fournit l'application complète. Plus on monte dans la pile, plus sa part augmente, mais deux couches restent toujours à l'établissement : les identités et habilitations, et les données avec leurs usages. Le modèle de responsabilité partagée doit être repris dans chaque contrat ; il fonde la matrice RACI d'exploitation.

| Couche | Sur site | IaaS | PaaS | SaaS |
| --- | --- | --- | --- | --- |
| Locaux, énergie, froid | Établissement | Fournisseur | Fournisseur | Fournisseur |
| Matériel, virtualisation | Établissement | Fournisseur | Fournisseur | Fournisseur |
| Système, correctifs | Établissement | Établissement | Fournisseur | Fournisseur |
| Base, intergiciels | Établissement | Établissement | Partagée | Fournisseur |
| Application, paramétrage | Établissement | Établissement | Établissement | Partagée |
| Identités, habilitations | Établissement | Établissement | Établissement | Établissement |
| Données, conformité | Établissement | Établissement | Établissement | Établissement |

Un DPI en SaaS ne dispense pas d'exploitation : restent les comptes et leur recertification, les paramétrages cliniques (protocoles, livret thérapeutique, modèles de comptes rendus), les interfaces, la supervision de bout en bout, les modes dégradés et le pilotage du contrat. Un établissement qui supprime toute compétence interne ne sait plus reprendre la main pendant une crise.

#### Un socle de configuration exigible

Le socle minimal gagne à être formalisé, annexé au contrat et vérifié à la recette puis à chaque audit. L'extrait suivant, volontairement générique, illustre cette annexe pour un locataire (*tenant*) dédié.

```yaml
locataire: dpi-saas-cha
identites:
  federation: annuaire-etablissement   # SAML 2.0 ou OpenID Connect
  mfa: obligatoire-tous-comptes
  comptes_secours: 2                   # coffre-fort, alerte à chaque usage
journaux:
  export: siem-etablissement
  conservation_jours: 365
chiffrement:
  cles: byok                           # rotation annuelle, séquestre documenté
reseau:
  administration: bastion-etablissement
  liaisons: [operateur-a, operateur-b]
sauvegarde:
  copie_hors_fournisseur: quotidienne
  test_restauration: trimestriel
localisation:
  donnees_et_sauvegardes: eee
  acces_support_hors_eee: interdit
```

> **ASTUCE** — Consultez la liste des hébergeurs certifiés publiée par l'ANS et exigez le certificat lui-même, pas une attestation commerciale : date de validité, organisme émetteur, référentiel visé, activités couvertes et entité juridique, qui doit être celle qui signe le contrat.

### Souveraineté, extraterritorialité et SecNumCloud

La souveraineté recouvre trois questions souvent confondues : où sont les données (localisation), quel droit s'applique au fournisseur et à ses maisons mères (juridiction), qui administre l'infrastructure et depuis où (opérations). Une offre localisée en France peut être exploitée par la filiale d'un groupe soumis à un droit étranger, ou administrée depuis un pays tiers. Le Cloud Act américain de 2018 permet aux autorités des États-Unis d'exiger d'un fournisseur soumis à leur juridiction des données qu'il contrôle, quel que soit leur lieu de stockage ; d'autres législations de renseignement ont une portée comparable. L'arrêt Schrems II de la CJUE (2020) a invalidé le précédent cadre de transferts vers les États-Unis ; le cadre adopté en 2023 reste juridiquement discuté.

La qualification SecNumCloud de l'ANSSI est la réponse française la plus exigeante. Elle évalue une offre, et non une entreprise, sur un référentiel plus prescriptif que l'ISO 27001 ; sa version de 2022 a ajouté des critères de protection vis-à-vis des droits non européens : localisation des données et des opérations dans l'Union, critères de capital et de contrôle limitant l'influence d'acteurs non européens, encadrement des personnels. La doctrine « cloud au centre », issue d'une circulaire de 2021 actualisée en 2023, impose aux administrations de l'État des offres qualifiées pour les données d'une sensibilité particulière, et la loi SREN n° 2024-449 du 21 mai 2024 a donné une base législative à une partie de ces exigences. Les établissements publics de santé ne relèvent pas directement de la doctrine, et la portée de la loi SREN à leur égard est à vérifier ; ces textes sont néanmoins de plus en plus cités par les tutelles. Au niveau européen, le schéma de certification du cloud (EUCS) reste en discussion.

| Dispositif | Émetteur | Objet | Face à l'extraterritorialité |
| --- | --- | --- | --- |
| ISO/IEC 27001 | Certificateurs accrédités | SMSI d'un organisme | Aucune exigence propre |
| HDS v2 | État, certificateurs | Hébergeur de santé | Localisation EEE, transparence |
| SecNumCloud | ANSSI | Offre de cloud | Critères de protection explicites |
| Cloud au centre | Premier ministre | Systèmes de l'État | Renvoie à SecNumCloud |

La bonne démarche est proportionnée. Exiger SecNumCloud partout réduit fortement le choix et peut exclure des logiciels métiers indispensables ; ignorer la question revient à accepter un risque que l'établissement devra justifier. Trois niveaux suffisent en pratique. Les traitements au cœur du soin et les référentiels d'identité (DPI, PACS, annuaire, identités patients) visent une offre HDS sans exposition extraterritoriale significative, tout écart étant documenté. Les traitements de données de santé moins critiques se contentent de HDS v2 et d'une analyse écrite du risque de transfert. Les services sans données de santé relèvent des exigences générales. Ce classement est porté par l'AIPD de chaque traitement et validé par le responsable de traitement, pas par la seule DSI.

### La réversibilité : préparer la sortie dès l'entrée

La réversibilité est la capacité à récupérer ses données et à reprendre le service, en interne ou chez un autre prestataire, dans des délais, des formats et des conditions financières connus d'avance. Elle se distingue de la restitution (rendre les données en fin de contrat), de la portabilité (pouvoir les exploiter ailleurs) et de la destruction (attester l'effacement des données et des copies, sauvegardes comprises). Un contrat sérieux traite les quatre ; le {{ch:achats-exploitation}} en propose une rédaction type.

Le prestataire remet un plan de réversibilité dans les premiers mois et le met à jour à chaque évolution majeure. Les formats sont standards et documentés : FHIR ou HL7 CDA pour les données cliniques structurées, DICOM pour l'imagerie, PDF/A pour les documents, CSV avec dictionnaire de données pour le reste. Le périmètre inclut traces d'accès, journaux d'audit, paramétrages, habilitations et référentiels, sans quoi le successeur ne pourra ni reconstituer qui a consulté quoi ni rejouer la configuration. Durée d'assistance, prix et préavis sont fixés à la signature, avec une période de double fonctionnement. Un export annuel d'un échantillon de dossiers, réimporté dans un environnement de test, prouve que la clause n'est pas théorique.

Le règlement (UE) 2023/2854 sur les données (*Data Act*), applicable depuis septembre 2025, impose aux fournisseurs de services de traitement de données des obligations facilitant le changement de fournisseur : préavis encadré, assistance, transparence, suppression progressive des frais de changement. Ses modalités et son articulation avec la loi SREN sont à vérifier lors de la rédaction du marché ; aucun texte ne remplace le plan de réversibilité ni la compétence interne pour l'exécuter. Les données à conserver après la fin d'un contrat relèvent de l'archivage, traité au {{ch:archivage}}.

### Le cas des GHT et du territoire insulaire

#### Convergence et hébergement mutualisé

Le décret n° 2016-524 du 27 avril 2016 confie à l'établissement support la gestion commune d'un système d'information hospitalier convergent. Un DPI commun peut être hébergé chez l'établissement support, dans un centre mutualisé avec secours chez un autre membre, chez un hébergeur certifié, ou consommé en SaaS. Chaque option suppose des conventions claires : qui est responsable de traitement, qui est sous-traitant, qui administre, qui décide des habilitations, qui finance.

La question de savoir si l'établissement support doit être certifié HDS lorsqu'il héberge les données des autres membres a fait l'objet de lectures diverses, la frontière entre gestion commune du SI et hébergement pour le compte de tiers n'étant pas tracée avec netteté. La position à retenir doit être vérifiée dans la doctrine en vigueur de l'ANS et validée par le DPO et le service juridique. L'hébergement pour des partenaires extérieurs au GHT relève en revanche sans ambiguïté du régime commun, et les services certifiés proposés par des GCS ou des GRADeS se vérifient comme ceux de tout prestataire. La désignation progressive des GHT comme opérateurs de services essentiels depuis 2021 fait en outre entrer l'hébergement dans le périmètre de leurs obligations de sécurité, appelées à évoluer avec NIS 2 (voir {{ch:ght}}).

#### Héberger loin : latence, câbles et fuseaux horaires

En Martinique, héberger en métropole, c'est placer un océan entre les soignants et leurs données. La latence aller-retour se compte en une à deux centaines de millisecondes selon les chemins (à mesurer sur place), assez pour dégrader une application bavarde conçue pour un réseau local. La connectivité dépend de quelques câbles sous-marins dont la coupure isolerait le territoire ou réduirait fortement les débits. Avec cinq heures de décalage en hiver et six en été, un support limité aux heures ouvrées métropolitaines cesse de répondre en début d'après-midi locale. Un hébergement sur l'île réduit ces risques mais expose aux cyclones, à la sismicité de zone 5 et à un réseau électrique non interconnecté, avec une offre certifiée plus restreinte. Les architectures hybrides sont souvent le meilleur compromis, à condition d'en tester la bascule (voir {{ch:pca-pra}}).

**Scénario fictif — Mangot-Vulcin.** Le GHT fictif des Alizés retient un DPI en SaaS hébergé en métropole par un éditeur certifié. Le site de Mangot-Vulcin, qui accueille des patients en soins sans consentement, pose quatre conditions. Les tests de performance sont conduits depuis le site sur des parcours réels : l'ouverture d'un dossier ancien de plusieurs centaines de documents passe de 0,8 s à 2,6 s, jugé acceptable après optimisation du chargement différé par l'éditeur. Deux liaisons d'opérateurs distincts sont souscrites, en exigeant qu'elles n'empruntent pas le même câble lorsque c'est possible. Une copie de consultation locale chiffrée, régénérée toutes les quatre heures, donne pour chaque patient présent les traitements en cours, les mesures de soins sans consentement et leurs échéances, les contacts et les consignes de sécurité. Enfin, l'astreinte de l'éditeur couvre les horaires antillais, et un exercice de quarante-huit heures sans liaison pendant une alerte cyclonique figure au plan de tests annuel.

### Choisir un hébergeur : une grille opérationnelle

Le choix combine des critères éliminatoires, qui ne se compensent pas, et des critères pondérés. Les mélanger dans une note unique conduit à retenir une offre brillante sur le prix mais dont la sauvegarde est confiée à un sous-traitant non certifié. Les pondérations s'adaptent au besoin et sont fixées avant l'ouverture des offres, conformément aux règles de la commande publique.

| Critère | Question clé | Preuve attendue | Nature |
| --- | --- | --- | --- |
| Certification HDS | Activités toutes couvertes ? | Certificats de la chaîne | Éliminatoire |
| Localisation | Données et copies dans l'EEE ? | Annexe contractuelle | Éliminatoire |
| Sous-traitance | Chaîne complète connue ? | Liste et engagements | Éliminatoire |
| Extraterritorialité | Exposition à un droit tiers ? | Déclaration de transferts | Pondéré |
| Sécurité | MFA, journaux, chiffrement ? | Plan d'assurance sécurité | Pondéré |
| Continuité | RTO, RPO, sites distincts ? | Comptes rendus de tests | Pondéré |
| Réversibilité | Formats, délais, prix ? | Plan de réversibilité | Pondéré |
| Support et coût | Horaires, sortie incluse ? | Convention, bordereau | Pondéré |

Le code suivant applique cette logique : il écarte les offres qui échouent à un critère éliminatoire, puis classe les autres selon une note pondérée sur 100. Les notes vont de 0 à 4 ; une note absente vaut zéro, ce qui pénalise les réponses incomplètes.

```python
from dataclasses import dataclass, field

POIDS = {
    "extraterritorialite": 15,
    "securite": 25,
    "continuite": 20,
    "reversibilite": 15,
    "support": 10,
    "cout_complet": 15,
}
ACTIVITES_REQUISES = {"infrastructure", "exploitation", "sauvegarde"}


@dataclass
class Offre:
    nom: str
    activites_certifiees: set[str]
    stockage_eee: bool
    chaine_declaree: bool
    notes: dict[str, int] = field(default_factory=dict)  # de 0 à 4


def motifs_exclusion(offre: Offre) -> list[str]:
    motifs = []
    manquantes = ACTIVITES_REQUISES - offre.activites_certifiees
    if manquantes:
        motifs.append("non certifié : " + ", ".join(sorted(manquantes)))
    if not offre.stockage_eee:
        motifs.append("stockage hors EEE")
    if not offre.chaine_declaree:
        motifs.append("sous-traitance non déclarée")
    return motifs


def note_ponderee(offre: Offre) -> float:
    total = sum(poids * offre.notes.get(c, 0) for c, poids in POIDS.items())
    return round(100 * total / (4 * sum(POIDS.values())), 1)
```

Dans l'exemple ci-dessous, l'offre B aurait la meilleure note mais disparaît faute de sauvegarde certifiée ; l'offre C, excellente en sécurité et en prix, recule derrière A à cause de son exposition extraterritoriale et d'une réversibilité faible.

```python
def classer(offres: list[Offre]) -> None:
    retenues = []
    for offre in offres:
        motifs = motifs_exclusion(offre)
        if motifs:
            print(f"{offre.nom} : écartée ({' ; '.join(motifs)})")
        else:
            retenues.append((note_ponderee(offre), offre.nom))
    for note, nom in sorted(retenues, reverse=True):
        print(f"{nom} : {note}/100")


TOUTES = {"infrastructure", "exploitation", "sauvegarde"}
notes_c = {
    "extraterritorialite": 1,
    "securite": 4,
    "continuite": 3,
    "reversibilite": 2,
    "support": 2,
    "cout_complet": 4,
}
classer(
    [
        Offre("A", TOUTES, True, True, dict.fromkeys(POIDS, 3)),
        Offre("B", TOUTES - {"sauvegarde"}, True, True, dict.fromkeys(POIDS, 4)),
        Offre("C", TOUTES, True, True, notes_c),
    ]
)
```

```text
B : écartée (non certifié : sauvegarde)
A : 75.0/100
C : 71.2/100
```

Avant la signature, puis à chaque renouvellement, la grille se complète d'une liste de contrôle :

- [ ] Certificats HDS valides pour chaque maillon, activités et référentiel vérifiés, hébergeurs présents sur la liste de l'ANS.
- [ ] Localisation des données, des sauvegardes et des lieux d'administration précisée au contrat.
- [ ] Transferts possibles hors EEE et risques extraterritoriaux analysés dans l'AIPD.
- [ ] Clauses de l'article 28 du RGPD et clauses minimales du CSP présentes.
- [ ] Circuit d'alerte du prestataire testé, y compris la nuit, pour permettre le signalement sans délai des incidents graves et les notifications de violations lorsqu'elles sont requises.
- [ ] Droit d'audit, y compris par un prestataire mandaté.
- [ ] Plan de réversibilité, formats, prix et durée d'assistance fixés.
- [ ] Journaux exportables vers le SIEM, liaisons redondantes et mode dégradé testés.

### Erreurs fréquentes

- **Confondre certification et conformité** — Le certificat du fournisseur ne rend conformes ni le traitement, ni les habilitations, ni l'information des patients.
- **Vérifier un seul maillon** — Le certificat de l'éditeur ne couvre pas son infrastructure ou sa sauvegarde ; chaque activité doit être couverte par le maillon qui la réalise.
- **Négliger le changement de référentiel** — Des contrats signés sous l'agrément ou le premier référentiel ignorent localisation et transparence ; ils doivent être revus.
- **Oublier les accès de support** — Des données stockées en Europe peuvent être consultées depuis un pays tiers par un support organisé « en suivant le soleil » ; la question se pose par écrit.
- **Écrire une réversibilité théorique** — Une clause sans format, sans prix ni test ne protège de rien.
- **Supprimer toute compétence interne** — Un établissement qui ne sait plus lire un journal ni administrer ses habilitations ne pilote plus son prestataire.
- **Ignorer la géographie** — Latence, câbles, fuseaux horaires et saison cyclonique pèsent autant que le prix en territoire insulaire.

### En résumé

- Le régime HDS (article L1111-8 du CSP) s'applique dès qu'un tiers héberge des données de santé pour le compte de ceux qui les produisent ; un établissement qui héberge ses propres données n'est pas hébergeur.
- L'agrément de 2006 a laissé place, depuis le 1er avril 2018, à une certification par des organismes accrédités, valable trois ans avec audits annuels, organisée par activités et deux certificats.
- Le référentiel HDS v2 (2024) s'aligne sur l'ISO/IEC 27001:2022, impose le stockage dans l'EEE et la transparence sur les transferts ; son calendrier de transition est à vérifier.
- Devenir hébergeur est un changement de métier, à décider en direction sur la base du coût complet.
- Dans le cloud, identités, habilitations, données et conformité restent toujours à la charge de l'établissement.
- La souveraineté se pense en localisation, juridiction et opérations ; SecNumCloud, la référence la plus exigeante, se mobilise en proportion de la sensibilité des traitements.
- La réversibilité se contractualise et se teste dès l'entrée : formats standards, traces incluses, prix et délais fixés.
- En GHT et en territoire insulaire, l'hébergement se choisit aussi selon les conventions entre membres, la latence, les câbles, les fuseaux horaires et les modes dégradés locaux.
