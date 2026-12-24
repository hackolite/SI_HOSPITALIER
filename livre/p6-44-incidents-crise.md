## Gérer un incident et une crise cyber

Un établissement de santé traite des incidents de sécurité chaque semaine, le plus souvent sans bruit : un poste infecté isolé par l'EDR, un compte usurpé après un hameçonnage, un faux courriel de fournisseur. Quelques-uns basculent en crise, lorsque l'incident menace la continuité des soins, la confiance des patients ou la responsabilité de l'établissement. Les cyberattaques qui ont frappé des hôpitaux français depuis 2021, à Dax, Villefranche-sur-Saône, Corbeil-Essonnes, Versailles, Armentières ou Cannes, ont rappelé ce que signifie une crise cyber à l'hôpital : des jours ou des semaines de fonctionnement dégradé, une activité réorganisée, puis de longs mois de reconstruction. Ce chapitre suit l'incident de sa détection à son retour d'expérience : typologie et qualification, réponse technique, premières heures d'un rançongiciel, cellule de crise et plans sanitaires, signalements, communication, reprise et exercices, puis préparation des soignants par la sensibilisation et l'entraînement au mode dégradé. Il se termine par un scénario fictif déroulé heure par heure au Centre hospitalier des Alizés, avec ses effets sur le site de Mangot-Vulcin.

### Typologie : du signal faible à la crise

Le vocabulaire commande l'escalade. Un événement de sécurité est une observation qui mérite examen : alerte de l'EDR, connexion inhabituelle, signalement d'un agent. Il devient incident lorsqu'il porte atteinte, ou menace sérieusement de porter atteinte, à la disponibilité, à l'intégrité, à la confidentialité ou à la traçabilité d'un actif. Les textes de 2016 sur le signalement visent les incidents graves, c'est-à-dire ceux qui ont ou peuvent avoir des conséquences sur la sécurité des soins, sur la confidentialité ou l'intégrité des données de santé, ou sur le fonctionnement normal de l'établissement. La crise, enfin, n'est pas un gros incident : c'est une situation qui dépasse les procédures et les moyens ordinaires et impose une organisation de décision dédiée. Un rançongiciel qui chiffre l'annuaire est d'emblée une crise ; une fuite de quelques dossiers peut le devenir si elle est médiatisée.

| Type | Exemple hospitalier | Atteinte | Premier réflexe |
|---|---|---|---|
| Rançongiciel | Serveurs et annuaire chiffrés | Disponibilité, confidentialité | Isoler, déclencher la crise |
| Suspicion d'intrusion persistante | Accès inexpliqués et répétés à des dossiers de recherche | Confidentialité, intégrité | Alerter le RSSI, préserver les traces |
| Compte compromis | Messagerie d'un cadre qui hameçonne | Confidentialité, intégrité | Réinitialiser, révoquer les sessions |
| Fraude au virement | Faux changement de RIB d'un fournisseur | Intégrité | Bloquer le paiement |
| Violation de données | Export de dossiers mal adressé | Confidentialité | Qualifier le risque pour les personnes |
| Accès illégitime | Dossier d'un collègue hospitalisé consulté | Confidentialité | Tracer, saisir l'encadrement |
| Déni de service | Portail de rendez-vous saturé | Disponibilité | Activer la protection de l'opérateur |
| Panne non malveillante | Mise à jour défectueuse d'un EDR | Disponibilité | Suspendre, contourner |
| Chaîne d'approvisionnement | Éditeur ou mainteneur compromis | Toutes | Couper ses accès |
| Perte ou vol | Portable non chiffré oublié | Confidentialité | Effacer à distance, qualifier |

La panne non malveillante a sa place dans cette liste. En juillet 2024, la mise à jour défectueuse d'un EDR très répandu a bloqué des millions de postes Windows dans le monde, hôpitaux compris : sans attaquant ni enquête criminelle, la gestion de crise et les procédures dégradées étaient les mêmes. Pour déclencher le bon niveau de pilotage, l'établissement adopte une échelle simple, connue de l'astreinte et du directeur de garde.

| Niveau | Critère | Pilotage | Exemple |
|---|---|---|---|
| 1 — Courant | Impact local, procédure connue | Exploitation | Poste infecté isolé |
| 2 — Significatif | Plusieurs services, donnée sensible | RSSI, direction informée | Compte ayant émis des courriels |
| 3 — Grave | Soins ou données de santé touchés | RSSI et direction de garde | DPI indisponible plusieurs heures |
| 4 — Crise | Moyens ordinaires dépassés | Cellule de crise | Rançongiciel, fuite massive |

Dans le doute, on monte d'un niveau : une cellule réunie à tort et dissoute deux heures plus tard coûte infiniment moins qu'une crise reconnue trop tard.

### Détecter et qualifier

#### Quand les soins continuent malgré l'intrusion

Un rançongiciel se manifeste souvent par une interruption brutale. Une menace persistante avancée (APT, *Advanced Persistent Threat*) désigne, elle, un adversaire organisé qui poursuit un objectif dans la durée. Un établissement qui mène des recherches cliniques ou conserve des dossiers sensibles peut subir un vol d'informations sans que le DPI cesse de fonctionner. Une restauration réussie ne répond alors pas à la question principale : quelles données ont été exposées, pendant combien de temps et pour quelles personnes ?

**Scénario fictif.** Au CHA, une équipe de recherche remarque des consultations de dossiers après la fin d'une étude. L'explication peut être une habilitation non retirée, une erreur d'affectation des traces ou une intrusion. Le RSSI fait conserver les journaux et rapproche les dates d'accès des autorisations accordées. Le responsable de l'étude confirme le périmètre légitime ; le DPO aide à évaluer les conséquences pour les personnes et les obligations de notification. La direction mobilise, si nécessaire, le CERT Santé. Elle n'attend pas de connaître l'identité de l'auteur pour protéger les patients et ne conclut pas à une APT sur ce seul indice.

#### D'où viennent les alertes

Les signaux arrivent par quatre canaux. Les outils d'abord : EDR, sondes de détection réseau comme Suricata, corrélation des journaux dans un SIEM, alertes de la plateforme de sauvegarde sur un taux de modification anormal des fichiers (voir {{ch:traces-journalisation}}). Les utilisateurs ensuite : l'infirmière dont l'écran affiche une demande de rançon, la secrétaire qui reçoit des courriels étranges d'un collègue, le radiologue qui ne peut plus ouvrir un compte rendu. Les tiers : CERT Santé, ANSSI, éditeur, opérateur, chercheur ou journaliste qui signale des données en vente. Les attaquants enfin, par leur note de rançon. Dans les attaques par rançongiciel, les signaux précurseurs (connexion VPN inhabituelle, outil d'administration inconnu, désactivation de l'antivirus, création de comptes) précèdent généralement le chiffrement de plusieurs heures à plusieurs jours. C'est là que la détection se joue, à condition qu'un humain regarde les alertes la nuit et le week-end, en interne ou par un prestataire de SOC doté du droit d'isoler une machine.

#### Qualifier en moins d'une heure

La qualification répond à cinq questions : que s'est-il passé, sur quel périmètre, depuis quand, avec quel impact sur les soins et les données, l'attaque est-elle encore en cours ? L'administrateur d'astreinte la conduit avec le RSSI ou son suppléant, à l'aide d'une fiche réflexe qui liste les vérifications, les critères de niveau et les personnes à appeler. Une main courante horodatée est ouverte dès la première minute : qui a constaté quoi, à quelle heure, quelle action a été prise et par qui. Elle servira à l'investigation, aux signalements, à l'assureur et peut-être au juge. Le déclenchement de la crise appartient au directeur de garde, sur proposition de l'astreinte informatique ; un seuil écrit, par exemple un chiffrement constaté sur plus d'un serveur ou une indisponibilité du DPI de plus de deux heures sans cause identifiée, évite les hésitations à 3 heures du matin.

#### Compter le temps

Plusieurs délais courent dès la prise de connaissance de l'incident, week-end compris, et l'insularité ajoute un piège : les autorités nationales ne vivent pas à l'heure de la Martinique. Le script suivant établit l'échéancier en heure locale et en heure de Paris. Les délais de la directive NIS 2 ne concernent que les entités régulées et dépendent de la transposition française, dont l'état est à vérifier. Le rapport final n'est pas affiché : sa date dépend du dépôt effectif de la notification et du déroulement de l'incident, pas d'un nombre fixe d'heures depuis la découverte. Le cas suppose un même point de départ pour les différents régimes et une violation à notifier à la CNIL. Le délai de plainte est celui que le Code des assurances attache à l'indemnisation.

```python
from datetime import UTC, datetime, timedelta
from zoneinfo import ZoneInfo

LOCAL = ZoneInfo("America/Martinique")
PARIS = ZoneInfo("Europe/Paris")

ECHEANCES = [
    ("Alerte précoce NIS 2", timedelta(hours=24)),
    ("Notification CNIL", timedelta(hours=72)),
    ("Plainte (condition d'assurance)", timedelta(hours=72)),
    ("Notification NIS 2", timedelta(hours=72)),
]


def echeancier(connaissance: datetime) -> list[str]:
    lignes = []
    for libelle, delai in ECHEANCES:
        limite = connaissance.astimezone(UTC) + delai
        local = limite.astimezone(LOCAL).strftime("%d/%m %H:%M")
        paris = limite.astimezone(PARIS).strftime("%d/%m %H:%M")
        lignes.append(f"{libelle:<32} {local} local, {paris} Paris")
    return lignes


debut = datetime(2026, 9, 13, 2, 40, tzinfo=LOCAL)
print("\n".join(echeancier(debut)))
```

Pour une prise de connaissance le dimanche 13 septembre 2026 à 2 h 40, l'alerte précoce est due le lundi à 2 h 40, soit 8 h 40 à Paris, et la notification à la CNIL le mercredi 16 à la même heure. Le calcul passe par le temps universel pour rester juste lors des changements d'heure en métropole, que la Martinique ne connaît pas.

### Répondre : confiner, investiguer, éradiquer, restaurer

#### Confiner sans détruire les preuves

La priorité est de préserver les soins et de maîtriser la propagation sans faire perdre à une équipe un service vital. La cellule technique et les responsables cliniques qualifient les dépendances avant toute coupure et se concertent avec le biomédical pour les dispositifs en service. L'astreinte applique les mesures de confinement prévues par le plan validé, consigne l'heure, l'autorité de décision et les effets constatés, et sollicite l'équipe spécialisée pour la préservation des preuves. Un ordre général d'arrêt des postes ou de coupure des communications ne tient pas compte des dispositifs de surveillance, des appels urgents ni des liaisons de secours.

#### Investiguer et éradiquer

L'investigation établit le point d'entrée, la chronologie, les comptes compromis, les données exfiltrées et les mécanismes de persistance. Elle exige des compétences rares : un prestataire de réponse aux incidents qualifié PRIS, choisi et contractualisé à froid par un marché activable de nuit, fait gagner des heures décisives ; l'assureur cyber en désigne parfois un. Copies des disques et de la mémoire, journaux exportés avant leur rotation, empreintes calculées, registre des supports saisis : la chaîne de preuve conditionne l'action judiciaire et la discussion avec l'assureur. Le CERT Santé et, selon la gravité et le statut de l'établissement, l'ANSSI peuvent apporter un appui.

Éradiquer, c'est retirer ce que l'attaquant a installé et invalider ce qu'il a pu voler. L'annuaire étant presque toujours compromis dans un rançongiciel, on le reconstruit ou on l'assainit selon une procédure éprouvée : réinitialisation de tous les mots de passe, comptes de service compris, double réinitialisation du compte krbtgt pour invalider les tickets Kerberos forgés, revue des délégations et des stratégies de groupe. Les accès des prestataires ne sont rétablis qu'après durcissement : second facteur, ouverture à la demande, journalisation.

#### Restaurer dans une bulle saine

La restauration s'effectue dans un environnement isolé, reconstruit à partir de supports de confiance, selon l'ordre de priorité issu du bilan d'impact : annuaire et DNS, puis DPI, laboratoire, imagerie, pharmacie, admissions, puis le reste (voir {{ch:sauvegarde-restauration}}). On restaure un point antérieur à la compromission, pas seulement au chiffrement, faute de quoi la porte dérobée revient avec les données. Chaque système est analysé avant d'être reconnecté et chaque retour est validé par un utilisateur métier.

| Phase | Objectif | Livrable | Piège fréquent |
|---|---|---|---|
| Confinement | Stopper la propagation | Liste datée des coupures | Éteindre et perdre la mémoire |
| Investigation | Comprendre l'attaque | Chronologie, indicateurs | Laisser tourner les journaux |
| Éradication | Chasser l'attaquant | Annuaire assaini | Oublier les comptes de service |
| Restauration | Rendre le service | Systèmes validés | Restaurer la porte dérobée |

> **ATTENTION** — Ne reconnectez jamais une sauvegarde au réseau compromis « pour vérifier qu'elle est intacte » : l'attaquant, souvent encore présent avec des droits d'administrateur, cherche précisément à la détruire. Vérifiez-la depuis la bulle saine.

### Rançongiciel : les premières heures

Le rançongiciel concentre tous les enjeux : arrêt brutal du SI, pression du temps, double extorsion (chiffrement des systèmes et menace de publier les données volées), exposition médiatique. Ce qui se décide dans les vingt-quatre premières heures conditionne les semaines suivantes.

**De H0 à H1.** Appeler le directeur de garde et ouvrir la main courante. Alerter simultanément les responsables de soins et l'astreinte informatique. Déclencher sans délai le signalement sanitaire d'un incident grave. Valider la portée du confinement et les relais disponibles avant toute interruption. Dans les unités touchées, appliquer les procédures dégradées validées, avec contrôle de l'identité et de la fraîcheur de l'information.

**De H1 à H4.** Organiser les relèves de la cellule de crise, mobiliser le prestataire de réponse et prévenir l'assureur. Confirmer la réception du signalement initial. Coordonner avec le SAMU et les établissements voisins les capacités d'accueil. Dresser l'inventaire des moyens encore disponibles : téléphonie, monitorage, automates autonomes, postes de secours.

**De H4 à H24.** Déposer plainte, établir l'état des sauvegardes et le périmètre touché, identifier le vecteur d'entrée probable, statuer sur le plan blanc et la déprogrammation, diffuser une première communication, organiser les relèves pour durer.

La question du paiement surgit vite. Les autorités françaises recommandent de ne pas payer : rien ne garantit un outil de déchiffrement fonctionnel ni la suppression des données volées, le paiement finance de nouvelles attaques et signale une cible solvable. Pour un établissement public, il se heurterait en outre aux règles de la dépense publique. Tout contact avec les attaquants se décide en cellule, avec les enquêteurs. Côté assurance, la loi d'orientation et de programmation du ministère de l'Intérieur de janvier 2023 subordonne l'indemnisation des pertes causées par une cyberattaque au dépôt d'une plainte dans les 72 heures suivant la connaissance de l'atteinte (disposition du Code des assurances, à vérifier dans la version en vigueur).

### Cellule de crise et plans sanitaires

#### Organiser la décision

La cellule de crise distingue deux niveaux, dont la composition détaillée, les fiches de poste et le modèle de main courante figurent en annexe (voir {{ch:cellule-de-crise}}). La cellule décisionnelle, présidée par le directeur ou son représentant, arbitre la continuité des soins, la déprogrammation, la communication, les signalements et les dépenses exceptionnelles. La cellule technique, animée par le DSI ou le RSSI avec le prestataire de réponse, conduit confinement, investigation et reconstruction. Elles se rencontrent à heures fixes, toutes les deux à quatre heures au début puis deux fois par jour, sur une trame constante : situation, impacts, décisions, prochaines étapes. Une crise cyber dure des semaines ; les relèves s'organisent dès le premier jour, faute de quoi l'équipe informatique s'effondre au quatrième.

| Fonction | Rôle en crise |
|---|---|
| Directeur ou directeur de garde | Préside, décide, porte la parole |
| Président de CME, direction des soins | Organisation des soins, déprogrammation |
| DSI et RSSI | Pilotage technique, lien avec le prestataire |
| DPO | Qualification des violations, CNIL |
| Communication | Messages internes et externes |
| Logistique et biomédical | Énergie, équipements, dépendances |
| Responsable de la main courante | Journal des faits et des décisions |

La main courante reste sobre et horodatée, avec le fuseau indiqué une fois pour toutes :

```text
Fuseau : heure de Martinique (UTC-4)
13/09 03:20 | Dir. de garde  | Crise de niveau 4 déclarée, cellule convoquée 04:30
13/09 03:25 | Astreinte DSI  | Liens inter-sites coupés, confirmé par l'opérateur
13/09 03:45 | Cadre de nuit  | Urgences en procédure papier, SAMU informé
```

#### Articuler avec les plans sanitaires

Une cyberattaque majeure est une situation sanitaire exceptionnelle. Chaque établissement dispose d'un plan de gestion des tensions hospitalières et des situations sanitaires exceptionnelles, dont le plan blanc constitue le mode de mobilisation maximale : rappel de personnels, déprogrammation, réorganisation des capacités. Ce plan s'inscrit dans le dispositif régional ORSAN piloté par l'ARS. Son volet cyber décrit les procédures dégradées par activité (urgences, bloc, pharmacie, biologie, imagerie, psychiatrie), la régulation avec le SAMU-centre 15 pour réorienter les patients et la coordination avec les établissements voisins. En Martinique, l'insularité limite les transferts : il faut soigner sur place, en mode dégradé, plus longtemps qu'en métropole. Si la crise survient pendant la saison cyclonique, la cellule intègre aussi la vigilance météorologique et l'état des moyens de secours électriques et de télécommunication.

> **ASTUCE** — Constituez un kit de crise conservé sous clé dans deux lieux distincts : annuaire papier des contacts internes et externes, fiches réflexes, procédures dégradées, plans du réseau, secrets des comptes d'urgence sous pli scellé, quelques portables neufs jamais joints à l'annuaire, téléphones et routeurs 4G. Vérifiez-le à chaque exercice.

### Signaler et communiquer

#### Les signalements obligatoires

Plusieurs signalements s'imposent, chacun avec son fondement et son délai (voir {{ch:cadre-juridique}}). Le signalement à l'ARS passe par le portail national de signalement des événements sanitaires indésirables ; le CERT Santé le reçoit, le qualifie et peut accompagner l'établissement. La notification à la CNIL peut être faite par phases : une notification initiale dans les 72 heures, complétée à mesure que l'investigation progresse. Le chiffrement du DPI constitue en lui-même une violation de données personnelles, par atteinte à la disponibilité, même sans exfiltration prouvée. Pour un GHT désigné opérateur de services essentiels, la notification à l'ANSSI suit l'organisation retenue par le groupement.

| Destinataire | Fondement | Délai | Porteur |
|---|---|---|---|
| ARS et CERT Santé | Art. L1111-8-2 CSP, décret de 2016 | Sans délai | Direction, RSSI |
| CNIL | Art. 33 RGPD, sauf risque improbable | Sans tarder, si possible sous 72 h | Responsable du traitement, aidé du DPO |
| Personnes concernées | Art. 34 RGPD | Meilleurs délais si risque élevé | DPO, direction |
| ANSSI | Régime des OSE | Sans délai | RSSI |
| Autorité NIS 2 | Transposition, à vérifier | 24 h, 72 h, un mois | RSSI |
| Police ou gendarmerie | Code des assurances, L12-10-1 | 72 h si le régime s'applique | Direction |
| Assureur | Contrat | Selon contrat | Direction financière |

Prévenez aussi les partenaires interconnectés (membres du GHT, laboratoires, éditeurs, organismes destinataires des flux de facturation) pour qu'ils protègent leurs propres systèmes. Des modèles de signalement préremplis, conservés dans le kit de crise, font gagner une heure la première nuit.

#### Communiquer en interne

Le premier public est interne : des milliers d'agents découvrent des écrans noirs. Ils ont besoin de consignes simples (ne pas rallumer, ne brancher aucune clé, appliquer les procédures dégradées, savoir à qui s'adresser), répétées à chaque relève par des canaux hors du SI : réunions de cadres, affiches, messages vocaux, liste de diffusion par SMS préparée à froid. Les soignants supportent mieux une panne longue que l'absence d'information.

> **ATTENTION** — Considérez la messagerie et la visioconférence de l'établissement comme compromises tant que l'investigation n'a pas conclu : l'attaquant lit peut-être les échanges de la cellule. Prévoyez un canal de secours indépendant de l'annuaire, et méfiez-vous de l'hameçonnage opportuniste, ces faux messages « du service informatique » qui demandent de réinitialiser son mot de passe.

#### Communiquer à l'extérieur

La communication externe est décidée par la cellule décisionnelle et coordonnée avec l'ARS. Elle dit ce qui est su, ce qui ne l'est pas encore, ce qui est fait pour les patients et quand viendra le prochain point. Elle ne spécule ni sur l'auteur ni sur les données volées, ne minimise pas en parlant d'« incident technique » et ne promet pas de date de retour à la normale. Les patients doivent surtout savoir s'ils doivent venir à leur rendez-vous. Une veille des sites de publication des attaquants et des réseaux sociaux est confiée au prestataire.

```text
Communiqué du Centre hospitalier des Alizés - dimanche 13 septembre, 12 h

Le CHA fait l'objet depuis cette nuit d'une cyberattaque qui rend indisponible
une partie de son système d'information. Les patients sont pris en charge
selon des procédures dégradées. Les urgences vitales sont assurées ; pour les
autres situations, appelez le 15 avant de vous déplacer. Les consultations de
lundi sont maintenues, sauf appel de nos services. L'établissement a signalé
l'incident aux autorités et porté plainte. Prochain point demain à 12 h.
```

> **NOTE** — Le décalage avec la métropole est de 5 heures en hiver et 6 heures en été : un incident détecté à 2 heures en Martinique tombe en pleine matinée parisienne, et un point national fixé à 18 heures à Paris a lieu à midi aux Antilles. Calez les points de situation avec les autorités nationales dès la première heure.

### Reprendre, apprendre, s'exercer

#### Reprendre l'activité

La reprise est longue et ne ramène pas à l'état antérieur. Les applications reviennent par vagues, selon les priorités du PCA-PRA (voir {{ch:pca-pra}}). Chaque retour impose une ressaisie : prescriptions, administrations, résultats et mouvements notés sur papier pendant des jours. Il faut rapprocher les identités créées en mode dégradé, reprendre la facturation de plusieurs semaines de séjours, contrôler les stocks de la pharmacie. Les systèmes reconstruits restent sous surveillance renforcée pendant des mois, car un attaquant mal éradiqué revient. Pour un établissement de taille moyenne, le coût complet d'une crise majeure (prestataires, reconstruction, heures supplémentaires, pertes de recettes) se chiffre en millions d'euros, ordre de grandeur indicatif à rapprocher des budgets de prévention (voir {{ch:aspects-financiers-securite}}).

#### Le retour d'expérience

Le retour d'expérience se fait deux fois. À chaud, dans les jours qui suivent la sortie de crise, une séance courte recueille faits et irritants tant qu'ils sont frais. À froid, un à deux mois plus tard, une analyse structurée reprend la chronologie, les causes techniques, organisationnelles et humaines, ce qui a fonctionné et ce qui a manqué, et produit un plan d'actions suivi par le comité de sécurité. La culture juste s'applique : on cherche les défaillances du système, pas un coupable. L'agent qui a ouvert la pièce jointe n'est pas la cause d'une attaque qui a réussi parce que l'annuaire n'était pas cloisonné. Les enseignements, anonymisés, se partagent avec le GHT et le CERT Santé.

#### S'exercer

Une crise se gère comme on s'y est entraîné. Les guides de l'ANSSI consacrés à la crise d'origine cyber et à l'organisation d'exercices fournissent méthodes et scénarios ; le programme CaRE a fait des exercices de crise l'un de ses axes, selon des modalités à vérifier pour chaque phase. Les formats se combinent (voir {{ch:trames-exercices}}).

| Format | Durée | Objectif | Fréquence |
|---|---|---|---|
| Exercice sur table | 2 à 3 h | Décisions de la direction | Annuelle |
| Exercice fonctionnel | Une journée | Cellule de crise et injects | Annuelle ou biennale |
| Test technique | Quelques heures | Isolement, restauration | Trimestrielle |
| Mode dégradé en unité | 1 à 2 h | Procédures papier | Annuelle par unité |
| Hameçonnage simulé | Campagne | Vigilance des agents | Plusieurs par an |

Un exercice réussi révèle des faiblesses : numéro erroné, procédure introuvable, sauvegarde qui ne restaure pas. Associez-y la direction de garde, la communication, les soignants et, au moins une fois, l'ARS et le SAMU.

### Préparer les soignants : sensibiliser et entraîner

Les soignants sont à la fois les utilisateurs les plus exposés et la première ligne de détection. Ils ouvrent des centaines de messages, partagent des postes, reçoivent des appels de prétendus techniciens, branchent une clé pour récupérer un document ; ce sont aussi eux qui remarquent qu'un écran se comporte étrangement à trois heures du matin, et eux qui soigneront sur papier si le système s'arrête. Une campagne annuelle de diapositives ne les prépare à rien. La sensibilisation utile est un programme continu, centré sur quelques gestes, adapté aux horaires et aux contraintes du soin, et mesuré.

Le contenu tient en peu de messages, ceux de l'affiche de l'{{ch:affiche-bonnes-pratiques}} : signaler sans délai à un numéro unique joignable jour et nuit, verrouiller sa session et ne jamais prêter ses moyens d'authentification, se méfier de toute demande d'identifiants ou de paiement, n'utiliser que les messageries et services autorisés pour les données de patients, savoir où se trouve la procédure dégradée de son unité. La forme compte davantage que l'exhaustivité : séquences de dix minutes pendant les relèves ou les réunions de service, module court intégré à l'accueil des nouveaux arrivants, rappel à chaque changement de semestre des internes, sessions organisées sur les horaires des équipes de nuit, exemples tirés de la vie de l'établissement plutôt que de la presse.

| Public | Message prioritaire | Format | Fréquence | Indicateur |
|---|---|---|---|---|
| Tous les agents | Signaler, verrouiller, se méfier des demandes d'identifiants | Module court, affiche, hameçonnage simulé | Annuelle, campagnes ponctuelles | Taux et délai de signalement |
| Nouveaux arrivants, internes, intérimaires | Compte nominatif, accès au dossier, procédure dégradée de l'unité | Séquence d'accueil de quinze minutes | À l'arrivée | Part formée la première semaine |
| Équipes de soins, jour et nuit | Gestes du mode dégradé, kit papier, réconciliation | Exercice dans l'unité | Annuelle par unité | Part des unités exercées |
| Cadres et médecins responsables | Décision de passer au papier, escalade, information des équipes | Exercice sur table | Annuelle | Délai de décision en exercice |
| Secrétariats, admissions, finances | Fraude au faux fournisseur ou au virement, demandes de dossiers | Cas pratiques | Annuelle | Tentatives signalées |
| Direction de garde | Premières décisions d'une crise cyber | Exercice de crise | Annuelle | Actions du retour d'expérience |

L'hameçonnage simulé est utile à deux conditions. Il est annoncé aux instances et aux agents dans son principe, sans en dévoiler le calendrier ; et il mesure d'abord le signalement, pas seulement le clic. Un établissement où beaucoup cliquent mais où quelques agents signalent dans les cinq minutes détecte l'attaque réelle plus tôt qu'un établissement où personne ne clique ni ne signale. La culture juste s'applique ici comme au retour d'expérience : l'agent qui a cliqué puis signalé aussitôt est remercié, jamais exposé ; la peur produit le silence, qui laisse à l'attaquant les heures dont il a besoin.

Le mode dégradé, enfin, s'apprend par la pratique. Pour un premier exercice d'une heure, l'équipe de nuit peut suivre un patient fictif de l'admission au retour du système : retrouver le kit papier, attribuer une identité provisoire, tracer prescription et administration, transmettre un résultat puis rapprocher les documents avant la ressaisie. Les écarts observés déterminent les points à rejouer. Le contenu de ces procédures est décrit au {{ch:pca-pra}}, et l'annexe consacrée à la cellule de crise propose une liste de contrôle de préparation unité par unité ({{ch:cellule-de-crise}}).

**Scénario fictif.** Lors de sa première campagne d'hameçonnage simulé, le CHA mesure 14 % de clics et 4 % de signalements, le premier arrivant au bout de quarante minutes. Plutôt que de multiplier les campagnes, l'établissement ajoute un bouton de signalement dans la messagerie, intègre une séquence de dix minutes à l'accueil des internes et des intérimaires, et diffuse chaque mois un exemple réel, anonymisé, de message frauduleux reçu par l'établissement. Un an plus tard, le taux de clics a peu baissé, autour de 9 %, mais près d'un tiers des destinataires signalent et le premier signalement arrive en moins de cinq minutes. C'est ce délai que l'équipe de sécurité suit désormais, car c'est lui qui conditionne l'isolement d'une boîte compromise avant qu'elle ne serve de relais.

### Scénario fictif : une nuit de septembre au CHA

#### La chronologie

**Scénario fictif.** Le CHA, établissement support du GHT fictif des Alizés, subit un rançongiciel dans la nuit du samedi 12 au dimanche 13 septembre 2026, en pleine saison cyclonique. Les heures sont celles de la Martinique.

| Moment | Fait | Décision |
|---|---|---|
| Sam. 23 h 10 | Outil d'administration inconnu détecté | Alerte classée moyenne, non escaladée |
| Dim. 2 h 40 | DPI inaccessible, rançon affichée aux urgences | Astreinte DSI appelée |
| 2 h 55 | Chiffrement en cours sur des serveurs | Internet, VPN et liens inter-sites coupés |
| 3 h 20 | Annuaire compromis | Crise de niveau 4 déclarée |
| 3 h 45 | Unités en procédures papier | SAMU informé |
| 4 h 30 | Cellule réunie en salle de secours | Relèves planifiées |
| 5 h 15 | ARS et CERT Santé (11 h 15 à Paris) | Prestataire PRIS activé |
| 6 h 30 | Membres du GHT prévenus | Comptes du GHT gelés |
| 7 h | Activité de lundi évaluée | Plan blanc déclenché |
| 10 h | Copie immuable de samedi 20 h intacte | Bulle saine lancée |
| 11 h | Plainte, assureur informé | Communiqué à 12 h |
| 14 h | Entrée par le VPN d'un mainteneur sans MFA | Accès tiers suspendus |
| 18 h | Annuaire jugé irrécupérable | Reconstruction décidée |
| Lundi | Bloc à 40 %, notification CNIL initiale | Déprogrammation ciblée |
| Mardi | Revendication, menace de publication | Notification CNIL complétée |
| J+5 | DPI restauré en consultation | Ressaisie organisée |
| J+21 | Activité proche de la normale | Plan blanc levé |
| J+60 | Retour d'expérience à froid | Plan d'actions sur 18 mois |

Trois décisions ont pesé. La coupure des liens inter-sites à 2 h 55 a épargné les autres membres du GHT, au prix de leur isolement. La copie immuable, séparée de l'annuaire de production, a ôté toute pertinence à la question du paiement. Le choix de reconstruire l'annuaire plutôt que de le nettoyer a coûté deux jours mais évité une réinfection. Le mercredi, une vigilance pour fortes pluies oblige la cellule à vérifier les groupes électrogènes et la liaison satellitaire de secours, avec une équipe technique déjà épuisée : la crise cyber ne suspend pas les autres risques.

#### Les effets sur Mangot-Vulcin

**Scénario fictif — Mangot-Vulcin.** On suppose ici que le site de Mangot-Vulcin relève de l'établissement de santé mentale du GHT fictif des Alizés, partage l'annuaire et la messagerie du groupement, confie ses analyses au laboratoire du CHA et connecte ses équipes mobiles par le VPN du GHT ; aucune de ces hypothèses ne décrit l'organisation réelle du site. À 6 h 30, la coupure des liens et le gel des comptes le privent de messagerie, de dossier partagé et d'accès distant, alors que son propre réseau n'est pas atteint. L'équipe de nuit poursuit sur papier : transmissions écrites, traitements selon la dernière édition imprimée des prescriptions, appels au pharmacien. La biologie devient le point critique : lithémies et surveillances hématologiques des traitements à risque partent vers un laboratoire de ville sous convention de secours, résultats dictés par téléphone puis relus. Pour les patients en soins sans consentement, les délais légaux des certificats et du contrôle par le juge continuent de courir : le bureau des admissions tient un registre papier des échéances, vérifié chaque jour par la direction. La reconnexion intervient à J+6, après contrôle des postes du site, réinitialisation de tous les mots de passe et second facteur sur le VPN.

#### Ce que le groupement en retient

Le retour d'expérience pointe d'abord l'alerte du samedi soir : un analyste sans consigne d'escalade ni droit d'isolement a laissé filer trois heures et demie. Le mainteneur entré par le VPN ne figurait pas dans l'inventaire des accès tiers ; l'inventaire devient un contrôle trimestriel. Faute de canal de secours, la cellule a d'abord échangé par une messagerie grand public ; un canal indépendant est désormais prévu et testé. Enfin, la convention de biologie de secours de Mangot-Vulcin a été négociée en pleine nuit : chaque site recense désormais ses dépendances au CHA et prévoit une solution pour chacune.

### Erreurs fréquentes

- **Éteindre en panique** — La mémoire vive disparaît avec les traces de l'attaquant ; isoler suffit presque toujours.
- **Attendre la certitude pour escalader** — Les heures perdues à qualifier seul profitent au chiffrement.
- **Piloter par la messagerie compromise** — L'attaquant suit la crise en même temps que la direction.
- **Restaurer trop vite** — Sans éradication, la porte dérobée revient avec les données.
- **Oublier les délais** — CNIL, plainte et assureur ont leurs horloges, week-end compris.
- **Épuiser l'équipe** — Sans relèves, les erreurs graves surviennent au quatrième jour.
- **Sensibiliser par la peur** — Exposer les agents piégés par un hameçonnage simulé décourage le signalement, qui est pourtant le premier détecteur de l'établissement.
- **Bâcler le retour d'expérience** — Les mêmes failles serviront au prochain attaquant.

Pour vérifier que l'établissement est prêt avant la prochaine nuit difficile :

- [ ] Fiche réflexe et seuils de déclenchement validés par la direction
- [ ] Surveillance des alertes la nuit et le week-end, avec droit d'isolement
- [ ] Contrat de réponse aux incidents activable sans délai
- [ ] Copie de sauvegarde immuable ou hors ligne, restauration testée
- [ ] Canal de communication de secours indépendant de l'annuaire
- [ ] Kit de crise dans deux lieux, modèles de signalement prêts
- [ ] Procédures dégradées imprimées dans chaque unité
- [ ] Programme de sensibilisation ciblé par public, accueil des nouveaux arrivants compris, et taux de signalement suivi
- [ ] Dépendances entre sites du GHT recensées, solutions de secours prévues
- [ ] Exercice de crise réalisé dans l'année

### En résumé

- Événement, incident, incident grave et crise appellent des niveaux de pilotage distincts ; dans le doute, on escalade.
- La détection se joue sur les signaux précurseurs, à condition qu'un humain habilité à isoler les surveille nuit et week-end.
- Isoler plutôt qu'éteindre, préserver les preuves, reconstruire l'annuaire, restaurer dans une bulle saine un point antérieur à la compromission.
- Face au rançongiciel, les premières heures décident de tout ; le paiement est déconseillé et la plainte rapide conditionne l'indemnisation.
- La cellule de crise sépare décision et technique, tient une main courante et s'articule avec le plan blanc, le SAMU et l'ARS.
- Signalements à l'ARS et au CERT Santé, à la CNIL, à l'ANSSI si l'établissement est régulé, plainte et assureur : chaque horloge court dès la prise de connaissance.
- La communication passe par des canaux hors du SI compromis, dit ce qui est su et fixe le prochain point.
- Reprise, retour d'expérience sans recherche de coupable et exercices réguliers transforment la crise en progrès.
- La sensibilisation des soignants est un programme continu, court et ciblé, qui mesure d'abord le signalement ; le mode dégradé papier s'apprend par un exercice annuel dans chaque unité.
