## Le RSSI, ses relations et les instances de sécurité

La sécurité d'un établissement de santé ne repose pas sur une personne, mais elle a besoin d'une personne pour exister : quelqu'un qui tient la politique, éclaire les risques, coordonne la réponse aux incidents et rend compte à la direction. Le responsable de la sécurité des systèmes d'information occupe une position singulière, sans autorité hiérarchique sur ceux qui mettent en œuvre les mesures ni sur ceux qui décident des risques. Son efficacité dépend moins de ses compétences techniques que de trois paramètres organisationnels : la clarté de ses missions, la justesse de son rattachement et la qualité des instances qui transforment ses constats en décisions. Ce chapitre détaille la fiche de mission d'un RSSI hospitalier, compare les rattachements possibles, examine ses relations avec la DSI, les métiers propriétaires de leurs risques et les autres fonctions de maîtrise des risques, précise jusqu'où un risque peut être accepté et par qui, puis décrit les trois étages d'instances (veille, arbitrage, pilotage) et les moyens humains et budgétaires de la fonction. La mutualisation de la fonction à l'échelle d'un territoire fait l'objet du {{ch:mutualisation-veille}}.

### Les missions d'un RSSI hospitalier

Le RSSI pilote, conseille et contrôle. Il pilote la politique de sécurité et le plan de traitement des risques ; il conseille la direction, les métiers et la DSI sur les risques et les mesures ; il contrôle que les mesures décidées sont appliquées et efficaces. À ces trois verbes s'ajoute un quatrième, plus rare mais décisif : alerter, c'est-à-dire saisir formellement la direction lorsqu'un risque dépasse le niveau qu'elle a déclaré acceptable. Le tableau suivant décline ces missions en activités et en livrables.

| Domaine | Activités principales | Livrables | Rythme |
|---|---|---|---|
| Politique | Proposer la PSSI et ses déclinaisons | PSSI, chartes, règles | Révision annuelle |
| Risques | Animer l'appréciation, suivre le traitement | Registre des risques | Trimestriel |
| Projets | Avis de sécurité, analyse de risques projet | Avis, dossier d'homologation | À chaque projet |
| Contrôle | Contrôles de second niveau, audits | Rapports, plans d'actions | Programme annuel |
| Incidents | Qualifier, coordonner, signaler | Fiches d'incident, retours d'expérience | Au fil de l'eau |
| Sensibilisation | Former, simuler, communiquer | Plan annuel, supports | Continu |
| Veille et relations | Suivre la menace, dialoguer avec les autorités | Bulletins internes | Hebdomadaire |
| Compte rendu | Mesurer et rendre compte | Tableau de bord, rapport annuel | Mensuel et annuel |

#### Ce que le RSSI n'est pas

Les dérives de la fonction viennent presque toujours d'une confusion de rôle. Le RSSI n'est pas l'administrateur des pare-feu, de l'annuaire ou de l'antivirus : s'il configure lui-même les dispositifs qu'il doit contrôler, il devient juge et partie, et la DSI se décharge sur lui d'une part de son métier. Il n'est pas propriétaire des risques métier : il ne peut accepter à la place du chef de pôle d'imagerie le risque d'un serveur non corrigé. Il n'est pas le délégué à la protection des données, même si les deux fonctions travaillent en permanence ensemble. Il n'est pas l'acheteur des outils de sécurité, dont il exprime le besoin sans en porter seul la décision. Il n'est pas enfin le seul responsable des incidents : la réponse technique relève de l'exploitation, la décision de crise de la direction. Rappeler ces limites dans la fiche de mission protège autant la fonction que l'établissement, comme le rappelle le partage des rôles décrit au {{ch:gouvernance-moa-moe}}.

#### La fiche de mission

La fiche de mission formalise ce périmètre. Elle est signée par le directeur, communiquée à l'encadrement et révisée lors de chaque évolution d'organisation. Voici un modèle pour un établissement de taille moyenne.

```yaml
fiche_de_mission:
  intitule: Responsable de la sécurité des systèmes d'information (RSSI)
  etablissement: Centre hospitalier des Alizés (fictif)
  rattachement:
    hierarchique: Directeur général adjoint chargé de la qualité et des risques
    fonctionnel: Directeur du système d'information
    alerte: Accès direct et écrit au directeur général
  missions:
    - Proposer la PSSI et ses déclinaisons, en suivre l'application
    - Animer l'appréciation des risques et suivre le plan de traitement
    - Rendre un avis de sécurité sur chaque projet et chaque achat SI
    - Conduire le programme de contrôle et d'audit
    - Coordonner la qualification et le signalement des incidents
    - Piloter la sensibilisation et la formation des professionnels
    - Assurer la veille et la relation avec le CERT Santé, l'ARS et l'ANSSI
    - Produire le tableau de bord et le rapport annuel de sécurité
  instances:
    - Point de veille sécurité (anime, hebdomadaire)
    - Comité opérationnel de sécurité (anime, mensuel)
    - Comité de sécurité du SI (secrétariat, trimestriel)
    - Comité stratégique du SI (présente le rapport, semestriel)
  moyens:
    budget_fonction: "80 k€ par an hors salaires et projets (indicatif)"
    acces: Lecture seule sur les consoles de sécurité et de supervision
  limites:
    - N'administre pas les systèmes de production
    - N'accepte aucun risque au nom d'un propriétaire métier
  suppleance: Ingénieur sécurité de la DSI, désigné et formé
  evaluation: Entretien annuel fondé sur le tableau de bord de sécurité
```

### Où rattacher le RSSI

Le rattachement du RSSI est l'une des questions les plus débattues de la gouvernance hospitalière, parce qu'elle oppose deux qualités difficiles à concilier : l'indépendance, qui donne du poids aux constats, et la proximité, qui donne de la prise sur la réalité technique. Aucune solution n'est parfaite ; chacune a un domaine de pertinence.

| Rattachement | Avantages | Risques | Pertinent lorsque |
|---|---|---|---|
| Direction générale | Autorité, indépendance | Éloignement technique | Établissement important, OSE |
| DSI | Proximité, réactivité | Juge et partie | Petite équipe, démarrage |
| Qualité et gestion des risques | Culture du risque, lien HAS | Légitimité technique faible | Démarche intégrée des risques |
| Affaires juridiques | Lien DPO et contrats | Dérive vers la conformité papier | Contexte contentieux |
| Établissement support du GHT | Vision territoriale | Éloignement des sites | GHT intégré |
| Prestataire à temps partagé | Expertise, coût maîtrisé | Faible ancrage local | Petit établissement |

Le rattachement à la DSI reste le plus répandu dans les établissements de taille modeste. Il fonctionne tant que le RSSI peut porter un constat défavorable à la DSI sans que celui-ci soit filtré, ce qui suppose que le directeur du SI accepte d'être contrôlé par l'un de ses collaborateurs. Le rattachement à la direction générale, ou à un directeur adjoint chargé de la qualité et des risques, est généralement considéré comme une bonne pratique dès que l'établissement atteint une taille significative ou qu'il relève d'une réglementation de type NIS, parce qu'il place la sécurité au niveau où se décident les risques et les budgets. Dans tous les cas, trois garanties comptent davantage que la ligne hiérarchique : un accès direct et écrit au directeur pour les alertes, un siège dans les instances d'arbitrage et un tableau de bord transmis sans réécriture. Une double ligne, hiérarchique vers la direction et fonctionnelle vers la DSI, combine souvent le meilleur des deux mondes, à condition d'être explicite dans la fiche de mission.

> **NOTE** — Dans un GHT désigné opérateur de services essentiels, la question du rattachement se pose à deux niveaux : celui du RSSI de groupement, interlocuteur naturel des autorités, et celui des référents de chaque établissement. Les modèles d'organisation territoriale sont comparés au {{ch:mutualisation-veille}}.

### Les relations : conseiller, prescrire, coopérer

Le RSSI ne commande à personne. Son influence repose sur l'autorité que lui délègue la direction, sur la confiance qu'il construit avec les équipes et sur la pertinence de ses avis. Il doit savoir dans quel registre il intervient, et le faire savoir.

#### Conseiller, prescrire, alerter

Le registre par défaut est le conseil : le RSSI éclaire une décision qui appartient à un autre, qu'il s'agisse du choix d'une solution de télésurveillance par un chef de service ou du calendrier de déploiement d'une messagerie sécurisée. Le deuxième registre est la prescription : lorsque la direction a validé une règle dans la PSSI (pas de compte d'administration sans second facteur, pas de télémaintenance sans passage par le bastion), le RSSI la fait appliquer et constate les écarts. Sa contrainte n'est alors que l'exécution d'une décision de direction, et c'est ce qui la rend légitime. Le troisième registre est l'alerte : lorsqu'un risque dépasse l'appétence déclarée par la direction et que le propriétaire ne le traite pas, le RSSI saisit le directeur par écrit, en décrivant le scénario, ses conséquences sur les soins et les options de traitement. L'alerte est rare, formelle et traçable ; un RSSI qui alerte chaque semaine n'est plus entendu.

Ce cadre éclaire la question du veto. Le RSSI ne bloque pas un projet par sa seule volonté ; il rend un avis, éventuellement défavorable, que l'autorité compétente suit ou non en assumant le risque. C'est le principe de l'homologation de sécurité, exigée par le RGS pour certains systèmes et recommandée plus largement : le RSSI instruit le dossier, l'autorité d'homologation décide. Un avis défavorable passé outre n'est pas un échec du RSSI s'il est écrit, motivé et archivé ; c'est la gouvernance qui fonctionne.

> **ASTUCE** — Remplacez le « non » par un « oui, si » : oui à l'application de télésurveillance, si l'hébergeur est certifié HDS, si les comptes sont nominatifs et si l'éditeur s'engage sur un délai de correction. Le métier obtient une réponse exploitable, et les conditions deviennent des exigences contractuelles.

#### Le RSSI et la DSI

La relation avec la DSI est la plus structurante et la plus délicate. La DSI met en œuvre l'essentiel des mesures techniques ; le RSSI en contrôle l'application et l'efficacité. Les frictions sont prévisibles : fenêtres de correctifs que l'exploitation juge trop risquées pour la disponibilité, droits d'administration que les techniciens estiment indispensables, projets livrés en retard qui sacrifient la recette de sécurité, budget commun dont chacun revendique une part, conduite des incidents. Ces tensions sont saines si elles sont arbitrées ; elles deviennent destructrices lorsqu'elles se règlent dans les couloirs.

Quelques règles simples les rendent productives. La sécurité dispose d'un portefeuille de projets intégré à celui de la DSI, et non d'une liste parallèle. Le RSSI n'administre pas la production ; il dispose d'un accès en lecture aux consoles de sécurité (détection sur les terminaux, scanner de vulnérabilités, collecte des journaux) pour vérifier sans dépendre de la bonne volonté de quiconque. Un point hebdomadaire réunit le RSSI et les responsables d'exploitation et de réseau. Les désaccords persistants montent au comité de sécurité, avec les arguments des deux parties. En cas d'incident, la DSI conduit la réponse technique, le RSSI qualifie, coordonne les signalements et prépare la bascule vers la cellule de crise (voir {{ch:incidents-crise}}). Enfin, les constats du RSSI sont formulés en risques et non en fautes : un serveur non corrigé est un risque à traiter, pas une négligence à dénoncer.

### La maîtrise d'ouvrage, propriétaire de ses risques

Un risque appartient à celui qui porte l'activité menacée et en subit les conséquences. Le risque d'indisponibilité du logiciel de bloc appartient au responsable du bloc ; celui d'une erreur d'identité dans le système de laboratoire, au biologiste responsable ; celui d'une fuite des données du PMSI, au médecin responsable de l'information médicale ; celui d'une interruption du circuit du médicament, au pharmacien gérant. Ce principe, simple à énoncer, est contre-intuitif à l'hôpital, où les métiers ont longtemps considéré la sécurité informatique comme l'affaire de l'informatique. Il a pourtant une conséquence pratique majeure : seul le propriétaire peut arbitrer entre le coût d'une mesure, la gêne qu'elle impose aux soignants et le risque qu'elle réduit.

Le propriétaire exprime ses besoins de disponibilité, d'intégrité, de confidentialité et de preuve (voir {{ch:dicp-risque}}), participe à l'analyse de risques, choisit le traitement et accepte le risque résiduel. Le RSSI fournit la méthode, anime l'analyse et suit le traitement ; la DSI met en œuvre ; la direction fixe le cadre et tranche les risques majeurs. Les propriétaires sont identifiés dans la cartographie applicative, faute de quoi le principe reste théorique.

| Activité | Direction | Métier propriétaire | DSI | RSSI |
|---|---|---|---|---|
| Fixer l'appétence au risque | A | C | C | R |
| Exprimer les besoins DICP | I | A, R | C | C |
| Conduire l'analyse de risques | I | A | C | R |
| Mettre en œuvre les mesures | I | C | A, R | C |
| Accepter un risque résiduel modéré | I | A, R | C | C |
| Accepter un risque résiduel élevé | A | R | C | C |
| Contrôler l'efficacité des mesures | I | I | C | A, R |

#### Jusqu'où accepter un risque

Accepter un risque est une décision légitime : aucun établissement ne peut tout traiter, et un refus systématique paralyserait les projets. Encore faut-il que l'acceptation soit éclairée, formelle, limitée dans le temps et prononcée par la bonne personne. La direction fixe d'abord son appétence au risque, c'est-à-dire les niveaux qu'elle tolère et ceux qu'elle refuse en toutes circonstances. Une grille d'acceptation en découle.

| Niveau résiduel | Qui peut accepter | Durée maximale | Conditions |
|---|---|---|---|
| Faible | Propriétaire métier | 3 ans | Inscription au registre |
| Modéré | Propriétaire, après avis du RSSI | 1 an | Mesures compensatoires écrites |
| Élevé | Direction ou comité de sécurité | 6 mois | Plan de traitement financé |
| Critique | Personne | Sans objet | Traitement immédiat ou arrêt |

Certains risques ne peuvent pas être acceptés, quel que soit le niveau hiérarchique. Une obligation légale ne se négocie pas : on ne décide pas de ne pas notifier une violation de données ni de confier des données de santé à un hébergeur non certifié lorsque le régime HDS s'applique. On n'accepte pas non plus un risque pour autrui sans son accord : l'établissement qui maintient une interconnexion non sécurisée avec le GHT expose ses partenaires, et le patient dont le dossier est consultable sans traçabilité n'a rien accepté. Une acceptation ne vaut que si son signataire dispose de l'autorité et du budget pour traiter le risque : un cadre de santé ne peut accepter un risque dont le traitement coûterait 200 k€. Enfin, l'acceptation tacite, celle qui résulte de l'inaction, est la pire de toutes : le risque existe, personne ne l'a décidé et personne ne le réexaminera. Les méthodes de calcul des niveaux sont détaillées au {{ch:appreciation-risques}}.

La fiche d'acceptation rend la décision traçable. Elle tient sur une page.

```text
FICHE D'ACCEPTATION DE RISQUE RÉSIDUEL                  Réf. : RISQ-2026-014
Établissement : Centre hospitalier des Alizés (scénario fictif)
Actif : serveur d'archivage et de communication d'images (PACS)
Scénario : exploitation d'une vulnérabilité critique non corrigée,
           chiffrement des images, arrêt de la consultation des examens
Niveau initial : critique   (gravité 4, vraisemblance 4)
Mesures compensatoires :
  - flux limités aux modalités et aux postes de diagnostic
  - accès distant de l'éditeur ouvert uniquement sur fenêtre planifiée
  - surveillance renforcée des journaux, revue au point de veille
Niveau résiduel : élevé     (gravité 4, vraisemblance 2)
Motif : correctif non qualifié par l'éditeur sur la version installée
Échéance : 90 jours, réexamen au comité de sécurité du trimestre suivant
Propriétaire du risque : chef de pôle imagerie            Signature : ....
Avis du RSSI : favorable sous conditions                   Signature : ....
Décision : directeur général adjoint, par délégation       Signature : ....
```

> **ATTENTION** — Une acceptation sans date d'échéance devient une acceptation définitive. Toute fiche porte une échéance et un réexamen inscrit à l'ordre du jour d'une instance ; à l'échéance, le risque est traité, l'acceptation renouvelée explicitement ou le service arrêté.

### Les autres alliés de la sécurité

Le RSSI n'est pas la seule fonction de maîtrise des risques à l'hôpital. Il travaille avec plusieurs partenaires dont les périmètres se recouvrent partiellement, et l'efficacité de l'ensemble dépend de la clarté des interfaces.

- **Délégué à la protection des données** — Obligatoire pour les organismes publics (art. 37 du RGPD), il conseille et contrôle la conformité des traitements, en toute indépendance. RSSI et DPO partagent la sécurité des données personnelles, les AIPD et la gestion des violations. Le cumul des deux fonctions, fréquent dans les petites structures, expose à un conflit d'intérêts que les lignes directrices européennes sur le DPO invitent à examiner, puisque le DPO doit pouvoir contrôler les moyens que le RSSI a définis.
- **Qualité et gestion des risques** — Elle apporte ses méthodes (cartographie des risques, analyse des événements indésirables, préparation de la certification HAS) et ses circuits de signalement. Intégrer les risques numériques à la cartographie générale des risques de l'établissement évite deux registres concurrents.
- **Identitovigilance** — L'intégrité des identités est un enjeu de sécurité du patient autant que de sécurité du SI ; la cellule d'identitovigilance et le RSSI partagent les sujets de doublons, d'usurpation et de traçabilité des fusions.
- **Ingénierie biomédicale** — Les dispositifs médicaux connectés, souvent anciens et télémaintenus, figurent parmi les actifs les plus exposés ; leur sécurisation exige une responsabilité partagée et un inventaire commun.
- **Direction des soins et encadrement** — Les cadres de santé sont les relais naturels de la sensibilisation et les premiers témoins des contournements : postes partagés ouverts, mots de passe affichés, accès génériques. Rien ne change au lit du patient sans eux.
- **DIM, DRH, services techniques, juridique, achats et communication** — Le DIM pour la confidentialité des données médicales et de leurs exploitations ; la DRH pour les arrivées, départs, la charte et les suites disciplinaires ; les services techniques pour l'énergie, la climatisation et la gestion technique du bâtiment ; le juridique et les achats pour les clauses ; la communication pour la crise.

### Trois étages d'instances : veiller, arbitrer, piloter

Les instances de sécurité ont un seul objet : produire des décisions. Une réunion qui informe sans décider est un coût, non un contrôle. Le principe directeur est de s'appuyer sur les instances existantes autant que possible et de n'en créer que lorsqu'une fonction n'est remplie nulle part. Trois étages se distinguent, par leur horizon et par le niveau des décisions qu'ils prennent.

| Étage | Instance | Rythme | Participants | Décisions |
|---|---|---|---|---|
| Veille | Point de veille | Hebdomadaire | RSSI, exploitation, réseau | Correctifs urgents, alertes |
| Veille | Comité opérationnel | Mensuel | RSSI, DSI, biomédical, référents | Suivi des actions, indicateurs |
| Arbitrage | Comité de sécurité du SI | Trimestriel | Direction, DSI, RSSI, DPO, CME, soins | Acceptations, priorités, dérogations |
| Pilotage | Comité stratégique ou directoire | Semestriel | Direction générale, président de CME | Appétence, budget, PSSI |
| Pilotage | Conseil de surveillance | Annuel | Membres du conseil | Information sur le risque |

#### Les instances de veille

Le point de veille hebdomadaire, d'une demi-heure, passe en revue les alertes du CERT Santé et du CERT-FR, les vulnérabilités exploitées touchant des produits présents dans l'établissement, les résultats des scans et les incidents de la semaine ; il décide des correctifs urgents et de leur fenêtre. Le comité opérationnel mensuel suit l'avancement du plan d'actions, examine les indicateurs (taux de correction dans les délais, comptes à privilèges, résultats des tests de restauration) et prépare les sujets à faire arbitrer. Ces instances sont techniques ; elles produisent des listes d'actions avec responsables et échéances.

#### L'instance d'arbitrage

Le comité de sécurité du SI, trimestriel, est l'instance pivot. Présidé par un membre de la direction, il réunit la DSI, le RSSI, le DPO, la qualité, un représentant de la CME et de la direction des soins. Son ordre du jour type tient en cinq points : incidents significatifs du trimestre et retours d'expérience ; fiches d'acceptation de risque à valider ou à renouveler ; dérogations à la PSSI ; conflits de priorité entre projets ; évolution des indicateurs. Il peut fusionner avec un comité existant de gestion des risques ou de sécurité de l'information, pourvu que la sécurité numérique y dispose d'un temps réservé et que ses décisions soient tracées.

#### Les instances de pilotage

Au niveau stratégique, le comité stratégique du SI ou le directoire examine au moins deux fois par an la trajectoire de sécurité, fixe l'appétence au risque, valide la PSSI et arbitre le budget. Cette séance peut tenir lieu de revue de direction du système de management de la sécurité (voir {{ch:smsi}}). La directive NIS 2 demande aux organes de direction des entités concernées d'approuver les mesures de gestion des risques et de se former ; quel que soit le statut de l'établissement au regard de sa transposition, ce principe de responsabilité de la direction est une bonne pratique. Le conseil de surveillance reçoit une information annuelle sur l'exposition au risque numérique, et la CME est saisie des sujets qui touchent la pratique médicale, comme les règles d'accès au dossier. Les instances représentatives du personnel, en particulier le comité social d'établissement, sont consultées sur la charte informatique et sur les dispositifs de contrôle de l'activité des agents. La cellule de crise, enfin, n'est pas une instance permanente ; sa composition et son fonctionnement sont décrits à l'{{ch:cellule-de-crise}}. Les indicateurs présentés à chaque étage sont proposés à l'{{ch:tableau-de-bord-securite}}.

### Les moyens de la fonction

#### Effectifs

Il n'existe pas de norme réglementaire fixant l'effectif d'une équipe de sécurité hospitalière. Les ordres de grandeur suivants, indicatifs, correspondent à des organisations observées couramment et doivent être recalés selon le périmètre réel (nombre de sites, exposition, statut d'opérateur régulé, part d'externalisation).

| Structure | Effectif sécurité indicatif | Organisation type |
|---|---|---|
| Établissement de moins de 300 lits, médico-social | 0,2 à 0,5 ETP | RSSI mutualisé et référent local |
| Centre hospitalier de 300 à 800 lits | 1 à 2 ETP | RSSI et ingénieur sécurité |
| Établissement de plus de 800 lits, CHU | 3 à 8 ETP | Gouvernance, technique, détection |
| GHT de cinq à dix établissements | 2 à 5 ETP au groupement | RSSI de GHT et correspondants |

Ces chiffres ne comptent que la fonction de sécurité proprement dite. Les tâches de sécurité exécutées par les administrateurs de la DSI (correctifs, comptes, sauvegardes) et les prestations externalisées (centre de surveillance, audits) s'y ajoutent. Un RSSI seul dans un établissement de 650 lits peut tenir la gouvernance et le pilotage ; il ne peut pas, en plus, analyser les alertes de détection ni conduire lui-même les audits techniques.

#### Budget

Il faut distinguer le budget de la fonction et le budget de la sécurité. Le premier couvre ce dont le RSSI a besoin pour travailler : formation (cinq à dix jours par an), abonnements de veille, outils propres (scanner de vulnérabilités, plateforme de simulation d'hameçonnage, outil de gestion des risques), budget d'audit, supports de sensibilisation. Pour un établissement de la taille du CHA, il représente un ordre de grandeur de 60 à 120 k€ par an hors salaires, à recaler sur devis. Le second regroupe les projets et services de sécurité, généralement inscrits au budget de la DSI, que l'on recommande couramment de situer entre 5 et 10 % du budget SI. Les deux budgets sont détaillés au {{ch:aspects-financiers-securite}}.

#### Temps et continuité

L'emploi du temps d'un RSSI est un indicateur de maturité. Lorsque plus de la moitié de son temps passe dans la gestion d'incidents et les urgences, l'organisation est défaillante : la prévention n'est plus faite et la fonction s'épuise. Une répartition soutenable consacre environ un cinquième au pilotage et aux instances, un tiers aux projets, le reste se partageant entre contrôle, sensibilisation, veille et incidents. La fonction doit enfin avoir un suppléant désigné et formé : un RSSI unique, sans relais, est lui-même un point de défaillance, en vacances comme en crise.

### Scénario : la première année d'un RSSI

**Scénario fictif.** Le CHA recrute son premier RSSI à temps plein, rattaché au directeur du SI. Les trois premiers mois sont consacrés à l'écoute : entretiens avec les chefs de pôle, la direction des soins, le biomédical et le DPO, inventaire des documents existants, lecture des incidents des deux dernières années. Le RSSI propose une fiche de mission que le directeur général signe, avec un accès direct pour les alertes. Au cinquième mois, une vulnérabilité critique touche le système d'imagerie ; l'éditeur n'a pas qualifié le correctif sur la version installée et le chef de pôle refuse une mise à jour qui pourrait interrompre l'activité. Plutôt que d'imposer le correctif ou de laisser faire, le RSSI organise en quarante-huit heures une réunion avec le chef de pôle, l'exploitation et l'éditeur : réduction des flux, fermeture de l'accès distant permanent, surveillance renforcée. Le risque, ramené de critique à élevé, est accepté pour quatre-vingt-dix jours par le directeur adjoint, sur la fiche présentée plus haut ; le correctif est déployé au soixante-dixième jour.

L'épisode révèle l'absence d'instance d'arbitrage. Le RSSI propose de transformer le comité trimestriel de gestion des risques en comité de sécurité du SI élargi, plutôt que d'en créer un nouveau. Au neuvième mois, un audit fait apparaître que des comptes d'intérimaires restent actifs plusieurs semaines après leur départ ; le constat, présenté en risque et non en faute, débouche sur un projet commun DRH-DSI d'alimentation automatique des départs. Au bilan de la première année, le directoire décide de rattacher le RSSI au directeur adjoint chargé de la qualité et des risques, avec une ligne fonctionnelle vers la DSI, et finance un poste d'ingénieur sécurité. Le directeur du SI soutient cette évolution : elle le libère d'un rôle de contrôleur de ses propres équipes qu'il n'avait jamais souhaité.

### Erreurs fréquentes

- **RSSI alibi** — Nommé pour répondre à une exigence, sans moyens ni accès à la direction, il signe des documents et porte la responsabilité morale de risques qu'il ne peut traiter.
- **RSSI administrateur** — Absorbé par la configuration des outils, il ne pilote plus et contrôle son propre travail.
- **RSSI censeur** — Il dit non par principe ; les métiers le contournent, et les projets se font sans lui.
- **RSSI pompier** — Il passe ses semaines en incidents ; la prévention est abandonnée, ce qui garantit de nouveaux incidents.
- **Acceptation tacite** — Les risques connus restent sans décision ni échéance, et personne ne peut dire qui les a acceptés.
- **Comités sans décision** — Les instances se succèdent, présentent des indicateurs et ne tranchent rien.
- **Cumul non réfléchi** — RSSI, DPO et administrateur dans la même personne, sans analyse des conflits d'intérêts ni du temps disponible.
- **Fonction sans suppléant** — Le départ ou l'absence du RSSI fait disparaître la mémoire et la continuité de la fonction.

### En résumé

- Le RSSI pilote, conseille, contrôle et, lorsque c'est nécessaire, alerte ; il n'administre pas, n'achète pas seul et n'accepte aucun risque à la place des métiers.
- Une fiche de mission signée par le directeur fixe son périmètre, son rattachement, ses accès, ses limites et sa suppléance.
- Le rattachement importe moins que trois garanties : accès direct au directeur, siège dans les instances d'arbitrage, tableau de bord non filtré.
- Le RSSI agit selon trois registres, conseil, prescription d'une règle validée et alerte écrite ; un avis défavorable passé outre mais tracé est une gouvernance qui fonctionne.
- La relation avec la DSI est productive lorsqu'elle repose sur un portefeuille commun, un accès en lecture aux consoles et des arbitrages formels.
- Chaque risque a un propriétaire métier ; l'acceptation est éclairée, écrite, datée, limitée et prononcée au niveau qui dispose de l'autorité et du budget.
- Trois étages d'instances, veille, arbitrage et pilotage, transforment les constats en décisions, de préférence en s'appuyant sur les instances existantes.
- Les effectifs et budgets se raisonnent en ordres de grandeur selon la taille ; une fonction de sécurité sans suppléant est elle-même un point de défaillance.
