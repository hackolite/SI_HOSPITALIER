## Achats, projets, externalisation et domaines connexes

La sécurité d'un établissement de santé se décide en grande partie hors de l'équipe sécurité : dans un dossier de consultation rédigé à la hâte, dans un comité de projet pressé de livrer, dans un contrat d'infogérance signé pour sept ans, dans le tableur qu'un service a créé parce que l'outil officiel ne répondait pas, et dans les règles de droit qui désignent, le jour d'un incident, qui doit en répondre. Ce chapitre traite ces cinq domaines connexes. Il montre comment inscrire des exigences de sécurité vérifiables dans les achats, comment intégrer la sécurité au mode projet jusqu'à l'homologation, comment garder la maîtrise d'une activité externalisée, comment traiter les infrastructures spontanées sans les réprimer aveuglément, et comment se répartissent les responsabilités entre l'établissement, son directeur, ses agents et ses prestataires. Les bases de l'achat public et de l'exploitation sont posées au {{ch:achats-exploitation}} ; il s'agit ici de leur volet sécurité.

### Sécuriser les achats

L'achat est le moment où l'établissement dispose du plus grand pouvoir de négociation : avant la signature, le candidat accepte des exigences pour remporter le marché ; après, chacune devient un avenant, un surcoût ou un refus. La plupart des faiblesses rencontrées en exploitation, application qui exige des droits d'administration locaux, éditeur qui impose un accès distant permanent, journaux inexploitables, réversibilité impossible, auraient pu être écartées par quelques lignes du dossier de consultation.

Dans un établissement public, l'achat suit le Code de la commande publique. Le règlement de la consultation fixe les critères de jugement et leur pondération ; le cahier des clauses techniques particulières décrit les exigences ; le cahier des clauses administratives particulières porte les pénalités, l'audit, la confidentialité et la réversibilité ; les annexes accueillent le plan d'assurance sécurité et l'accord de sous-traitance des données. Lorsque l'achat passe par une centrale ou un groupement de commandes, les exigences du marché support sont génériques : vérifiez-les et complétez-les lorsque la procédure le permet, par exemple dans un marché subséquent.

#### Formuler des exigences proportionnées et vérifiables

Une exigence de sécurité utile est proportionnée à la criticité du service, formulée en résultat plutôt qu'en produit et assortie d'une preuve. Elle se classe en trois niveaux : éliminatoire, notée ou souhaitée. Les familles à couvrir sont stables : authentification et compatibilité avec l'annuaire, authentification forte des comptes à privilèges, habilitations par profils, traçabilité exportable des accès, chiffrement des échanges et des données, gestion des vulnérabilités avec délais de correction, compatibilité avec l'EDR sans exclusions massives, sauvegarde et restauration, télémaintenance par le bastion de l'établissement, hébergement certifié lorsque la loi l'exige, réversibilité et durée de support garantie. Un questionnaire auquel le candidat répond « oui » à tout ne prouve rien ; demandez des démonstrations sur scénario, des documents et des certificats dont vous lirez le périmètre.

```yaml
# Extrait fictif d'une grille d'exigences de sécurité annexée au CCTP
service: prescription-chimiotherapie
criticite: elevee  # issue de l'analyse de risques du projet
exigences:
  - id: SEC-AUTH-01
    libelle: Authentification unique adossée à l'annuaire de l'établissement
    niveau: eliminatoire
    preuve: démonstration lors de l'audition
  - id: SEC-AUTH-02
    libelle: Authentification multifacteur des comptes à privilèges
    niveau: eliminatoire
    preuve: documentation et démonstration
  - id: SEC-TRAC-01
    libelle: Journal horodaté et exportable des consultations de dossiers
    niveau: notee
    ponderation: 3
    preuve: exemple de journal fourni avec l'offre
  - id: SEC-MCO-01
    libelle: Fonctionnement sur les versions de système d'exploitation supportées
    niveau: eliminatoire
    preuve: engagement écrit et calendrier de fin de support
  - id: SEC-TELE-01
    libelle: Télémaintenance exclusivement via le bastion de l'établissement
    niveau: eliminatoire
    preuve: engagement au plan d'assurance sécurité
  - id: SEC-INC-01
    libelle: Notification des incidents de sécurité sous 24 heures
    niveau: eliminatoire
    preuve: clause du CCAP et procédure du titulaire
```

#### Le plan d'assurance sécurité

Le plan d'assurance sécurité est le document par lequel le titulaire décrit comment il protège le service et les données qui lui sont confiés. Esquissé dans l'offre, finalisé à la notification et revu chaque année, il devient une pièce contractuelle. Il décrit l'organisation sécurité du titulaire et son correspondant, la gestion des accès de ses intervenants, la gestion des vulnérabilités et des correctifs, la journalisation, la détection et la notification des incidents, la continuité de service, les sous-traitants et leur localisation, les audits qu'il accepte et les modalités de fin de contrat. Son intérêt est double : il oblige le candidat à s'engager sur des faits et il fournit au comité de pilotage une grille de contrôle. Un plan générique, identique pour tous les clients, signale un prestataire qui n'a pas lu votre besoin.

#### L'accord de protection des données

Dès que le titulaire traite des données personnelles pour le compte de l'établissement, l'article 28 du RGPD impose un contrat qui précise l'objet, la durée, la nature et la finalité du traitement, les catégories de données et de personnes, et les obligations du sous-traitant : n'agir que sur instruction documentée, garantir la confidentialité de ses personnels, mettre en œuvre les mesures de sécurité requises, ne recruter un autre sous-traitant qu'avec autorisation, aider le responsable de traitement à répondre aux demandes des personnes et à satisfaire ses propres obligations, supprimer ou restituer les données en fin de prestation et permettre les audits. La Commission européenne a adopté en 2021 des clauses contractuelles types utilisables à cette fin. Pour des données de santé, vérifiez aussi la localisation, les éventuels transferts hors de l'Union et l'exigence de certification de l'hébergeur.

#### Le droit d'audit et le contrôle dans la durée

La clause d'audit précise le préavis, le périmètre, la fréquence, la prise en charge des coûts et la possibilité de recourir à un prestataire qualifié. Elle prévoit aussi l'autorisation de tests techniques sur la solution, faute de quoi un test d'intrusion du titulaire est juridiquement délicat. À défaut d'audit sur site, demandez les certificats et rapports d'audit existants, mais lisez leur périmètre : une certification ISO 27001 peut ne couvrir que le siège social et non le centre de services qui administrera vos serveurs.

> **ATTENTION** — Prévoyez un premier appel d'astreinte sans attendre le rapport technique. Les incidents graves du SI doivent être signalés sans délai aux autorités sanitaires. Pour les violations de données personnelles, les 72 heures de l'article 33 du RGPD concernent la notification à l'autorité lorsqu'elle est requise, non la transmission de l'alerte du prestataire à l'hôpital. Faites jouer le scénario un dimanche et demandez à chacun de noter l'heure du premier contact effectif.

| Exigence | Pièce du dossier | Preuve attendue |
|---|---|---|
| Critères et pondération sécurité | Règlement de consultation | Grille de notation publiée |
| Exigences techniques | CCTP et grille annexée | Démonstration, documentation |
| Pénalités, audit, réversibilité | CCAP | Clauses chiffrées et datées |
| Mesures du titulaire | Plan d'assurance sécurité | Engagements vérifiables |
| Traitement de données | Accord article 28 | Liste des sous-traitants |
| Hébergement de santé | Annexe hébergement | Certificat et périmètre |

### Sécuriser le mode projet

Un projet qui découvre la sécurité à la veille de la mise en production n'a que deux options : retarder ou accepter des risques qu'il n'a pas mesurés. Intégrer la sécurité au mode projet, décrit au {{ch:conduite-projet-adoption}}, consiste à placer une activité proportionnée à chaque jalon.

#### La sécurité dès la conception

Le RGPD impose la protection des données dès la conception et par défaut (article 25) ; la sécurité des SI applique le même principe. Concrètement, une fiche d'intégration de la sécurité est remplie au cadrage par le chef de projet en une demi-heure : données traitées, utilisateurs, exposition à Internet, hébergement, interconnexions, criticité pour les soins. Elle classe le projet en trois niveaux, léger, standard ou renforcé, qui déterminent les activités exigées. Une mise à jour mineure d'un outil administratif n'appelle qu'une vérification ; un nouveau service exposé sur Internet et manipulant des dossiers patients appelle une analyse de risques complète, une analyse d'impact et un audit avant ouverture.

#### L'analyse de risques du projet

Au niveau standard, un atelier de deux heures réunissant le métier, la DSI, le RSSI et le délégué à la protection des données suffit à identifier les événements redoutés, les scénarios plausibles et les mesures. Au niveau renforcé, la démarche suit les ateliers d'EBIOS Risk Manager (voir {{ch:appreciation-risques}}). L'analyse d'impact relative à la protection des données s'impose lorsque le traitement présente un risque élevé pour les personnes ; la liste publiée par la CNIL des traitements qui en exigent une vise plusieurs traitements de données de santé et doit être consultée pour chaque projet. Les deux analyses se nourrissent l'une l'autre mais ne se confondent pas : l'une protège l'établissement et ses missions, l'autre les personnes.

#### L'homologation

L'homologation est la décision formelle par laquelle une autorité, le directeur ou son délégataire, accepte de mettre un système en service au vu de ses risques résiduels. Issue de la culture de l'administration, où le référentiel général de sécurité la rend obligatoire pour certains services, et outillée par un guide de l'ANSSI qui propose une démarche par étapes proportionnée aux enjeux, elle reste une bonne pratique dans les autres cas. Le dossier réunit l'analyse de risques, les mesures, les résultats de la recette de sécurité, les risques résiduels et le plan d'action ; une commission restreinte l'instruit. La décision est valable pour une durée limitée, souvent trois ans, ou jusqu'à une évolution significative. Elle peut être assortie de conditions : c'est souvent la meilleure manière de mettre en service à temps sans renoncer aux corrections.

#### La recette de sécurité

La recette de sécurité vérifie que les exigences sont tenues, pas que l'éditeur les a promises. Elle teste les profils un par un, y compris en négatif : un agent administratif ne doit pas voir une observation médicale. Elle vérifie que les journaux sont produits, horodatés et exportables, que l'authentification unique et l'authentification forte fonctionnent, que le verrouillage de session s'applique, qu'une restauration complète a été réalisée et chronométrée, que la matrice de flux est respectée, que le bris de glace est tracé et que le mode dégradé est praticable. Chaque résultat est associé à l'exigence contractuelle correspondante et à une preuve. Les réserves sont datées et suivies comme des risques.

| Jalon | Activité sécurité | Livrable | Décideur |
|---|---|---|---|
| Cadrage | Fiche d'intégration | Niveau du projet | Comité de projet |
| Conception | Analyse de risques, AIPD | Exigences, mesures | Propriétaire métier |
| Consultation | Exigences du DCE | Grille, PAS, accord RGPD | Pouvoir adjudicateur |
| Recette | Tests de sécurité | Procès-verbal, réserves | Chef de projet |
| Mise en service | Homologation | Décision signée | Directeur ou délégataire |
| Exploitation | Revue, audits | Plan d'action | Comité de sécurité |

**Scénario fictif.** Au CHA, la pharmacie choisit un logiciel de prescription des chimiothérapies. La fiche d'intégration classe le projet au niveau renforcé, mais le marché, passé sur un support générique, ne contient aucune exigence de télémaintenance. À la recette, l'éditeur demande un accès distant permanent et l'application exige des droits d'administration sur les postes de préparation. La commission d'homologation refuse le premier point, l'éditeur se raccordant au bastion en trois semaines, et accepte le second pour six mois, sous conditions : postes dédiés, isolés dans un segment réseau propre, surveillés par l'EDR, et correction contractualisée par avenant. Le pharmacien responsable et le directeur signent l'acceptation du risque résiduel. Le retour d'expérience conduit la DSI à joindre désormais une grille d'exigences standard à tout bon de commande passé sur un marché de centrale.

### Sécuriser l'externalisation

Externaliser transfère une partie du travail, jamais la responsabilité de l'établissement : il lui revient de choisir la forme d'externalisation, d'encadrer les accès du prestataire et de le piloter dans la durée.

#### Formes d'externalisation et risques dominants

L'externalisation recouvre des réalités très différentes. L'infogérance de production confie l'exploitation des serveurs ; l'infogérance du poste de travail, le support et le déploiement ; la tierce maintenance applicative, la correction et l'évolution des logiciels ; l'hébergement certifié, l'infrastructure qui porte les données de santé ; le logiciel en service, l'application entière ; la détection managée, la surveillance de sécurité ; l'externalisation de la saisie des comptes rendus, une partie du secrétariat médical. Chacune déplace le risque différemment.

| Forme | Risque dominant | Mesure clé |
|---|---|---|
| Infogérance de production | Accès privilégiés étendus | Bastion, comptes nominatifs |
| Infogérance du poste | Outils d'administration à distance | Durcissement, surveillance |
| Maintenance applicative | Code et données de test | Données anonymisées, revue |
| Hébergement certifié | Dépendance, localisation | Réversibilité testée |
| Logiciel en service | Perte de maîtrise, cascade | Accord article 28, journaux |
| Détection managée | Faux sentiment de sécurité | Indicateurs et exercices communs |
| Saisie externalisée | Confidentialité des comptes rendus | Contrat, habilitations minimales |

#### Les accès des prestataires, premier vecteur

Une part importante des compromissions passe par les accès des prestataires : compte de télémaintenance partagé et jamais changé, VPN ouvert en permanence, outil d'administration à distance installé par un éditeur et détourné par un attaquant. Les règles sont connues : comptes nominatifs, authentification forte, passage obligé par un bastion qui enregistre les sessions, ouverture à la demande et pour une durée limitée, revue trimestrielle des comptes et révocation immédiate au départ d'un intervenant. Le {{ch:bloc-acces}} détaille l'architecture correspondante. Le contrat doit rendre ces règles opposables et prévoir des pénalités en cas de contournement.

#### La sous-traitance en cascade

Le prestataire retenu sous-traite souvent à son tour : un éditeur de logiciel en service s'appuie sur un hébergeur d'infrastructure, un centre de support dans un autre pays, un fournisseur de messagerie transactionnelle. Le RGPD encadre cette chaîne : un sous-traitant ne peut en recruter un autre qu'avec l'autorisation écrite du responsable de traitement, doit lui imposer les mêmes obligations et reste pleinement responsable de ses manquements. La commande publique exige de son côté la déclaration et l'acceptation des sous-traitants. En pratique, exigez la liste nominative des sous-traitants ultérieurs avec leur localisation, une notification préalable de tout changement avec droit d'objection, la répercussion des clauses de sécurité et d'audit, et l'information sur les accès dont chacun dispose. La même logique s'applique à l'externalisation de la saisie des comptes rendus, traitée au {{ch:iam}}.

#### Piloter la relation dans la durée

Un contrat bien rédigé ne protège que s'il est piloté. Le comité de pilotage suit des indicateurs de sécurité : délai d'application des correctifs, incidents, accès ouverts, résultats d'audit. Le plan d'assurance sécurité est revu chaque année, un exercice commun simule un incident touchant le service externalisé, et la réversibilité est testée sur un échantillon avant l'échéance. En fin de contrat, la restitution des données, la destruction attestée des copies et la révocation de tous les accès forment une étape à part entière.

> **NOTE** — On externalise l'exécution, jamais la responsabilité. L'établissement reste responsable de traitement, garant de la continuité des soins et comptable devant les autorités. Il doit donc conserver en interne une compétence minimale capable de lire un rapport d'audit, de challenger un indicateur et de reprendre la main en cas de défaillance du prestataire.

### Les infrastructures spontanées

Aucun établissement n'échappe à l'informatique fantôme ; la question n'est pas de l'interdire en bloc, mais d'en repérer les manifestations, de comprendre le besoin qu'elles satisfont et de décider de leur sort.

#### Ce qu'elles sont et pourquoi elles existent

On appelle infrastructures spontanées, ou informatique fantôme, les outils, données et réseaux mis en place par les services en dehors de la gouvernance du SI : messagerie grand public pour les transmissions d'une équipe, tableur devenu l'outil de pilotage des lits, base locale tenue par un seul agent, borne Wi-Fi achetée sur le budget d'un service, assistant d'intelligence artificielle générative utilisé pour reformuler un courrier de sortie. Elles naissent rarement d'une volonté de contourner les règles ; elles comblent un besoin que l'offre officielle ne couvre pas, ou pas assez vite. Elles sont donc à la fois un risque et un signal : chacune décrit un besoin réel mal servi.

| Type | Exemple hospitalier | Risque principal | Réponse type |
|---|---|---|---|
| Messagerie grand public | Groupe de transmissions | Données hors cadre | Messagerie de santé |
| IA générative | Courrier reformulé en ligne | Fuite, erreurs | Offre encadrée, règles |
| Tableur critique | Suivi des lits ou des gardes | Perte, erreur, aucun secours | Fiabiliser ou intégrer |
| Base locale | Registre de service | Agent unique, obsolescence | Reprise ou archivage |
| Réseau de service | Box 4G, borne Wi-Fi | Contournement du bloc d'accès | Détecter, retirer, remplacer |
| Objet connecté | Appareil relié au cloud du vendeur | Données à l'étranger | Circuit achats et biomédical |
| Service gratuit | Transfert de fichiers | Perte de maîtrise | Outil institutionnel |

#### Détecter sans traquer

Les journaux du proxy et du résolveur DNS révèlent les services en ligne les plus consultés, dont les assistants d'IA générative et les plateformes de partage. Le contrôle d'accès au réseau et les inventaires actifs repèrent les équipements inconnus. Les achats signalent les abonnements réglés par carte ou sur petites factures. Le support remonte les demandes d'aide sur des outils non référencés. Les entretiens avec les cadres complètent le tableau : ils connaissent les tableurs dont dépend leur service.

> **ASTUCE** — Lancez une campagne de déclaration sans sanction : chaque service déclare ses outils non référencés dans un délai fixé, en échange d'un accompagnement prioritaire. Vous obtiendrez en quelques semaines un inventaire que la détection technique mettrait des mois à reconstituer, et vous changerez le regard des équipes sur la DSI.

#### Traiter : régulariser, remplacer, encadrer, interdire

Le traitement suit une matrice simple, valeur pour le service contre risque pour l'établissement. Un outil utile et peu risqué se régularise : sauvegarde, droits d'accès, inscription au registre des traitements. Un outil utile mais risqué se remplace par une offre officielle d'ergonomie comparable, faute de quoi l'usage reprendra ailleurs. Un usage diffus s'encadre par des règles claires, comme celles qui fixent ce qu'on peut confier ou non à une IA générative (voir {{ch:ia-innovation}}). L'interdiction, appuyée par un blocage technique, se réserve aux risques inacceptables et ne fonctionne que si une alternative existe.

**Scénario fictif — Mangot-Vulcin.** Une équipe de soins ambulatoires organise ses visites à domicile avec un tableur hébergé sur un espace de stockage personnel et un groupe de messagerie grand public. Le tableur contient noms, adresses, traitements et remarques cliniques ; le groupe sert aux transmissions du soir. La DSI, alertée par les journaux du proxy, rencontre l'équipe plutôt que de bloquer l'accès. Le besoin est clair : partager un planning en mobilité et se transmettre des informations hors des heures de bureau. En deux semaines, le tableur est déplacé sur un espace institutionnel sauvegardé, aux droits limités à l'équipe, et les transmissions passent par une messagerie sécurisée de santé. Le délégué à la protection des données inscrit le traitement au registre. Six mois plus tard, le planning est intégré au module d'agenda du dossier patient. L'équipe n'a pas été sanctionnée et signale désormais d'elle-même ses nouveaux besoins.

### Le droit de la sécurité des SI : qui répond de quoi

Le jour d'un incident, la question « qui est responsable ? » arrive vite. Elle appelle des réponses différentes selon l'acteur et la nature de la responsabilité. Les textes eux-mêmes sont présentés au {{ch:cadre-juridique}} ; il s'agit ici d'en tirer la répartition pratique.

#### L'établissement

Un établissement public de santé répond devant le juge administratif des dommages causés par une faute dans l'organisation ou le fonctionnement du service : une indisponibilité prolongée du SI ayant retardé une prise en charge, ou une fuite de données due à une mesure de sécurité manifestement absente, peut engager sa responsabilité. En tant que responsable de traitement, il doit mettre en œuvre des mesures de sécurité appropriées et peut faire l'objet de mesures correctrices de la CNIL ; le régime des sanctions pécuniaires applicables aux personnes publiques est à vérifier dans la version en vigueur de la loi Informatique et Libertés. Sa responsabilité pénale de personne morale peut être recherchée, notamment au titre des infractions du Code pénal relatives aux traitements de données, dont l'une réprime le défaut de mesures de sécurité. S'y ajoutent les obligations sectorielles de signalement des incidents graves et, pour les entités régulées, celles qui découlent des directives NIS.

#### Le directeur et la chaîne de décision

Le directeur représente l'établissement et porte ses obligations. La directive NIS 2 renforce cette exposition en demandant aux organes de direction des entités régulées d'approuver les mesures de gestion des risques, d'en superviser la mise en œuvre et de se former, avec un régime de responsabilité dont la transposition française fixera les contours. Une responsabilité pénale personnelle pour un délit non intentionnel reste théoriquement possible en cas de faute caractérisée, selon le régime issu de la loi du 10 juillet 2000, mais elle suppose des circonstances exceptionnelles. La meilleure protection du directeur est une décision documentée : risques présentés, arbitrages tracés, acceptations formelles. Le RSSI, de son côté, n'a pas de responsabilité propre présumée ; elle supposerait une délégation réelle, avec compétence, autorité et moyens, rare dans un établissement public. La traçabilité de ses alertes et recommandations le protège.

#### L'agent

L'agent public répond de ses fautes sur le plan disciplinaire, selon le statut de la fonction publique hospitalière, qui s'ajoute ou se substitue sur ce point au Code du travail applicable aux salariés. Il peut aussi répondre pénalement : la consultation d'un dossier sans lien avec une prise en charge, celle d'un collègue ou d'une personnalité, méconnaît les règles d'accès du Code de la santé publique et peut, selon les circonstances, relever des atteintes aux systèmes de traitement automatisé de données ; la divulgation de l'information à un tiers constitue en outre une violation du secret professionnel (article 226-13 du Code pénal). Une faute personnelle détachable du service engage sa responsabilité civile propre. La charte informatique, annexée au règlement intérieur et portée à la connaissance des agents, rend les règles opposables et annonce les contrôles ; la jurisprudence Nikon de 2001, rendue pour un salarié de droit privé, a consacré le secret des correspondances privées sur le lieu de travail, principe dont la déclinaison pour les agents publics passe par le statut et le juge administratif. À l'inverse, l'agent qui clique de bonne foi sur un courriel piégé ne commet pas de faute : une culture juste distingue l'erreur, la négligence et la malveillance.

#### Le prestataire

Le prestataire répond d'abord sur le terrain contractuel, selon les obligations, pénalités et plafonds de responsabilité qu'il a signés ; le cahier des clauses administratives générales applicable aux marchés de techniques de l'information et de la communication fournit un cadre par défaut que le CCAP peut adapter. Comme sous-traitant au sens du RGPD, il répond directement des dommages lorsqu'il a manqué aux obligations qui lui incombent ou agi hors des instructions, et peut être sanctionné par l'autorité de contrôle. Les fabricants de produits comportant des éléments numériques se voient imposer des obligations de sécurité par le règlement sur la cyberrésilience, d'application échelonnée jusqu'à la fin de 2027 (calendrier à vérifier), et les fabricants de dispositifs médicaux des exigences générales de sécurité qui couvrent la sécurité informatique.

| Acteur | Nature | Fondement principal | Exemple |
|---|---|---|---|
| Établissement | Administrative | Faute de service | Prise en charge retardée |
| Établissement | Protection des données | RGPD, loi de 1978 | Mesures de sécurité absentes |
| Directeur | Gouvernance | NIS 2, organes de direction | Mesures non approuvées |
| Agent | Disciplinaire, pénale | Statut, Code pénal | Consultation par curiosité |
| Prestataire | Contractuelle | Marché, CCAP | Correctif non appliqué |
| Sous-traitant | Protection des données | RGPD, article 28 | Sous-traitance non autorisée |

### Erreurs fréquentes

- **Acheter d'abord, sécuriser ensuite** — Les exigences ajoutées après la notification se paient en avenants ou ne s'obtiennent jamais.
- **Croire un questionnaire déclaratif** — Une case cochée n'est pas une preuve ; seuls la démonstration, le document et le périmètre de certification comptent.
- **Homologuer pour la forme** — Une décision signée sans dossier ni conditions ne protège ni les patients ni le directeur.
- **Laisser les accès des prestataires hors du bastion** — C'est le chemin le plus court pour un attaquant vers le cœur du SI.
- **Ignorer la sous-traitance de rang 2** — Le service est hébergé, supporté ou sauvegardé par des acteurs que l'établissement ne connaît pas.
- **Réprimer l'informatique fantôme sans offrir d'alternative** — L'usage se déplace vers un outil encore moins visible.
- **Confondre responsabilité et culpabilité** — Chercher un coupable individuel après un incident détruit la remontée des signaux faibles.

### Liste de contrôle transversale

- [ ] Toute consultation SI comporte une grille d'exigences de sécurité proportionnée, avec preuves attendues.
- [ ] Le plan d'assurance sécurité et l'accord article 28 sont des pièces contractuelles revues chaque année.
- [ ] Le délai contractuel de notification des incidents est compatible avec les obligations de l'établissement.
- [ ] Chaque projet dispose d'une fiche d'intégration de la sécurité et d'un niveau de traitement.
- [ ] Toute mise en service significative fait l'objet d'une décision d'homologation, éventuellement conditionnelle.
- [ ] Les accès des prestataires passent tous par un bastion, avec comptes nominatifs et authentification forte.
- [ ] La liste des sous-traitants ultérieurs et leur localisation sont connues pour chaque service externalisé.
- [ ] Un inventaire des outils non référencés est tenu et traité selon la matrice valeur-risque.
- [ ] La charte informatique est à jour, annexée au règlement intérieur et connue des agents.

### En résumé

- L'achat est le moment de plus grand levier : une grille d'exigences proportionnées, assorties de preuves, évite l'essentiel des faiblesses d'exploitation.
- Le plan d'assurance sécurité, l'accord de sous-traitance des données et la clause d'audit rendent les engagements du titulaire vérifiables.
- La sécurité s'intègre au projet dès le cadrage par une fiche de classement, une analyse de risques proportionnée et une recette de sécurité.
- L'homologation transforme les risques résiduels en décision assumée, éventuellement conditionnelle et limitée dans le temps.
- On externalise l'exécution, pas la responsabilité : accès par bastion, maîtrise de la sous-traitance en cascade et compétence interne de contrôle sont indispensables.
- Les infrastructures spontanées signalent des besoins mal servis ; elles se détectent sans traque et se traitent par régularisation, remplacement, encadrement ou, en dernier recours, interdiction.
- La responsabilité se répartit entre l'établissement, le directeur, l'agent et le prestataire selon des régimes distincts ; une décision documentée et une culture juste protègent mieux qu'une recherche de coupable.
