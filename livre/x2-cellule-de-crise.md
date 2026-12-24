## Cellule de crise : organisation et fiches réflexes

Cette annexe fournit le matériel prêt à l'emploi d'une cellule de crise numérique : composition et rôles, salle et moyens de secours, tenue de la main courante, cinq fiches réflexes, modèles de messages, liste de contrôle de préparation de la cellule et liste de contrôle du mode dégradé, unité par unité. La démarche de réponse à incident est développée au {{ch:incidents-crise}} et la continuité des activités au {{ch:pca-pra}}. Les fiches sont volontairement courtes : elles servent dans les premières heures, quand personne n'a le temps de lire un plan de quarante pages. Elles s'adaptent à l'organisation locale, aux astreintes et aux dispositifs de gestion des situations sanitaires exceptionnelles de l'établissement.

> **ATTENTION** — Un plan de crise stocké uniquement sur l'intranet, la messagerie ou un partage réseau disparaît avec le SI qu'il est censé secourir. Conservez des exemplaires papier à jour dans la salle de crise, chez l'administrateur de garde et dans la mallette d'astreinte de la DSI.

### Déclencher et structurer la crise

Une crise commence lorsque l'organisation ordinaire ne suffit plus : l'astreinte technique ne peut plus résoudre seule, les soins sont affectés au-delà d'un service, ou l'événement exige des décisions de direction et une communication externe. Le déclenchement revient au directeur ou à l'administrateur de garde, sur proposition de l'astreinte informatique, du RSSI ou d'un chef de service. Mieux vaut déclencher trop tôt et lever rapidement que réunir la cellule à la douzième heure, quand les décisions structurantes ont déjà été prises par défaut. La cellule numérique ne fonctionne pas en parallèle de la cellule de crise hospitalière : elle s'y intègre, et une crise cyber majeure peut conduire au déclenchement du plan blanc.

| Niveau | Critères indicatifs | Organisation |
|---|---|---|
| Incident | Panne ou alerte circonscrite, sans effet sur les soins | Astreinte DSI, information du RSSI |
| Alerte | Application vitale dégradée, suspicion de compromission | Cellule restreinte : direction, DSI, RSSI, soins |
| Crise | Plusieurs services touchés, durée incertaine, exposition externe | Cellule complète, plan blanc à envisager |

La crise s'organise en deux cellules qui ne se confondent pas. La cellule décisionnelle arbitre, priorise les activités, autorise les dépenses et valide la communication. La cellule technique diagnostique, confine, restaure et propose des options chiffrées en délai. Un interlocuteur unique, en général le DSI, fait le lien entre les deux ; un ingénieur qui répond en direct aux questions de la direction pendant qu'il restaure une base ne fait bien ni l'un ni l'autre. Dans un GHT, l'établissement support et le RSSI de groupement sont prévenus dès le niveau alerte, car les interconnexions peuvent propager l'incident ou devoir être coupées ({{ch:ght}}).

### Composition et rôles

| Rôle | Titulaire type | Missions principales |
|---|---|---|
| Directeur de crise | Directeur ou administrateur de garde | Décide, arbitre, engage les moyens |
| Coordinateur | Directeur adjoint, gestion des risques | Anime, rythme, suit les actions |
| Main courante | Assistant de direction formé | Consigne faits, décisions, actions |
| Référent médical | Président de CME ou délégué | Évalue l'impact clinique, priorise |
| Direction des soins | Coordonnateur des soins | Modes dégradés, effectifs, unités |
| DSI | DSI ou adjoint | Pilote la cellule technique |
| RSSI | RSSI ou RSSI de GHT | Qualifie, confine, signale |
| DPO | DPO | Violation de données, CNIL, personnes |
| Communication | Chargé de communication | Messages internes, presse, réseaux |
| Logistique | Services techniques | Énergie, locaux, transports, vivres |
| Juridique | Affaires juridiques | Plainte, assurance, contrats |
| Ressources humaines | DRH | Relèves, rappels, soutien des équipes |

Selon le scénario, la cellule s'adjoint le pharmacien (circuit du médicament), l'ingénieur biomédical (dispositifs connectés), le responsable des admissions et le médecin DIM (identités, mouvements, reprise des données). La cellule technique réunit le DSI, le RSSI, les ingénieurs système et réseau, les éditeurs concernés et, en cas d'attaque, un prestataire de réponse aux incidents, de préférence qualifié par l'ANSSI, avec l'appui du CERT Santé. Chaque rôle a un suppléant nommé : une crise qui dure trois semaines use les titulaires bien avant la fin.

Le rythme est fixé dès la première réunion : point de situation toutes les deux à quatre heures au début, puis deux fois par jour. Chaque point suit le même ordre : situation, impact sur les soins, actions en cours, décisions demandées, besoins, prochaine échéance. Les relèves sont planifiées dès le premier jour, avec des vacations de douze heures au plus et une passation écrite.

### Salle de crise et moyens de secours

La salle principale est alimentée par le groupe électrogène, accessible par badge et clé physique, et ne dépend d'aucun service du SI pour fonctionner. Une salle de repli est désignée sur un autre bâtiment ou un autre site. En territoire insulaire, au moins l'une des deux doit rester utilisable pendant un épisode cyclonique, ce qui exclut les locaux vitrés ou inondables.

| Moyen | Usage | Vérification |
|---|---|---|
| Annuaire papier des contacts | Internes, ARS, CERT Santé, éditeurs, assureur | Trimestrielle |
| Téléphones hors téléphonie IP | Appels si le cœur de réseau tombe | Essai mensuel |
| Téléphone satellite | Cyclone, coupure des câbles sous-marins | Essai trimestriel |
| Postes de crise hors domaine, clés 4G | Messagerie de secours, consultation | Mise à jour mensuelle |
| Imprimante autonome, ramettes | Formulaires dégradés, affichage | Semestrielle |
| Classeur de crise | PCA, fiches réflexes, cartographie, plans réseau | À chaque révision |
| Enveloppe scellée | Comptes d'urgence, codes d'accès | Contrôle du scellé |
| Paperboard, horloge, lampes | Suivi visuel, coupure électrique | Semestrielle |

La messagerie de secours repose sur des comptes créés hors de l'annuaire de l'établissement, connus à l'avance des membres de la cellule. Ne discutez jamais d'une compromission par la messagerie ou la visioconférence d'un domaine potentiellement contrôlé par l'attaquant. Le décalage horaire avec la métropole, de cinq heures en hiver et de six heures en été, impose de connaître à l'avance les horaires et numéros d'astreinte des éditeurs et prestataires situés en Europe.

### Tenir la main courante

La main courante est le journal chronologique de la crise. Elle consigne chaque information reçue, chaque décision et chaque action, avec l'heure, l'émetteur et la suite donnée. Elle sert à la conduite de la crise, aux signalements, à la plainte, à l'assureur, au retour d'expérience et, le cas échéant, au juge. Elle se tient sur un registre papier aux pages numérotées ou sur un poste de crise isolé ; on ne rature pas, on corrige par une nouvelle ligne. Une seule horloge de référence est désignée, car la synchronisation des serveurs peut être elle-même défaillante. Chaque ligne distingue le fait, l'hypothèse et la décision.

| Heure | Émetteur | Type | Contenu | Suite |
|---|---|---|---|---|
| hh:mm | Nom, fonction | Information, décision ou action | Fait constaté ou décision | Responsable, échéance |

**Scénario fictif.** Extrait de la main courante du Centre hospitalier des Alizés lors d'une attaque nocturne simulée en exercice.

```text
02:47  Astreinte DSI   INFO  Alerte EDR : chiffrement sur 3 serveurs de fichiers
02:50  Adm. de garde   DEC   Alerte DSI, RSSI, cadre de nuit ; incident grave
02:55  Direction       ACT   Signalement initial ARS / CERT Santé
03:10  Astreinte DSI   ACT   Confinement ciblé validé avec les soins et le biomédical
03:40  RSSI            INFO  Comptes admin créés à 01:12 : compromission probable
03:45  Dir. de crise   DEC   Niveau CRISE ; repli concerté avec les sites du GHT
03:50  Dir. de crise   DEC   Modes dégradés : urgences, pharmacie, laboratoire
04:20  DSI             INFO  Copie hors ligne de J-1 disponible ; contrôles en cours
05:00  RSSI            ACT   Signalement complété ; compte rendu au GHT
08:00  Dir. de crise   DEC   Point presse reporté ; message interne n° 2 diffusé
```

### Fiches réflexes

Pour constituer le classeur de garde, reporter chaque fiche sur une page, avec les contacts locaux, le responsable de sa mise à jour et la date du dernier exercice. Elle indique le déclencheur, les premières actions, les erreurs à éviter, les signalements et le critère de sortie. Les priorités de restauration s'appuient sur la cartographie applicative ({{ch:cartographie-applicative}}).

| Scénario | Premier décideur | Signalements à examiner |
|---|---|---|
| Rançongiciel | Administrateur de garde | ARS et CERT Santé, CNIL, plainte, assureur |
| Panne réseau majeure | DSI d'astreinte | Opérateur, ARS si soins touchés |
| Fuite de données | Directeur, DPO | Documenter le risque ; selon le cas, notifier la CNIL et informer les personnes |
| Indisponibilité du DPI | DSI et direction des soins | Éditeur, signalement sanitaire sans délai si incident grave |
| Alerte cyclonique | Directeur | Préfecture, ARS selon consignes |

#### Rançongiciel

- **Déclencheur** — fichiers chiffrés, note de rançon, alerte massive de l'EDR, création inexpliquée de comptes d'administration.
- **Dès l'alerte** — déclencher la cellule et les procédures dégradées adaptées, effectuer sans délai le signalement sanitaire d'un incident grave. Avec les responsables cliniques et biomédicaux, décider du confinement selon le plan local, en préservant les fonctions vitales et les liaisons de secours.
- **Premières vingt-quatre heures** — qualifier le périmètre, préserver les preuves, confirmer la bonne réception du signalement, solliciter un prestataire de réponse, déposer plainte, informer l'assureur, évaluer avec le DPO les risques pour les personnes et les obligations de notification.
- **À éviter** — contacter l'attaquant ou envisager un paiement sans décision de la direction et sans avis des autorités, qui recommandent de ne pas payer ; restaurer sur un environnement non assaini ; réutiliser des comptes potentiellement compromis.
- **Sortie** — environnement reconstruit et assaini, applications vitales restaurées et vérifiées par les métiers, surveillance renforcée en place ({{ch:sauvegarde-restauration}}).

#### Panne réseau majeure

- **Déclencheur** — perte du cœur de réseau, d'une liaison inter-sites ou de l'accès opérateur, par exemple après une avarie de câble sous-marin.
- **Première heure** — distinguer panne et attaque, identifier les sites et applications touchés, basculer sur les liens de secours, informer les services par téléphone, activer les modes dégradés des sites isolés.
- **À éviter** — multiplier les redémarrages d'équipements sans diagnostic ; présumer qu'un lien de secours empruntant le même fourreau ou le même opérateur est indépendant.
- **Sortie** — liaisons rétablies, flux en attente rejoués et contrôlés, rejets d'interfaces traités ({{ch:securite-reseau}}).

#### Fuite ou exposition de données

- **Déclencheur** — données de patients publiées ou mises en vente, envoi à un mauvais destinataire, perte d'un support non chiffré, accès illégitime détecté.
- **Première heure** — faire cesser l'exposition, préserver les traces, informer le DPO et la direction, ouvrir la fiche de violation.
- **Premières soixante-douze heures** — qualifier les données et les personnes concernées, notifier la CNIL si la violation présente un risque, décider de l'information des personnes, préparer la réponse aux sollicitations ({{ch:cadre-juridique}}).
- **À éviter** — télécharger soi-même les données publiées depuis un poste de l'établissement ; minimiser publiquement avant d'avoir qualifié.
- **Sortie** — notifications faites, personnes informées, cause corrigée, mesures suivies.

#### Indisponibilité prolongée du DPI

- **Déclencheur** — dossier patient inaccessible au-delà de la durée tolérée fixée dans le PCA, quelle qu'en soit la cause.
- **Première heure** — déclencher les procédures papier, distribuer les classeurs de prescriptions et d'administration, imprimer ou consulter le dernier état des traitements depuis la consultation de secours, prévenir pharmacie, laboratoire et imagerie ({{ch:dossier-patient-medicament}}).
- **À éviter** — laisser chaque service improviser son propre support ; oublier les patients entrés pendant la coupure.
- **Sortie** — application restaurée, saisie rétrospective organisée et priorisée, rapprochement des identités et des mouvements validé par les admissions.

#### Alerte cyclonique

- **Avant l'impact** — vérifier la copie hors ligne et l'externalisation des sauvegardes, les cuves de carburant, les stocks de pièces critiques, les moyens satellitaires ; confiner sur site une équipe d'astreinte technique ; décider de l'arrêt contrôlé des systèmes non essentiels.
- **Pendant** — tenir la main courante, surveiller énergie et climatisation, limiter les interventions aux urgences vitales, maintenir le contact avec la cellule hospitalière et la préfecture selon les consignes.
- **Après** — inspecter les salles techniques (eau, humidité, sel), redémarrer dans l'ordre de la cartographie, contrôler les liaisons et la synchronisation, reprendre les données saisies hors ligne.
- **À éviter** — rouvrir les salles avant la levée des consignes de sécurité ; relancer en bloc toutes les applications.

### Modèles de messages

Les messages ci-dessous se rédigent avant la crise, se valident par la direction et la communication, et se gardent sous forme imprimée. Les signalements officiels utilisent toujours le formulaire en vigueur, qui prévaut sur ces trames.

```text
MESSAGE INTERNE N° 1 - INCIDENT INFORMATIQUE MAJEUR - [date, heure]
Un incident touche le système informatique de l'établissement.
1. N'allumez pas, n'éteignez pas, ne redémarrez pas les postes concernés.
2. Ne branchez aucune clé USB ni aucun équipement personnel.
3. Appliquez les procédures dégradées de votre service (classeur rouge).
4. Signalez tout comportement anormal au [numéro unique de crise].
Prochain message : [heure]. Direction de crise.
```

```text
SIGNALEMENT INITIAL (ARS / CERT SANTÉ) - éléments à réunir
- Établissement, FINESS, contact joignable 24 h/24 (hors messagerie atteinte)
- Date et heure de détection ; date estimée de début
- Nature supposée (rançongiciel, fuite, panne) et périmètre connu
- Impact sur les soins : services, activités suspendues, transferts
- Mesures prises : isolement, coupures, modes dégradés
- Données personnelles possiblement concernées (oui / non / inconnu)
- Appuis sollicités : prestataire, éditeurs, forces de l'ordre
```

```text
DÉCLARATION D'ATTENTE (PRESSE, RÉSEAUX)
Le [établissement] fait face depuis le [date] à un incident informatique.
La prise en charge des patients est assurée selon des procédures adaptées.
Les autorités compétentes ont été informées. Une nouvelle information
sera communiquée le [date, heure]. Contact presse : [nom, téléphone].
```

```text
AFFICHAGE ACCUEIL (PATIENTS ET VISITEURS)
En raison d'un incident informatique, certains délais peuvent être allongés.
Les soins urgents sont assurés. Merci de vous munir de vos ordonnances,
résultats et documents médicaux. Nos équipes vous informeront.
```

> **NOTE** — Ne citez ni le type d'attaque, ni le groupe supposé, ni une date de retour à la normale dans les premiers messages publics. Ces éléments changent dans les premiers jours, et chaque correction entame la crédibilité de l'établissement.

### Clore la crise et capitaliser

La fin de crise est une décision du directeur de crise, consignée dans la main courante, sur des critères annoncés : activités vitales rétablies, menace contenue, modes dégradés levés ou stabilisés. La sortie est progressive : la cellule passe en mode de suivi, les points s'espacent, la responsabilité revient aux circuits ordinaires. Un débriefing à chaud a lieu dans les quarante-huit heures, un retour d'expérience à froid dans le mois, selon une démarche de culture juste qui cherche les causes et non des coupables. La main courante, les messages et les décisions sont archivés pour les procédures en cours.

### Liste de contrôle de préparation

- [ ] Les critères de déclenchement et les niveaux de crise sont validés par la direction.
- [ ] Chaque rôle de la cellule a un titulaire et un suppléant nommés, formés et joignables.
- [ ] La salle de crise et la salle de repli sont équipées, testées et accessibles sans le SI.
- [ ] L'annuaire papier des contacts a été vérifié au cours du dernier trimestre.
- [ ] Les comptes de messagerie de secours fonctionnent hors de l'annuaire de l'établissement.
- [ ] Le classeur de crise contient les fiches réflexes, le PCA et la cartographie à jour.
- [ ] Les modèles de messages sont validés par la direction et la communication.
- [ ] Le contrat d'un prestataire de réponse aux incidents est signé ou un accès à un dispositif mutualisé est prévu.
- [ ] Le contrat d'assurance et la procédure de plainte sont connus de la cellule.
- [ ] Un exercice de crise a eu lieu dans les douze derniers mois et ses actions sont suivies.
- [ ] Les procédures cycloniques numériques sont revues avant chaque saison, en juin.

### Liste de contrôle du mode dégradé, unité par unité

La liste précédente vérifie la préparation de la cellule de crise ; celle-ci vérifie celle des unités, là où le mode dégradé se joue. Le cadre de l'unité la renseigne chaque trimestre avec un référent, et les résultats remontent au comité de sécurité. Elle décline les principes du {{ch:pca-pra}} et complète la préparation des équipes décrite au {{ch:incidents-crise}}. Les durées et seuils indiqués sont des exemples, à aligner sur le plan de continuité de l'établissement.

**Avant : le kit et les informations**

- [ ] Le classeur du mode dégradé est à l'emplacement indiqué par l'affiche de l'unité et sa version date de moins d'un an.
- [ ] Les formulaires préimprimés couvrent au moins soixante-douze heures : prescription, administration, transmissions, demandes d'examens, commandes à la pharmacie.
- [ ] La plage d'identités provisoires réservée à l'unité est connue, non consommée, et la procédure de rapprochement y est jointe.
- [ ] Une liste récente des patients présents, de leurs traitements en cours et de leurs allergies est disponible sur papier ou sur un poste de secours, à la fréquence fixée par le plan de continuité.
- [ ] L'annuaire papier — garde, astreintes, pharmacie, laboratoire, imagerie, cellule de crise — a été vérifié au cours du trimestre.
- [ ] Le poste de consultation et l'imprimante de secours ont été testés au cours du trimestre.

**Pendant : décider et tracer**

- [ ] Les seuils de passage au papier et la personne qui décide sont affichés, ainsi que le délai au-delà duquel la direction de garde est prévenue.
- [ ] Le circuit des résultats critiques par téléphone est connu : qui appelle, qui reçoit, où l'appel est noté.
- [ ] Chaque feuille porte l'identité vérifiée du patient, la date, l'heure et l'auteur de chaque acte ; les feuilles sont numérotées et conservées hors de portée des personnes non habilitées.
- [ ] Dans les unités concernées, un échéancier papier suit les échéances juridiques des soins sans consentement et des mesures d'isolement et de contention.

**Après : revenir sans erreur**

- [ ] Le responsable annonce l'heure de retour au SI et désigne le support de référence pour éviter deux prescriptions ou deux administrations du même traitement.
- [ ] L'ordre de ressaisie est fixé avec les soignants selon les urgences : traitements actifs et administrations déjà faites, résultats critiques, échéances juridiques, puis actes facturables.
- [ ] La pharmacie relit les prescriptions ressaisies et la cellule d'identitovigilance contrôle les identités provisoires avant clôture.
- [ ] Les pièces à conserver sont versées au dossier ; seules les copies dont la destruction est autorisée sont éliminées par la filière confidentielle.

**S'entraîner**

- [ ] L'unité a réalisé un exercice de mode dégradé dans les douze derniers mois, de nuit au moins une année sur deux.
- [ ] Les nouveaux arrivants ont été informés de l'emplacement du kit et des seuils de déclenchement dès leur première semaine.

Une case non cochée n'est pas une faute de l'unité mais une action à porter. Le comité de sécurité consolide les résultats par pôle et suit la part des unités prêtes, indicateur qui trouve sa place dans le tableau de bord de l'{{ch:tableau-de-bord-securite}}.
