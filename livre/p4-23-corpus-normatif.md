## Le corpus normatif et méthodologique

Le chapitre précédent a posé ce que la loi impose (voir {{ch:cadre-juridique}}) ; celui-ci présente ce que la profession a codifié pour y parvenir : normes internationales, méthodes d'analyse de risques, référentiels et guides des autorités françaises, cadres de pilotage venus d'outre-Atlantique. Un RSSI hospitalier en croise une quinzaine par an, et le risque n'est pas l'ignorance mais la dispersion : un plan d'action par référentiel, des preuves rassemblées six fois, des équipes lassées. L'objectif est double : savoir ce que vaut chaque texte (obligatoire, contractuel ou simplement recommandé) et construire un dispositif unique qui réponde à tous sans refaire le travail.

### Normes, référentiels, guides : des forces inégales

Les mots sont souvent employés indifféremment ; leur force juridique ne l'est pas. Une norme est un document établi par consensus et approuvé par un organisme reconnu (ISO, CEN, AFNOR). En droit français, un décret de 2009 relatif à la normalisation pose le principe : la norme est d'application volontaire, sauf si un arrêté la rend obligatoire. Elle devient pourtant contraignante par d'autres voies : un contrat ou un cahier des clauses techniques qui l'exige, un référentiel réglementaire qui y renvoie (le référentiel HDS s'appuie sur ISO/IEC 27001), ou un juge qui y voit l'état de l'art pour apprécier une faute. Un référentiel est un ensemble d'exigences publié par une autorité ; il est opposable lorsqu'un texte le prévoit, comme certains référentiels de la PGSSI-S rendus opposables par arrêté. Un guide d'autorité, celui de l'ANSSI ou de la CNIL, n'a pas de force obligatoire, mais c'est à son aune qu'un contrôleur apprécie le caractère « approprié » des mesures exigé par le RGPD ou NIS 2. Une bonne pratique professionnelle (CIS Controls, ITIL) reste indicative.

| Type | Émetteur | Force | Exemple |
|---|---|---|---|
| Loi, règlement, décret | UE, Parlement, gouvernement | Obligatoire | RGPD, CSP, NIS 2 |
| Référentiel opposable | Autorité, par arrêté | Obligatoire sur son périmètre | Identification électronique, HDS |
| Norme | ISO, CEN, AFNOR | Volontaire, sauf contrat ou renvoi | ISO/IEC 27001 |
| Guide d'autorité | ANSSI, CNIL, ANS | Recommandé, base des contrôles | Hygiène informatique |
| Bonne pratique | Communautés, clubs | Indicative | CIS Controls, ITIL 4 |

Cette gradation dicte la stratégie. Ce qui est obligatoire se respecte sur tout le périmètre visé, avec preuves. Ce qui est volontaire se choisit, et le choix doit être motivé : refuser une certification ISO 27001 se défend, ignorer les mesures du guide d'hygiène de l'ANSSI après un incident se défend beaucoup plus mal.

### La famille ISO/IEC 27000

#### ISO/IEC 27001:2022 et 27002:2022

ISO/IEC 27001 spécifie les exigences d'un système de management de la sécurité de l'information (SMSI). Ses clauses 4 à 10 suivent la structure commune aux normes de management : contexte et parties intéressées, leadership, planification (appréciation et traitement des risques en 6.1, objectifs), support (ressources, compétences, sensibilisation, documentation), fonctionnement, évaluation des performances (indicateurs, audit interne, revue de direction) et amélioration. L'annexe A, réorganisée en 2022, compte 93 mesures réparties en quatre thèmes : 37 organisationnelles, 8 liées aux personnes, 14 physiques et 34 technologiques. L'établissement les compare aux résultats de son analyse de risques et justifie, dans la déclaration d'applicabilité, celles qu'il retient ou exclut. La certification, délivrée par un organisme accrédité, vaut trois ans avec des audits de surveillance annuels ; la transition des certificats de la version 2013 vers la version 2022 s'est achevée fin octobre 2025. Un amendement de 2024 demande de considérer le changement climatique dans l'analyse du contexte, ce qui n'a rien d'abstrait pour un établissement exposé aux cyclones.

ISO/IEC 27002:2022 est le guide de mise en œuvre de ces 93 mesures : objectif, recommandations, informations complémentaires. Elle introduit cinq attributs qui permettent de trier les mesures autrement que par thème : type de mesure (préventive, détective, corrective), propriétés de sécurité (confidentialité, intégrité, disponibilité), concepts de cybersécurité (identifier, protéger, détecter, répondre, rétablir), capacités opérationnelles et domaines de sécurité. Onze mesures sont apparues en 2022, dont le renseignement sur les menaces (5.7), la sécurité des services cloud (5.23), la préparation des TIC à la continuité (5.30), la surveillance des activités (8.16) et la prévention des fuites de données (8.12). Les concepts de cybersécurité reprennent les cinq fonctions historiques du NIST CSF, ce qui facilite les correspondances.

#### Les normes satellites

ISO/IEC 27005:2022 outille la clause 6.1 et distingue une approche par événements, proche d'EBIOS RM, et une approche par actifs. ISO 27799:2016 adapte les mesures de 27002 à la santé : identification des patients, accès d'urgence, journalisation des accès au dossier. ISO/IEC 27701 étend le SMSI à la vie privée, avec des exigences distinctes pour responsable de traitement et sous-traitant ; elle sert de pont vers le RGPD sans valoir conformité. ISO/IEC 27017 et 27018 s'exigent d'un hébergeur ou d'un éditeur SaaS ; ISO/IEC 27035 structure la procédure d'incident que NIS 2 et le CSP supposent.

| Norme | Objet | Certifiable | Usage hospitalier |
|---|---|---|---|
| ISO/IEC 27001:2022 | Exigences du SMSI | Oui | Cadre du SMSI, socle HDS |
| ISO/IEC 27002:2022 | Guide des 93 mesures | Non | Rédaction des mesures |
| ISO/IEC 27005:2022 | Risques de sécurité | Non | Méthode de la clause 6.1 |
| ISO 27799:2016 | Mesures pour la santé | Non | Lecture sectorielle |
| ISO/IEC 27701 | Vie privée | Oui | Pont vers le RGPD |
| ISO/IEC 27017 et 27018 | Cloud, données dans le cloud | En extension | Exigences aux hébergeurs |
| ISO/IEC 27035 | Gestion des incidents | Non | Procédure d'incident |

> **NOTE** — ISO 27799:2016 repose sur la structure de 27002:2013 ; sa correspondance avec la numérotation 2022 n'est pas directe et sa révision est à suivre. De même, ISO/IEC 27701 a été révisée en 2025 pour devenir une norme de système de management autonome : vérifier la version visée par un contrat avant de l'exiger.

Le SMSI lui-même et la démarche de certification sont détaillés aux {{ch:smsi}} et {{ch:certification-iso27001}}.

### Continuité, risque et services : ISO 22301, ISO 31000, ISO/IEC 20000 et ITIL

ISO 22301:2019 spécifie un système de management de la continuité d'activité : analyse des impacts sur l'activité, durées maximales d'interruption, stratégies de continuité, plans, exercices. Elle concerne l'établissement entier et non la seule DSI : la continuité du circuit du médicament ou des urgences en cas de panne du DPI relève de cette logique, de même que l'organisation face à un cyclone ou à un séisme. Elle s'articule avec la mesure 5.30 de 27001 (préparation des TIC) et alimente le PCA et le PRA du système d'information (voir {{ch:pca-pra}}). ISO 31000:2018 fournit des lignes directrices de management du risque, non certifiables, communes à tous les domaines. Son intérêt hospitalier est d'offrir un vocabulaire partagé avec la direction qualité et gestion des risques, qui raisonne en cartographie des risques, AMDEC et analyse préliminaire des risques : un risque cyber doit pouvoir figurer dans la même cartographie que le risque infectieux.

ISO/IEC 20000-1:2018 spécifie un système de management des services informatiques : catalogue, niveaux de service, gestion des incidents, des problèmes, des changements, des configurations, des capacités. Elle est certifiable et figurait parmi les sources du référentiel HDS initial. ITIL 4, publié en 2019, est un recueil de bonnes pratiques de gestion des services organisé autour de 34 pratiques ; il ne certifie pas une organisation mais des personnes. Pour la sécurité, l'apport est concret : un changement non maîtrisé ou une configuration non inventoriée est une vulnérabilité, et une gestion des incidents de service bien rodée est la première marche de la gestion des incidents de sécurité. COBIT 2019, enfin, est un cadre de gouvernance de l'informatique apprécié des auditeurs des comptes ; il fournit des objectifs de contrôle utiles pour préparer les contrôles généraux informatiques.

### Les méthodes d'appréciation des risques

EBIOS Risk Manager, publiée par l'ANSSI en 2018 avec le Club EBIOS, est la méthode de référence en France. Elle se déroule en cinq ateliers : cadrage et socle de sécurité (missions, valeurs métier, événements redoutés, conformité au socle existant) ; sources de risque et objectifs visés ; scénarios stratégiques, qui décrivent les chemins d'attaque à travers l'écosystème (éditeurs, prestataires de maintenance, laboratoires partenaires, établissements du GHT) ; scénarios opérationnels, qui détaillent les modes opératoires techniques ; traitement du risque et plan d'amélioration. Sa force est de partir des valeurs métier et de l'écosystème, ce qui convient à un hôpital dont la surface d'attaque passe largement par les tiers. Le cycle stratégique se refait tous les deux à trois ans, l'opérationnel à chaque évolution majeure ; les premiers ateliers réunissent directeurs et chefs de pôle, les derniers l'équipe technique.

MEHARI, développée par le CLUSIF, s'appuie sur une base de connaissances qui relie scénarios de risque, services de sécurité et questionnaires d'audit ; elle convient aux établissements qui veulent une évaluation outillée et exhaustive de leurs mesures. FAIR, standard de l'Open Group, quantifie le risque en fréquence et en pertes financières ; il sert à éclairer des arbitrages budgétaires plutôt qu'à remplacer une méthode qualitative. Quelle que soit la méthode, trois règles valent : les échelles de gravité doivent parler de soins (retard de prise en charge, erreur d'identité, divulgation d'un dossier psychiatrique), les résultats doivent rejoindre la cartographie institutionnelle des risques, et l'analyse doit être refaite après tout incident significatif. La mise en œuvre est détaillée au {{ch:appreciation-risques}}.

### Les référentiels français : PGSSI-S, ANSSI, CNIL et HDS

#### La PGSSI-S

La politique générale de sécurité des systèmes d'information de santé, publiée par l'ANS, réunit des principes fondateurs, des référentiels techniques (identification électronique des acteurs, imputabilité, force probante des documents) et des guides pratiques destinés aux structures et aux industriels. Sa force est hétérogène : certains référentiels sont rendus opposables par arrêté, le reste vaut recommandation, et les exigences reprises dans les référentiels du Ségur du numérique conditionnent le financement des éditeurs. La lecture utile consiste à repérer, document par document, ce qui est opposable, ce qui est exigé par un financement et ce qui reste conseil.

#### Les guides de l'ANSSI

Le guide d'hygiène informatique (2017) décline 42 mesures, chacune repérée par un niveau standard ou renforcé : inventaire, gestion des comptes et des droits, mises à jour, authentification, sécurisation des postes et du réseau, administration, sauvegardes, nomadisme. C'est le socle le plus efficace pour un établissement qui part de loin, et le premier document qu'un inspecteur demandera de confronter au terrain. Les recommandations sur Active Directory décrivent le modèle d'administration en tiers (tier 0 pour l'annuaire et les contrôleurs de domaine, tier 1 pour les serveurs, tier 2 pour les postes) et les points de contrôle associés ; l'outil ouvert ORADAD de l'ANSSI collecte la configuration de l'annuaire pour en faire l'analyse. Les recommandations relatives à l'administration sécurisée imposent un poste d'administration dédié, des comptes d'administration distincts et un accès par bastion journalisé. D'autres guides complètent l'ensemble : homologation de sécurité, cartographie du SI, exercices de crise cyber, sauvegardes, externalisation.

#### Le guide de la CNIL et le référentiel HDS

Le guide de la sécurité des données personnelles de la CNIL, mis à jour régulièrement, traduit l'article 32 du RGPD en fiches pratiques : authentification, habilitations, traçabilité, sauvegardes, sous-traitance, chiffrement. Avec la délibération de 2022 sur les mots de passe et la recommandation de 2021 sur la journalisation, il forme la grille de lecture implicite de l'autorité en cas de contrôle.

Le référentiel HDS n'est pas une norme volontaire mais la condition d'exercice de l'hébergement de données de santé pour le compte de tiers. Sa première version s'appuyait sur ISO/IEC 27001, complétée d'exigences issues d'ISO/IEC 20000-1 et d'ISO/IEC 27018 ; la version publiée en 2024 ajoute la localisation des données dans l'Espace économique européen et la transparence sur les transferts et les accès depuis des pays tiers, avec une période de transition à vérifier. Le programme CaRE, lancé fin 2023, ajoute enfin des objectifs financés (sauvegardes, exercices de crise, réduction de l'exposition) qui fonctionnent comme un référentiel de fait ; ses phases et ses critères évoluent et doivent être suivis auprès de l'ARS. L'hébergement est traité au {{ch:hebergement-hds-cloud}}.

### Les cadres internationaux de pilotage : NIST CSF 2.0 et CIS Controls

Le NIST Cybersecurity Framework, publié dans sa version 2.0 en février 2024, organise la cybersécurité en six fonctions : gouverner (GV), identifier (ID), protéger (PR), détecter (DE), répondre (RS) et rétablir (RC). La fonction « gouverner », nouvelle, regroupe la stratégie, les rôles, la politique et la gestion du risque lié aux fournisseurs. Chaque fonction se décline en catégories (PR.AA pour l'identité et l'authentification, DE.CM pour la surveillance continue, RC.RP pour l'exécution du plan de rétablissement) puis en sous-catégories. Le cadre propose des profils, actuel et cible, dont l'écart donne la feuille de route, et quatre niveaux de mise en œuvre, de partiel à adaptatif. Non certifiable et sans valeur juridique en France, il se prête au dialogue avec une direction générale : six fonctions tiennent sur une page.

Les CIS Controls v8 proposent 18 mesures prioritaires, déclinées en mesures élémentaires réparties en trois groupes de mise en œuvre (IG1 à IG3) selon la maturité et les ressources. IG1, l'hygiène de base, est un bon point de départ pour un hôpital de proximité sans équipe sécurité. L'ENISA a par ailleurs publié en 2020 des lignes directrices pour les achats de cybersécurité dans les hôpitaux, utiles pour rédiger les clauses des marchés. Ces cadres servent aussi à mesurer la maturité dans le temps (voir {{ch:modeles-maturite}}).

### Certifier, qualifier, homologuer, se conformer

Un fournisseur « certifié ISO 27001 » sur un périmètre qui n'inclut pas le service acheté n'apporte aucune garantie ; un établissement « conforme » parce qu'il a rempli un questionnaire n'a rien démontré. La certification est l'attestation, par un organisme tiers accrédité (le COFRAC en France), qu'un système de management ou un service répond à une norme sur un périmètre défini. La qualification est délivrée par l'ANSSI à des prestataires de confiance ou à des services : audit (PASSI), réponse aux incidents (PRIS), détection (PDIS), informatique en nuage (SecNumCloud). La certification de produits (CSPN, Critères communs) atteste la résistance d'un produit évalué par un laboratoire agréé (CESTI). L'homologation est une décision interne : l'autorité de l'établissement accepte formellement les risques résiduels d'un système avant sa mise en service, sur la base d'un dossier ; elle est exigée par le RGS pour les téléservices. La conformité, enfin, est l'état de respect d'un texte, qui se démontre par des preuves et n'est jamais certifiée en tant que telle.

| Notion | Qui atteste | Objet | Exemple |
|---|---|---|---|
| Certification | Organisme accrédité | Système de management, service | ISO 27001, HDS |
| Qualification | ANSSI | Prestataire, service de confiance | PASSI, PRIS, SecNumCloud |
| Certification de produit | ANSSI, après CESTI | Produit de sécurité | CSPN, Critères communs |
| Homologation | Autorité de l'établissement | Système avant mise en service | Portail patient |
| Conformité | L'établissement, sous contrôle | Respect d'un texte | RGPD, NIS 2 |

> **ATTENTION** — Un certificat se lit avec son périmètre et sa déclaration d'applicabilité. Exiger ces deux documents dans tout marché d'hébergement ou de SaaS, et vérifier que le service acheté, le site et les équipes d'exploitation y figurent.

### Articuler les référentiels sans multiplier les audits

La méthode qui fonctionne repose sur un référentiel pivot et un catalogue unique de mesures. Le pivot fournit la structure : ISO/IEC 27001 si l'établissement vise un SMSI, NIS 2 s'il est entité essentielle et doit d'abord démontrer sa conformité. Le catalogue recense chaque mesure une seule fois, avec un identifiant stable, un responsable, une preuve attendue et les exigences qu'elle couvre dans chaque référentiel. Chaque audit devient une projection du catalogue plutôt qu'un dossier à reconstituer. Le tableau suivant donne des correspondances indicatives entre référentiels ; elles ne sont jamais parfaites, et une mesure peut couvrir partiellement une exigence.

| Exigence | ISO 27001:2022 | NIS 2 art. 21 | NIST CSF 2.0 | Source française |
|---|---|---|---|---|
| Politique, risques | 5.1, clause 6.1 | 2 a | GV.PO, ID.RA | EBIOS RM, PGSSI-S |
| Incidents | 5.24 à 5.28 | 2 b | RS.MA | Signalement CSP |
| Continuité, sauvegardes | 5.30, 8.13 | 2 c | RC.RP, PR.DS | CaRE |
| Fournisseurs, cloud | 5.19 à 5.23 | 2 d | GV.SC | HDS, SecNumCloud |
| Vulnérabilités | 8.8 | 2 e | ID.RA | Hygiène ANSSI |
| Formation | 6.3 | 2 g | PR.AT | Hygiène ANSSI |
| Cryptographie | 8.24 | 2 h | PR.DS | RGS |
| Accès, MFA | 5.15 à 5.18, 8.5 | 2 i et j | PR.AA | Identification PGSSI-S |

Le catalogue se tient dans un tableur ou un outil de gestion de la conformité ; l'essentiel est de pouvoir calculer la couverture de chaque référentiel. Le script suivant en donne le principe sur un extrait :

```python
EXIGENCES: dict[str, set[str]] = {
    "ISO 27001": {"5.24", "5.30", "8.5", "8.13", "8.15"},
    "NIS 2": {"21.2.b", "21.2.c", "21.2.i", "21.2.j"},
    "NIST CSF": {"PR.AA", "PR.DS", "DE.CM", "RS.MA", "RC.RP"},
}

CATALOGUE: dict[str, set[str]] = {
    "SAUV-01 sauvegardes hors ligne testées": {
        "ISO 27001:8.13",
        "NIS 2:21.2.c",
        "NIST CSF:PR.DS",
        "NIST CSF:RC.RP",
    },
    "AUTH-02 MFA accès distants": {"ISO 27001:8.5", "NIS 2:21.2.j", "NIST CSF:PR.AA"},
    "JOUR-03 journaux centralisés": {"ISO 27001:8.15", "NIST CSF:DE.CM"},
    "INC-04 procédure d'incident": {"ISO 27001:5.24", "NIS 2:21.2.b", "NIST CSF:RS.MA"},
}


def couverture(
    exigences: dict[str, set[str]], catalogue: dict[str, set[str]]
) -> dict[str, set[str]]:
    """Renvoie, par référentiel, les exigences non couvertes par une mesure."""
    couvertes = {ref for refs in catalogue.values() for ref in refs}
    return {
        cadre: {ex for ex in attendues if f"{cadre}:{ex}" not in couvertes}
        for cadre, attendues in exigences.items()
    }


for cadre, manquantes in couverture(EXIGENCES, CATALOGUE).items():
    total = len(EXIGENCES[cadre])
    taux = 100 * (total - len(manquantes)) / total
    print(f"{cadre:<10} {taux:5.1f} %  manquantes : {sorted(manquantes) or '-'}")
```

```text
ISO 27001   80.0 %  manquantes : ['5.30']
NIS 2       75.0 %  manquantes : ['21.2.i']
NIST CSF   100.0 %  manquantes : -
```

Le résultat se lit comme une liste de travail : il manque une mesure de préparation des TIC à la continuité et une mesure de gestion des droits liée aux ressources humaines. Le taux de couverture n'est pas un niveau de sécurité ; il dit seulement que chaque exigence a un propriétaire et une preuve attendue.

**Scénario fictif.** En dix-huit mois, la DSI du GHT fictif des Alizés subit six évaluations : contrôles généraux informatiques des commissaires aux comptes, visite de certification HAS, questionnaire CaRE, contrôle au titre de NIS, audit PASSI de l'exposition Internet et revue RGPD du DPO. Chacune produit son plan d'action ; on en compte 212 actions, dont une bonne moitié de doublons formulés différemment. Le RSSI de territoire choisit ISO/IEC 27001:2022 comme pivot et construit un catalogue de 118 mesures, chacune reliée aux exigences des six évaluations et à une preuve (capture, extraction, procès-verbal d'exercice) stockée dans un espace documentaire unique. L'établissement de santé mentale du GHT, qui partage l'annuaire et la messagerie, hérite des mesures communes et ne documente que ses spécificités : accès aux dossiers sensibles, postes partagés des unités fermées. L'année suivante, la préparation des audits passe d'environ 150 à 60 jours-homme, chiffres fictifs qui donnent l'ordre de grandeur de l'effort évité.

> **ASTUCE** — Donner aux mesures du catalogue des identifiants métiers stables (SAUV-01, AUTH-02) plutôt que les numéros d'un référentiel : quand ISO, l'ANS ou le législateur renumérotent, seule la table de correspondance change.

La programmation des audits suit la même logique : un calendrier pluriannuel qui mutualise les entretiens, réutilise les preuves et réserve les audits techniques aux sujets à risque. Le {{ch:audits-conformite}} en détaille l'organisation.

### Erreurs fréquentes et liste de contrôle

#### Erreurs fréquentes

- Confondre certification et sécurité : un certificat atteste un système de management sur un périmètre, pas l'absence de vulnérabilités.
- Empiler les référentiels sans pivot, avec autant de plans d'action que d'audits et des mesures décrites cinq fois.
- Traiter la norme comme facultative alors qu'un contrat ou un référentiel opposable la rend exigible.
- Choisir une méthode de risques trop lourde pour l'équipe : un EBIOS RM jamais terminé vaut moins qu'une analyse simple tenue à jour.
- Copier la liste des 93 mesures dans la déclaration d'applicabilité sans les relier aux risques.
- Accepter un certificat de fournisseur sans lire son périmètre ni sa date d'expiration.
- Oublier les référentiels sectoriels (PGSSI-S, HDS) au profit des seules normes internationales.

#### Liste de contrôle

- [ ] Inventaire des référentiels applicables, avec leur force (obligatoire, contractuel, recommandé) et leur source.
- [ ] Référentiel pivot choisi et validé par la direction.
- [ ] Catalogue unique de mesures avec identifiants stables, responsables, preuves et correspondances.
- [ ] Méthode d'analyse de risques choisie, échelles adaptées aux soins, cycle de révision fixé.
- [ ] Guide d'hygiène de l'ANSSI évalué mesure par mesure, écarts intégrés au plan.
- [ ] Référentiels opposables de la PGSSI-S identifiés et appliqués.
- [ ] Certificats des fournisseurs vérifiés : périmètre, déclaration d'applicabilité, validité.
- [ ] Calendrier pluriannuel des audits mutualisant entretiens et preuves.
- [ ] Veille normative organisée : révisions ISO, versions HDS, guides ANSSI et CNIL.

### En résumé

- Loi, référentiel opposable, norme, guide et bonne pratique n'ont pas la même force ; une norme volontaire devient exigible par contrat ou par renvoi.
- ISO/IEC 27001:2022 structure le SMSI et ses 93 mesures ; 27002, 27005, 27799, 27701, 27017, 27018 et 27035 l'outillent.
- ISO 22301, ISO 31000, ISO/IEC 20000-1 et ITIL relient la sécurité à la continuité, à la gestion des risques institutionnelle et à la production informatique.
- EBIOS RM est la méthode de référence en France ; MEHARI et FAIR répondent à d'autres besoins ; toutes doivent parler de soins.
- PGSSI-S, guides de l'ANSSI, guide de la CNIL, référentiel HDS et programme CaRE forment le socle sectoriel français.
- Le NIST CSF 2.0 et les CIS Controls facilitent le pilotage et le dialogue avec la direction.
- Certification, qualification, homologation et conformité sont des notions distinctes, à ne pas confondre dans les marchés.
- Un référentiel pivot et un catalogue unique de mesures permettent de répondre à tous les audits sans refaire le travail.
