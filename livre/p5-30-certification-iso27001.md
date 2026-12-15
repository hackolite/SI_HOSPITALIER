## Conduire un projet de certification ISO 27001

Certifier un SMSI, c'est faire attester par un organisme tiers accrédité que le système décrit au {{ch:smsi}} existe, fonctionne et s'améliore sur un périmètre donné. Pour un établissement de santé, la démarche est rarement une obligation directe : elle répond à un besoin de confiance (hébergement pour le compte d'autres établissements, service mutualisé de GHT, préalable à une certification d'hébergeur de données de santé) ou à la volonté d'imposer une discipline durable à une équipe. C'est un projet de douze à vingt-quatre mois, qui mobilise la direction, la DSI, les métiers et un prestataire de certification, et dont l'échec est presque toujours dû à un périmètre mal choisi ou à une documentation déconnectée du réel. Ce chapitre suit un projet de bout en bout : décision et choix du périmètre, gouvernance, découpage en lots et livrables, état des lieux, appréciation des risques, construction du socle de gouvernance, audit de certification, maintien du certificat, puis bilan. Un scénario fictif au sein du GHT des Alizés et un calendrier type sur dix-huit mois servent de fil conducteur.

### Décider de certifier, et choisir quoi

#### Bonnes et mauvaises raisons

Les bonnes raisons de certifier sont concrètes. La première est la confiance d'un tiers : lorsqu'un établissement support exploite pour le GHT une infrastructure qui héberge le dossier patient commun, les directeurs des établissements parties ont besoin d'une assurance indépendante sur la manière dont leurs données et leur continuité d'activité sont protégées. La deuxième est la préparation d'une certification d'hébergeur de données de santé, dont le référentiel s'appuie sur ISO/IEC 27001 complété d'exigences propres (voir {{ch:hebergement-hds-cloud}}). La troisième est la discipline : un audit externe annuel crée une échéance qui protège les activités de fond (revues d'accès, tests de restauration, audits internes) contre l'urgence permanente.

Les mauvaises raisons sont tout aussi reconnaissables. Le label de communication, d'abord : un certificat sur un périmètre étroit, présenté comme une « certification de l'hôpital », trompe la direction et les partenaires. L'obtention de moyens, ensuite : la certification consomme des moyens avant d'en procurer. La conformité réglementaire, enfin : aucun texte n'impose, à la date de rédaction et de manière générale, à un établissement de santé d'être certifié ISO/IEC 27001, même si plusieurs référentiels s'en inspirent. Une direction qui veut « la certification » sans savoir pourquoi doit d'abord se voir proposer un SMSI non certifié.

#### Délimiter un périmètre certifiable

Le périmètre est la décision la plus structurante du projet. Cinq critères guident le choix. La maîtrise : l'équipe qui porte la certification contrôle les processus et les ressources du périmètre, ou les encadre par contrat. La valeur : le périmètre correspond à un service dont des tiers attendent une garantie. Les interfaces : elles sont peu nombreuses et clairement définies, avec des responsabilités écrites de part et d'autre. La taille : le périmètre peut être mis sous contrôle en douze à dix-huit mois par les ressources disponibles. La stabilité : aucune migration majeure n'est prévue pendant le projet, faute de quoi la moitié des preuves devient caduque avant l'audit.

| Périmètre candidat | Intérêt | Difficulté | Verdict indicatif |
|---|---|---|---|
| Hébergement du DPI mutualisé | Confiance des membres du GHT | Interfaces avec l'éditeur | Bon candidat |
| Service d'infrastructure | Périmètre maîtrisé par la DSI | Peu visible des métiers | Bon candidat |
| Messagerie et annuaire | Socle de tous les services | Usages diffus, dépendances | Deuxième vague |
| Tout le SI de l'établissement | Exhaustivité affichée | Taille, biomédical, hétérogénéité | À éviter d'emblée |
| Application métier en SaaS | Visibilité métier | Activités chez le fournisseur | Peu pertinent |

Le périmètre se formule dans un énoncé court, repris sur le certificat. L'énoncé doit être compréhensible par un lecteur extérieur, citer les sites et les activités, et annoncer les exclusions. Voici un exemple fictif.

```text
Le SMSI couvre la conception, l'exploitation et le maintien en condition de
sécurité de l'infrastructure d'hébergement du dossier patient informatisé
convergent du GHT fictif des Alizés : salles informatiques A et B du CHA,
virtualisation, stockage, sauvegarde, annuaire d'administration et réseau
d'interconnexion des établissements membres, exploités par la direction du
numérique du CHA. Sont exclus : le paramétrage applicatif du DPI, assuré par
l'éditeur ; les postes de travail des établissements membres ; les dispositifs
médicaux. Déclaration d'applicabilité de référence : version 1.3.
```

Les interfaces font l'objet d'une liste dédiée : éditeur du DPI (télémaintenance, mises à jour), établissements membres (comptes, flux, demandes), opérateur de télécommunications, fournisseur d'énergie et mainteneurs de la climatisation, hébergeur de la copie de sauvegarde externalisée. Pour chacune, le dossier précise qui est responsable de quoi et quel document le prouve : convention, contrat, plan d'assurance sécurité, procédure partagée.

> **ATTENTION** — Héberger des données de santé pour le compte d'autres établissements, même membres du même GHT, peut relever du régime de certification des hébergeurs de données de santé. La question doit être instruite avec le DPO et un juriste au regard des textes en vigueur ; une certification ISO/IEC 27001 n'en dispense pas, même si elle en constitue une base solide.

### Gouverner et découper le projet

#### Rôles et instances du projet

Un projet de certification réunit quatre cercles. Le sponsor, membre de l'équipe de direction (directeur de l'établissement support ou directeur délégué au numérique), porte l'engagement exigé par la norme, arbitre les moyens et signe la politique. Le chef de projet, souvent le RSSI ou un adjoint, pilote le planning, anime les ateliers et prépare les audits ; il ne doit pas être le seul rédacteur, faute de quoi le SMSI ne survivra pas à son départ. L'équipe noyau rassemble les responsables de la production, du réseau, de la sauvegarde et du support, un représentant de la qualité et, ponctuellement, le DPO et les acheteurs. Les contributeurs, enfin, sont les administrateurs et techniciens qui produisent les preuves au quotidien.

Un assistant à maîtrise d'ouvrage peut apporter la méthode, animer l'appréciation des risques, former les auditeurs internes et conduire un audit à blanc. Il ne rédige pas les procédures à la place des équipes et il ne peut pas réaliser l'audit de certification : l'indépendance entre conseil et certification est une règle de base des organismes accrédités. Un comité de projet hebdomadaire ou bimensuel suit l'avancement ; un comité de pilotage mensuel, présidé par le sponsor, tranche les arbitrages et valide les jalons.

| Activité | Sponsor | Chef de projet | Équipe noyau | AMO |
|---|---|---|---|---|
| Périmètre et politique | A | R | C | C |
| État des lieux | I | A | R | R |
| Appréciation des risques | I | A | R | C |
| Rédaction des procédures | I | A | R | C |
| Production des preuves | I | C | R/A | I |
| Audit interne et audit à blanc | I | A | C | R |
| Revue de direction | R/A | R | C | I |

#### Choisir l'organisme de certification

L'organisme de certification doit être accrédité pour ISO/IEC 27001 par un organisme d'accréditation signataire des accords de reconnaissance internationaux — en France, le COFRAC. Il applique les exigences d'ISO/IEC 17021-1, qui encadre les organismes certifiant des systèmes de management, et d'ISO/IEC 27006, qui les précise pour la sécurité de l'information, notamment pour le calcul de la durée d'audit en fonction de l'effectif et de la complexité du périmètre. Pour un établissement public, la sélection passe par une procédure d'achat ; il faut donc la lancer tôt, au moins six mois avant l'audit visé. Les critères utiles portent sur l'expérience des auditeurs dans le secteur de la santé ou de l'hébergement, la disponibilité aux dates visées, la capacité à auditer sur site en territoire insulaire sans multiplier les frais de déplacement, et la clarté du devis sur le cycle complet de trois ans.

#### Lots et livrables

Le projet se découpe en six lots. Le cadrage fixe le périmètre, la gouvernance et le calendrier. L'état des lieux mesure les écarts. L'appréciation des risques produit le registre et les options de traitement. Le socle de gouvernance rédige la politique, la déclaration d'applicabilité, le plan de traitement et les procédures. La mise en fonctionnement fait vivre le système pendant plusieurs mois et accumule les enregistrements. La vérification enchaîne audit interne, revue de direction et, si possible, audit à blanc, avant l'audit de certification. Le tableau suivant relie les principaux livrables aux exigences documentaires de la norme.

| Livrable | Clauses ISO/IEC 27001 | Lot |
|---|---|---|
| Énoncé du périmètre | 4.3 | Cadrage |
| Contexte et parties intéressées | 4.1, 4.2 | État des lieux |
| Méthode et critères de risque | 6.1.2 | Risques |
| Rapport d'appréciation des risques | 8.2 | Risques |
| Politique et objectifs | 5.2, 6.2 | Socle |
| Déclaration d'applicabilité | 6.1.3 | Socle |
| Plan de traitement, acceptations | 6.1.3, 8.3 | Socle |
| Preuves de compétence | 7.2 | Fonctionnement |
| Procédures et enregistrements | 7.5, 8.1 | Fonctionnement |
| Résultats de surveillance et de mesure | 9.1 | Fonctionnement |
| Programme et rapports d'audit interne | 9.2 | Vérification |
| Compte rendu de revue de direction | 9.3 | Vérification |
| Non-conformités et actions correctives | 10.2 | Vérification |

#### Calendrier type sur dix-huit mois

Le calendrier suivant convient à un périmètre d'infrastructure de taille moyenne, avec une équipe qui part d'un niveau de maturité intermédiaire. Il se raccourcit si des pratiques documentées existent déjà ; il s'allonge si le projet coïncide avec une migration, une période cyclonique chargée ou une crise.

| Mois | Lot | Jalons et livrables |
|---|---|---|
| M1 à M2 | Cadrage | Lettre de mission, périmètre, comités, consultation des certificateurs |
| M2 à M4 | État des lieux | Rapport d'écarts, actions rapides |
| M4 à M6 | Risques | Critères approuvés, registre, options de traitement |
| M6 à M8 | Socle | Politique, déclaration d'applicabilité, plan de traitement, procédures |
| M8 à M13 | Fonctionnement | Mesures déployées, enregistrements, indicateurs, sensibilisation |
| M12 à M14 | Vérification | Audit interne complet, revue de direction, actions correctives |
| M14 | Audit à blanc | Optionnel, par un tiers distinct de l'AMO habituel |
| M15 | Étape 1 | Revue documentaire et état de préparation |
| M16 à M17 | Étape 2 | Audit de mise en œuvre, constats |
| M17 à M18 | Clôture | Plans d'action, décision de certification |

La période de fonctionnement est souvent sous-estimée. Les organismes de certification attendent en pratique un cycle complet — appréciation des risques, mesures en place, indicateurs collectés, audit interne, revue de direction — et plusieurs mois d'enregistrements avant l'étape 2. Un SMSI rédigé en six mois puis audité le septième ne peut pas démontrer qu'il fonctionne.

#### Budget indicatif

Les montants suivants sont des ordres de grandeur pour un périmètre d'infrastructure de taille moyenne, à recaler sur devis ; le {{ch:aspects-financiers-securite}} les replace dans l'ensemble du budget de sécurité.

| Poste | Ordre de grandeur indicatif | Remarque |
|---|---|---|
| Temps interne du projet | 1 à 2 ETP cumulés sur 18 mois | Dont une large part en exploitation |
| Accompagnement externe | 30 à 90 k€ | Méthode, ateliers, audit à blanc |
| Audits sur le cycle de 3 ans | 15 à 40 k€ | Selon effectif, sites, déplacements |
| Outillage | 0 à 30 k€ | GED existante et tableur souvent suffisants |
| Mesures du plan de traitement | Très variable | Souvent déjà au budget sécurité |
| Maintien annuel | 0,5 à 1 ETP | Hors audits de surveillance |

### Premier chantier : photographier l'existant

L'état des lieux mesure la distance entre la situation réelle et les exigences, sur deux plans. Le plan organisationnel couvre les clauses 4 à 10 : existe-t-il une politique, des rôles attribués, des critères de risque, une gestion documentaire, des audits, des revues ? Le plan des mesures parcourt les 93 mesures de l'annexe A pour le périmètre retenu, en vérifiant leur existence, leur application et leur traçabilité. Les deux plans comptent autant : un service techniquement solide mais sans revue de direction n'est pas certifiable, et un système documentaire impeccable sur une infrastructure non maintenue ne l'est pas davantage.

Les méthodes combinent entretiens, revue documentaire et vérifications techniques par échantillonnage. Les entretiens touchent tous les niveaux, du commanditaire au technicien d'astreinte, et s'attachent aux pratiques réelles plutôt qu'aux intentions. La revue documentaire inventorie ce qui existe déjà : contrats, procédures d'exploitation, consignes d'astreinte, comptes rendus de comité. Pour constituer l'échantillon, retenir des preuves qui se complètent : dernier procès-verbal de revue des habilitations et décisions appliquées, journaux des dix dernières sauvegardes et preuve d'une restauration récente, contrats de maintenance des salles informatiques et relevés d'intervention. Une preuve datée décrit un état à un instant donné : indiquer les sites, les équipes et les périodes non couverts.

Chaque exigence reçoit une cotation sur une échelle simple, inspirée des modèles de maturité : 0 inexistant, 1 informel, 2 appliqué mais non documenté, 3 documenté et appliqué, 4 mesuré, 5 amélioré. La cible pour la certification se situe en général à 3 pour toutes les exigences applicables, avec quelques 4 sur les processus clés (gestion des risques, gestion des incidents, revue des accès). Le rapport d'état des lieux présente une carte des écarts par thème, les dix écarts les plus significatifs, une liste d'actions rapides — supprimer les comptes d'anciens prestataires, documenter la procédure d'astreinte, fermer un accès de télémaintenance permanent — et une estimation de charge pour atteindre la cible.

> **ASTUCE** — Présentez l'état des lieux comme un diagnostic et non comme un audit. Les équipes qui craignent d'être jugées cachent les écarts ; celles qui comprennent que chaque écart trouvé en phase 1 est un écart de moins à l'audit de certification les signalent spontanément.

### Deuxième chantier : apprécier les risques du périmètre

La norme fixe le résultat attendu sans imposer de méthode. Le processus d'appréciation doit reposer sur des critères établis, dont des critères d'acceptation, et produire des résultats cohérents, valides et comparables lorsqu'il est répété. Il identifie les risques liés à la perte de confidentialité, d'intégrité et de disponibilité dans le périmètre, désigne leurs propriétaires, analyse conséquences et vraisemblance, puis évalue et hiérarchise les risques au regard des critères. Le traitement qui suit choisit les options, détermine les mesures nécessaires, les compare à l'annexe A, produit la déclaration d'applicabilité et le plan de traitement, et obtient des propriétaires l'approbation du plan et l'acceptation des risques résiduels. La méthode elle-même, EBIOS RM ou approche fondée sur ISO/IEC 27005, est développée au {{ch:appreciation-risques}}.

Pour un périmètre d'hébergement, l'appréciation doit traiter quelques scénarios incontournables : rançongiciel introduit par un accès de télémaintenance ou par un compte d'administration compromis, compromission de l'annuaire, destruction ou chiffrement des sauvegardes en ligne, panne prolongée de climatisation ou d'énergie lors d'un épisode cyclonique, erreur d'administration sur le stockage, rupture du lien d'interconnexion avec un établissement membre, défaillance de l'éditeur. La question des propriétaires est délicate dans un service mutualisé. La DSI de l'établissement support est propriétaire des risques sur le service d'hébergement ; mais les conséquences d'une indisponibilité pèsent sur les soins des établissements membres, dont les directeurs doivent connaître et accepter le niveau de service garanti. La convention de service entre établissements fixe donc les engagements (disponibilité, délais de reprise, perte de données maximale admissible) et la manière dont les membres sont associés aux acceptations.

Une erreur fréquente consiste à mener une analyse de risques si détaillée qu'elle bloque le projet pendant six mois. Pour une première certification, une analyse ciblée de vingt à quarante scénarios, bien argumentée et réellement utilisée pour décider, vaut mieux qu'un inventaire exhaustif de plusieurs centaines de lignes. L'auditeur vérifiera la cohérence entre les risques, les mesures retenues dans la déclaration d'applicabilité et le plan de traitement, pas le nombre de lignes du registre.

### Troisième chantier : bâtir le socle de gouvernance

#### Politique et objectifs

La politique de sécurité du périmètre est courte, signée par le sponsor et communiquée aux personnes concernées, y compris aux prestataires qui interviennent sur le périmètre. Elle peut être une déclinaison de la PSSI de l'établissement ou du GHT, à condition que la relation entre les deux soit explicite. Les objectifs de sécurité sont mesurables, assortis de moyens, d'un responsable et d'une échéance : par exemple, « restaurer chaque trimestre une application critique dans le délai cible », « authentification multifacteur sur 100 % des accès d'administration à distance avant le neuvième mois », « revue semestrielle de tous les comptes à privilèges ».

#### Déclaration d'applicabilité

La déclaration d'applicabilité est le document pivot de la certification. Pour chacune des 93 mesures de l'annexe A, et pour les éventuelles mesures complémentaires, elle indique si la mesure est retenue, la justification de ce choix (risque traité, exigence légale ou contractuelle) et l'état de mise en œuvre. Une exclusion n'est acceptable que si elle est justifiée : l'absence de développement logiciel dans le périmètre justifie d'exclure les mesures de codage sécurisé ; l'absence de budget ne justifie rien. L'extrait suivant, fictif, montre le niveau de détail attendu ; les intitulés de mesures sont abrégés.

| Mesure de l'annexe A | Retenue | Justification | État |
|---|---|---|---|
| 5.23 Services cloud | Oui | Copie de sauvegarde externalisée | En place |
| 6.7 Travail à distance | Oui | Astreinte et administration distante | En place |
| 7.4 Surveillance physique | Oui | Salles A et B | Partielle |
| 8.11 Masquage des données | Oui | Copies du DPI en recette | Planifiée |
| 8.28 Codage sécurisé | Non | Aucun développement dans le périmètre | Exclue |

Tenue dans un tableur, la déclaration se prête à des contrôles automatiques simples avant chaque audit : doublons, justifications manquantes, incohérences entre applicabilité et état, thèmes incomplets. Le script suivant, limité à la bibliothèque standard, illustre ces contrôles sur un extrait au format CSV.

```python
import csv
import io
from collections import Counter

ATTENDU = {"5": 37, "6": 8, "7": 14, "8": 34}
ETATS = {"en place", "partielle", "planifiée", "exclue"}

EXTRAIT = """mesure;applicable;justification;etat
5.23;oui;Copie de sauvegarde chez un hébergeur;en place
6.7;oui;Astreinte et administration à distance;en place
7.4;oui;Salles A et B : contrôle d'accès, vidéoprotection;partielle
8.11;oui;Copies du DPI utilisées en recette;planifiée
8.28;non;;exclue
8.28;non;Aucun développement dans le périmètre;exclue
"""


def controler(texte: str) -> list[str]:
    lignes = list(csv.DictReader(io.StringIO(texte), delimiter=";"))
    anomalies: list[str] = []
    for mesure, nombre in Counter(ligne["mesure"] for ligne in lignes).items():
        if nombre > 1:
            anomalies.append(f"{mesure} : mesure présente {nombre} fois")
    for ligne in lignes:
        mesure, etat = ligne["mesure"], ligne["etat"]
        if not ligne["justification"].strip():
            anomalies.append(f"{mesure} : justification absente")
        if etat not in ETATS:
            anomalies.append(f"{mesure} : état inconnu « {etat} »")
        if (ligne["applicable"] == "oui") == (etat == "exclue"):
            anomalies.append(f"{mesure} : applicabilité et état incohérents")
    themes = Counter(ligne["mesure"].split(".")[0] for ligne in lignes)
    for theme, attendu in ATTENDU.items():
        if themes[theme] < attendu:
            anomalies.append(f"thème {theme} : {themes[theme]}/{attendu} mesures")
    return anomalies


for anomalie in controler(EXTRAIT):
    print(anomalie)
```

Sur cet extrait volontairement incomplet, le script signale le doublon et la justification manquante de la mesure 8.28, puis l'incomplétude de chaque thème au regard des 37, 8, 14 et 34 mesures attendues. Sur la déclaration complète, la liste doit être vide avant toute diffusion.

#### Plan de traitement des risques

Le plan de traitement traduit les décisions en actions : pour chaque risque à réduire, les mesures à mettre en place, leur responsable, leur échéance, leur coût estimé et le niveau de risque résiduel visé. Il est approuvé par les propriétaires des risques, qui acceptent formellement les risques résiduels. L'auditeur ne demande pas que toutes les actions soient achevées au jour de l'audit ; il vérifie qu'elles sont planifiées de manière crédible, suivies et cohérentes avec la déclaration d'applicabilité. Une mesure déclarée « en place » qui ne l'est pas constitue en revanche un écart grave.

#### Compétences, sensibilisation et mesure

La norme demande de déterminer les compétences nécessaires, de s'assurer qu'elles sont acquises et d'en conserver la preuve. Pour un service d'hébergement, cela signifie une matrice des compétences des administrateurs, les attestations de formation, et une sensibilisation tracée de toutes les personnes du périmètre, y compris les intérimaires et les prestataires présents sur site. Les indicateurs, une dizaine pour un premier cycle, sont choisis pour mesurer l'efficacité des mesures clés (taux de restauration réussie, délai de correction des vulnérabilités critiques, part des comptes à privilèges revus) et reportés dans le tableau de bord décrit à l'{{ch:tableau-de-bord-securite}}.

#### Audit interne et revue de direction

L'audit interne couvre l'ensemble des exigences du système et les mesures retenues sur le cycle de certification, selon un programme écrit. Les auditeurs sont formés, idéalement selon ISO 19011, et indépendants des activités qu'ils auditent : dans un petit établissement, l'échange d'auditeurs entre membres d'un GHT ou le recours ponctuel à un prestataire résout cette difficulté. La revue de direction, présidée par le sponsor, examine les résultats de l'audit interne, des indicateurs et du plan de traitement, et se conclut par des décisions écrites. Ces deux jalons doivent avoir eu lieu avant l'étape 2 ; leurs comptes rendus sont parmi les premières pièces demandées par l'auditeur.

### Passer l'audit de certification

L'audit de certification se déroule en deux étapes. L'étape 1, souvent courte et parfois à distance, examine la documentation, le périmètre, la déclaration d'applicabilité, la méthode de risque, les résultats de l'audit interne et de la revue de direction ; elle vérifie que le système est prêt et planifie l'étape 2. L'auditeur y signale les points qui pourraient devenir des non-conformités, ce qui laisse quelques semaines pour corriger. L'étape 2, sur site, vérifie la mise en œuvre effective : entretiens avec les équipes, observation des pratiques, échantillonnage d'enregistrements (dix demandes d'habilitation, cinq départs, trois tests de restauration, les tickets d'un incident), visite des salles. Elle s'ouvre et se clôt par une réunion où l'auditeur présente son plan puis ses constats.

| Type de constat | Signification | Conséquence |
|---|---|---|
| Non-conformité majeure | Exigence absente ou défaillance systémique | Certification suspendue jusqu'à correction vérifiée |
| Non-conformité mineure | Défaillance ponctuelle d'une exigence | Plan d'action accepté, vérifié à l'audit suivant |
| Observation | Situation qui pourrait conduire à un écart | Suivi recommandé |
| Piste de progrès | Amélioration possible | À l'appréciation de l'organisme audité |

Les délais de réponse aux non-conformités sont fixés par l'organisme de certification : quelques semaines pour transmettre un plan d'action, souvent de l'ordre de trois mois pour démontrer la correction d'une non-conformité majeure, éventuellement par un audit complémentaire. La décision de certification est prise par l'organisme, sur la base du rapport, par une personne distincte de l'auditeur. Le certificat est valable trois ans.

Quelques règles de conduite facilitent l'audit. Une salle ou un espace partagé rassemble les preuves classées par clause et par mesure. Un guide accompagne l'auditeur et note les demandes. Les personnes interrogées sont celles qui font le travail, pas leurs responsables à leur place ; elles répondent à la question posée, montrent ce qu'elles font réellement et disent « je ne sais pas, je vais vérifier » plutôt que d'improviser. Masquer un écart connu est la pire stratégie : l'auditeur le trouvera souvent, et la découverte d'une dissimulation ruine la confiance accordée au reste du système.

> **NOTE** — Dans les périmètres hospitaliers, les non-conformités les plus fréquentes portent sur des pratiques réelles mais non tracées : revue des accès faite oralement, évaluation des fournisseurs absente, tests de restauration réussis mais sans procès-verbal, sensibilisation des intérimaires non prouvée, déclaration d'applicabilité non mise à jour après un changement.

### Faire vivre le certificat

Le cycle de certification dure trois ans. Des audits de surveillance, au moins annuels, échantillonnent le système les deux premières années ; un audit de renouvellement complet intervient avant l'échéance du certificat. Entre deux audits, l'organisme doit être informé des changements significatifs : modification du périmètre, réorganisation, déménagement d'une salle, incident majeur. L'extension du périmètre se négocie lors d'une surveillance ou d'un renouvellement ; c'est la voie naturelle pour passer d'un service d'infrastructure à la messagerie ou à l'annuaire, puis à d'autres services du GHT.

Les versions de la norme évoluent aussi. La transition de l'édition 2013 vers l'édition 2022, avec ses nouvelles mesures (renseignement sur les menaces, sécurité des services cloud, préparation des TIC à la continuité, filtrage web, prévention des fuites de données, entre autres), s'est achevée à l'automne 2025 pour les organismes certifiés ; les prochaines révisions feront l'objet de périodes de transition analogues, à suivre par la veille.

Le principal risque après l'obtention du certificat est l'essoufflement. L'équipe projet se disperse, le chef de projet change de poste, les revues d'accès glissent d'un trimestre, l'audit interne est reporté. Plusieurs mesures limitent cette érosion : intégrer les activités du SMSI dans le calendrier ordinaire de la DSI plutôt que dans un plan projet, désigner un suppléant au pilote du SMSI, faire tourner les auditeurs internes, présenter les résultats de chaque audit de surveillance en directoire, relier les indicateurs à la revue budgétaire. Un SMSI certifié qui ne coûte plus rien n'est plus un SMSI : le maintien demande, en ordre de grandeur, de 0,5 à 1 ETP par an pour un périmètre de cette taille, auxquels s'ajoutent les audits.

### Scénario : certifier l'hébergement du GHT des Alizés

**Scénario fictif — GHT des Alizés.** La direction du numérique du CHA, établissement support du GHT fictif des Alizés, héberge dans deux salles informatiques le dossier patient convergent utilisé par les quatre établissements du groupement. Le comité stratégique du GHT demande une garantie indépendante sur ce service et décide de viser une certification ISO/IEC 27001 en dix-huit mois, en préparation d'une éventuelle démarche HDS. Le périmètre retenu est celui de l'énoncé présenté plus haut ; le sponsor est le directeur général adjoint, le chef de projet le RSSI de GHT, appuyé par un AMO pour la méthode et l'audit à blanc.

L'état des lieux, achevé au quatrième mois, relève 41 écarts, dont 12 significatifs : pas de critères de risque formalisés, revue des comptes à privilèges inexistante, accès de télémaintenance de l'éditeur ouvert en permanence, sauvegardes toutes joignables depuis l'annuaire d'administration, aucun suivi formel des fournisseurs. Six actions rapides sont menées en un mois. L'appréciation des risques, conduite pendant la saison cyclonique, fait émerger un scénario sous-estimé : l'arrêt prolongé de la climatisation de la salle B en cas de coupure électrique longue, les groupes froids n'étant pas secourus par le groupe électrogène. Le comité de pilotage arbitre un investissement, inscrit au plan pluriannuel, et accepte dans l'intervalle un risque résiduel assorti d'une procédure d'arrêt ordonné des serveurs non critiques.

Au neuvième mois, l'éditeur refuse l'authentification multifacteur sur son outil de télémaintenance. La solution retenue fait passer tous ses accès par un bastion de l'établissement, ouvert à la demande pour une durée limitée et enregistré. L'audit interne du treizième mois constate que la revue des comptes à privilèges n'a été réalisée que pour quatre groupes d'administration sur six ; l'action corrective automatise l'extraction et l'inscrit au calendrier de l'exploitation. L'étape 1 se conclut par deux points d'attention, dont l'absence de prise en compte explicite du changement climatique dans l'analyse du contexte. L'étape 2 relève trois non-conformités mineures — évaluation des fournisseurs non réalisée pour l'opérateur de télécommunications, sensibilisation des intérimaires de nuit non tracée, procès-verbal manquant pour un test de restauration — et cinq observations. Les plans d'action sont acceptés et le certificat est délivré au dix-huitième mois. Un an plus tard, l'audit de surveillance vérifie la clôture des trois écarts ; le comité stratégique décide d'étendre le périmètre à l'annuaire commun du GHT.

### Bilan : ce que la certification change, et ce qu'elle ne change pas

Une certification réussie transforme d'abord les pratiques de l'équipe qui la porte : les revues deviennent régulières, les preuves sont produites au fil de l'eau, les changements sont réfléchis, les fournisseurs sont suivis. Elle donne aux partenaires une assurance indépendante et à la direction un rendez-vous annuel avec la sécurité. Elle ne dit rien, en revanche, de ce qui se trouve hors du périmètre : un service d'hébergement certifié peut cohabiter avec des postes de travail non maintenus et des habilitations applicatives jamais revues dans les établissements membres. Elle ne garantit pas non plus l'absence d'incident ; elle garantit qu'un incident sera traité, analysé et suivi d'actions. Le programme d'audit pluriannuel décrit au {{ch:audits-conformite}} complète utilement la certification par des audits techniques et des tests d'intrusion que l'audit de certification ne remplace pas.

#### Erreurs fréquentes

- **Certifier un périmètre de vitrine** — Un périmètre choisi pour sa facilité plutôt que pour sa valeur produit un certificat sans usage, que personne ne défendra au renouvellement.
- **Sous-estimer la période de fonctionnement** — Rédiger pendant douze mois et auditer le treizième ne laisse aucune trace d'un cycle réel ; l'auditeur le constate immédiatement.
- **Confier la rédaction au consultant** — Les procédures écrites par un tiers ne correspondent pas aux pratiques ; les équipes ne savent pas les expliquer en entretien.
- **Oublier les interfaces** — L'éditeur, l'opérateur, les établissements membres et les mainteneurs techniques sont hors périmètre, mais leurs défaillances ne le sont pas.
- **Relâcher après le certificat** — L'audit de surveillance de la première année est souvent plus difficile que l'audit initial, parce que l'élan s'est perdu.

#### Liste de contrôle avant l'étape 1

- [ ] L'énoncé du périmètre, la politique et les objectifs sont approuvés et diffusés.
- [ ] Les critères de risque, le registre et le plan de traitement sont approuvés par les propriétaires.
- [ ] La déclaration d'applicabilité couvre les 93 mesures, sans justification manquante.
- [ ] Les procédures clés ont été appliquées et ont produit des enregistrements depuis plusieurs mois.
- [ ] Les indicateurs ont au moins deux périodes de mesure.
- [ ] Un audit interne complet a été réalisé et ses écarts ont des actions correctives.
- [ ] La revue de direction a eu lieu et ses décisions sont écrites.
- [ ] Les interfaces et les contrats des fournisseurs du périmètre sont identifiés et accessibles.
- [ ] Les personnes susceptibles d'être interrogées connaissent le périmètre et leurs procédures.

La démarche se transpose à l'échelle du groupement, avec ses contraintes propres de gouvernance et de convergence, présentées au {{ch:ght}}.

### En résumé

- La certification ISO/IEC 27001 atteste par un tiers accrédité qu'un SMSI fonctionne sur un périmètre ; elle se justifie par un besoin de confiance, pas par une obligation générale.
- Le périmètre est la décision structurante : maîtrisé, porteur de valeur, aux interfaces claires, de taille raisonnable et stable pendant le projet.
- Le projet se découpe en cadrage, état des lieux, appréciation des risques, socle de gouvernance, fonctionnement et vérification, sur douze à vingt-quatre mois.
- La déclaration d'applicabilité est le document pivot : 93 mesures, chacune retenue ou exclue avec justification et état de mise en œuvre.
- La période de fonctionnement, avec audit interne et revue de direction, est indispensable pour démontrer que le système vit.
- L'audit se déroule en deux étapes ; les non-conformités majeures bloquent la certification jusqu'à leur correction, les mineures donnent lieu à un plan d'action.
- Le certificat vaut trois ans, avec des audits de surveillance annuels ; le principal risque est l'essoufflement après l'obtention.
- Une certification ne protège que son périmètre et ne remplace ni les audits techniques ni les tests d'intrusion.
