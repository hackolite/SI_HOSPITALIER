## Feuille de route pour Mangot-Vulcin : cent jours, un an, trois ans

Ce chapitre propose une feuille de route pédagogique à la personne qui prend la responsabilité du système d'information ou de sa sécurité sur un site de santé mentale comme Mangot-Vulcin : chef de projet, DSI, RSSI ou responsable d'un programme de transformation. Il découpe le temps en trois horizons — cent jours pour comprendre et sécuriser l'urgent, un an pour consolider et livrer, trois ans pour structurer et rendre durable — et associe à chaque étape des livrables, des preuves et un volet sécurité inspiré du socle promu par les programmes nationaux. Les premiers mois décident de la crédibilité d'un responsable. Deux erreurs opposées les menacent : se perdre dans une cartographie exhaustive qui ne débouche sur rien, ou lancer de grands projets sans connaître l'existant ni ses fragilités. La démarche qui suit cherche le juste milieu : découvrir vite, protéger tout de suite ce qui doit l'être, puis construire.

> **NOTE** — Cette feuille de route est un exercice de méthode. Elle ne décrit ni le calendrier, ni les projets, ni les responsables, ni le niveau de sécurité réels du CHMD. Les montants, délais et objectifs chiffrés sont fictifs ou indicatifs et doivent être recalés sur la situation locale.

### Principes de construction

Six principes guident la feuille de route. Découvrir avant de supposer : rien n'est tenu pour acquis sur l'existant, ni les applications, ni les contrats, ni les sauvegardes. Traiter l'urgent sans attendre l'exhaustif : une sauvegarde absente ou un accès distant sans protection justifient une décision dans la semaine, cartographie ou non. Raisonner en preuves : un « oui, c'est fait » se vérifie par un document daté, une capture, un procès-verbal de test. Ajuster l'ambition à la capacité réelle des équipes, souvent réduite dans les établissements de santé mentale, où une petite équipe informatique couvre plusieurs sites, l'ambulatoire et le médico-social. Respecter le calendrier du territoire : saison cyclonique de juin à novembre, décalage horaire de cinq ou six heures avec les éditeurs installés en métropole, délais d'approvisionnement du matériel. Enfin, inscrire chaque action dans la trajectoire du GHT et du schéma directeur, présentés au {{ch:trajectoire-schema-directeur}}, plutôt que de créer une stratégie parallèle.

| Horizon | Objectif dominant | Livrable principal | Validation |
|---|---|---|---|
| Jours 1-30 | Écouter, cadrer | Carte des acteurs, risques urgents | Direction |
| Jours 31-60 | Cartographier, qualifier | Fiches applications et flux, registre | Comité SI |
| Jours 61-90 | Tester | Comptes rendus d'exercice, plan d'actions | Directoire |
| Jours 91-100 | Arbitrer | Décisions signées, moyens, dates de vérification | Direction |
| Mois 4-12 | Consolider, livrer | Socle de sécurité, premiers projets | Comité SI |
| Années 2-3 | Structurer, durer | Schéma directeur, SMSI proportionné | Instances, GHT |

Le calendrier ci-dessous suppose une arrivée en janvier ; il montre surtout que la saison cyclonique recouvre une bonne partie de la première année et doit être prise en compte dans la programmation des bascules.

```text
Mois           1  2  3  4  5  6  7  8  9  10 11 12 | An 2     | An 3
Écouter        ===                                 |          |
Cartographier     ===                              |          |
Tester               ===                           |          |
Conservatoire  +++++++++                           |          |
Socle sécurité          ===========================| maintien | maintien
Projets                 PPPPPPPPPPPPPPPPPPEEEEEEEEE| vagues   | vagues
Cyclones                      ~~~~~~~~~~~~~~~~~~   | ~~~~~~   | ~~~~~~
P = pilote, E = extension, ~ = saison cyclonique (juin à novembre)
```

### Jours 1 à 30 : écouter, cadrer, protéger l'urgent

Le premier mois est consacré à l'écoute. Il s'agit de rencontrer la direction, la DSI, la présidence de la commission médicale, les responsables de pôle, les cadres de santé, des professionnels de terrain, la qualité et la gestion des risques, le DIM, le RSSI, le DPO, les services supports (ressources humaines, finances, services techniques, logistique) et, selon les sujets, les partenaires du territoire. Le périmètre institutionnel est confirmé : sites, activités, structures rattachées, interfaces avec le GHT et les autres entités, responsabilités de chacun. Au moins un parcours représentatif est observé, de même qu'une nuit ou un week-end et une journée avec une équipe mobile. Les irritants et incidents récents sont recueillis sans chercher de fournisseur ni de solution.

#### Mesures conservatoires de sécurité

En parallèle, six questions sont posées dès la première semaine, chacune appelant une preuve et non une réponse verbale. Existe-t-il une copie des sauvegardes déconnectée ou immuable, et quand a eu lieu la dernière restauration réussie d'une application critique ? Qui détient des droits d'administration sur l'annuaire et les serveurs, et combien de comptes de service disposent de privilèges élevés ? Quels accès distants existent — télétravail, télémaintenance des éditeurs et du biomédical, prestataires — et sont-ils protégés par une authentification multifacteur ? Quels services sont exposés sur Internet, et sont-ils à jour ? La liste des contacts de crise (astreinte, éditeurs, ARS, CERT Santé, assureur) existe-t-elle sur papier ? Les agents savent-ils à qui signaler un incident ?

Une réponse défavorable à l'une des trois premières questions constitue un risque immédiat : elle est portée à la direction avec une proposition de traitement, sans attendre la fin du diagnostic. Une copie hors ligne des sauvegardes peut être constituée en quelques jours avec du matériel simple ; un accès de télémaintenance permanent peut être fermé et rouvert à la demande. Ces mesures n'ont pas l'élégance d'un programme, mais elles coupent les chemins d'attaque les plus fréquents.

**Livrables.** Carte provisoire des parties prenantes ; liste des parcours à étudier ; registre des hypothèses et des inconnues ; réponses prouvées aux six questions ; décisions urgentes prises ou demandées.

### Jours 31 à 60 : cartographier et qualifier

Le deuxième mois produit l'inventaire des applications et des flux critiques, sur le modèle de la fiche application et flux : fonction, sites, utilisateurs, propriétaire métier, responsable technique, éditeur et contrat, hébergement, données et sensibilité, dépendances, mode dégradé, dernière restauration testée. Chaque fiche est validée par son propriétaire. La carte des dépendances partagées — annuaire, réseau inter-sites, énergie, téléphonie, prestataires — révèle souvent des points uniques de défaillance que personne ne possède. L'identité est examinée par quelques mesures simples : taux de doublons, part des identités qualifiées, délai de traitement des anomalies. Avec le DIM et les métiers, une première question de pilotage est choisie et sa définition écrite. Les actions sont classées selon le risque, l'urgence, les dépendances et la capacité à les mener.

#### Qualifier le niveau de sécurité

La posture de sécurité est évaluée avec une grille publique plutôt qu'avec un questionnaire maison : le guide d'hygiène informatique de l'ANSSI et ses 42 mesures, complété par les domaines du programme CaRE, offre un repère partagé avec l'ARS et le GHT. L'examen porte sur l'organisation de l'annuaire et des comptes à privilèges, le niveau de correctifs, la couverture de la protection des postes et serveurs, la segmentation du réseau, l'exposition sur Internet, les contrats et certifications des hébergeurs, l'état du registre des traitements et des analyses d'impact. Il débouche sur un registre initial d'une quinzaine de risques au plus, chacun avec un propriétaire pressenti.

> **ATTENTION** — Aucun test technique — balayage de ports, audit de l'annuaire, test d'hameçonnage — ne se pratique sans autorisation écrite de la direction et information de l'exploitant. Un accès ou un maintien non autorisé dans un système relève des articles 323-1 et suivants du Code pénal, y compris pour un agent bien intentionné ; un prestataire mandaté doit disposer d'une convention précisant périmètre, dates et méthodes.

**Livrables.** Fiches applications et flux validées ; carte des dépendances ; évaluation de la posture de sécurité ; registre initial des risques ; fiche d'indicateur ; premières propositions de trajectoire.

### Jours 61 à 90 : tester les fondamentaux

Le troisième mois éprouve ce que les deux premiers ont décrit. Un exercice sur table simule une indisponibilité du dossier patient pendant quarante-huit heures ; la restauration d'une application critique est réalisée dans un environnement isolé et chronométrée ; un parcours est testé avec ses exceptions. Les écarts sont documentés et les résultats présentés aux instances. Un cas d'usage numérique ou d'intelligence artificielle n'est qualifié que si le problème est avéré, le périmètre autorisé et les contrôles disponibles.

**Scénario fictif — Mangot-Vulcin.** L'équipe restaure la base du dossier patient en cinq heures sur une infrastructure isolée. À la septième heure, la connexion depuis l'unité d'hospitalisation fonctionne. Le cadre du CMP signale pourtant que plusieurs rendez-vous déplacés depuis la veille ont repris leur ancienne date. Pendant l'exercice, deux secrétariats ont tenu des listes de repli distinctes et personne n'a reçu mission de les rapprocher avec l'agenda restauré. La reprise n'est validée qu'à la trente et unième heure, pour une cible de huit heures. Le compte rendu distingue les sept heures de rétablissement technique des vingt-quatre heures consacrées à rendre le service de nouveau utilisable sans ambiguïté. Le plan de correction prévoit une fiche de changement numérotée, un responsable du rapprochement par secteur et une validation commune par les deux secrétariats. Un nouvel exercice est programmé trois mois plus tard (voir {{ch:sauvegarde-restauration}}).

#### Un premier exercice de crise cyber

Un exercice sur table de trois heures simule un rançongiciel découvert un vendredi à 22 h. Il ne teste pas la technique mais la décision : qui est prévenu, par quel moyen si la messagerie est chiffrée, qui décide de couper les accès Internet, comment les unités travaillent sans dossier, qui signale l'incident à l'ARS et au CERT Santé, qui parle aux équipes et à la presse. La main courante de l'exercice devient la première version des fiches réflexes. Le {{ch:incidents-crise}} détaille le déroulement d'une crise réelle.

**Livrables.** Comptes rendus d'exercice ; plan de correction avec responsables et dates ; décision argumentée de lancer, différer ou arrêter les initiatives en cours.

### Jours 91 à 100 : obtenir une décision et une date de retour

Au matin du centième jour, la direction doit pouvoir ouvrir le registre et distinguer une mesure décidée d'une proposition. L'équipe ramène les constats du trimestre à quelques choix explicites. Chaque choix indique le coût de l'attente, le temps des professionnels à réserver, la personne habilitée à décider, la mesure provisoire et la date à laquelle une preuve sera présentée.

| Constat fictif | Arbitrage à J100 | Preuve attendue |
|---|---|---|
| Deux agendas de repli divergents | Réserver deux demi-journées communes aux secrétariats ; différer l'extension à un autre CMP | À J120, rapprocher vingt changements fictifs sans perte ni doublon |
| Remplaçants absents de la liste d'appel | Confier la mise à jour au cadre de garde et désigner un suppléant | À J110, joindre les deux équipes lors d'un exercice hors horaire de bureau |
| Objectif de huit heures non tenu | Maintenir le dispositif papier et financer un second exercice complet | À J180, chronométrer de la panne simulée à la validation des deux agendas |

Un test de rapprochement réussi à J120 ne clôt pas le risque de reprise : il ne mesure qu'une étape. La direction demande que le second exercice inclue au moins un rendez-vous annulé, un changement de lieu et une information arrivée après le début du rapprochement. Si les secrétariats terminent dans les huit heures mais que deux équipes ont reçu des listes différentes, la reprise reste refusée. Le procès-verbal consigne ce motif plutôt qu'un simple voyant rouge.

### Mois 4 à 12 : consolider, livrer, apprendre

La suite de la première année déploie par étapes adaptées au risque. Chaque étape confirme ses prérequis — formation, support, sécurité, qualité, continuité, mesure du résultat — avant de passer à la suivante. La feuille de route est réexaminée chaque trimestre à partir des incidents, des retours des équipes, des évolutions réglementaires, des coûts et de la capacité réelle. Les urgences de sécurité ou de continuité n'attendent jamais la fin d'un chantier en cours. Les bascules lourdes sont programmées hors du cœur de la saison cyclonique et hors des périodes de congés des éditeurs ; les pièces de rechange critiques sont stockées sur place.

| Chantier | Objectif mesurable | Prérequis | Période |
|---|---|---|---|
| Relais vers l'ambulatoire | Délai médian sous 24 h | AIPD à jour, profils | M4-M9 |
| Qualité de l'identité | Identités qualifiées en hausse | Cellule active | M4-M12 |
| Sauvegardes | Copie immuable, test trimestriel | Périmètre complet | M4-M6 |
| Authentification forte | Accès distants et admins couverts | Annuaire assaini | M4-M8 |
| Détection | Postes et serveurs couverts | Inventaire fiable | M6-M12 |
| Continuité | Procédures dégradées testées | Bilan d'impact | M6-M12 |

Le chantier du relais vers l'ambulatoire est celui que décrit le {{ch:cas-fil-rouge}} : il sert de projet pilote pour la méthode, car il est visible, utile aux équipes et assez petit pour être mené à terme dans l'année. Le nombre de chantiers simultanés est plafonné — cinq ou six au plus pour une petite équipe —, faute de quoi aucun n'aboutit.

### Années 2 et 3 : structurer et rendre durable

La deuxième et la troisième année transforment les acquis en fonctionnement normal. Le schéma directeur de l'établissement est aligné sur celui du GHT et sur sa trajectoire de convergence, sans renoncer aux spécificités de la psychiatrie et de l'ambulatoire (voir {{ch:ght}}). Un système de management de la sécurité proportionné est mis en place : politique, rôles, registre des risques, revue de direction annuelle, sans viser nécessairement une certification. Les services critiques sont homologués, le plan de reprise est testé chaque année, y compris par une bascule réelle quand l'architecture le permet. Les contrats sont revus pour la réversibilité, les applications anciennes décommissionnées avec archivage de leurs données, les compétences consolidées par des binômes et une documentation tenue à jour. La préparation de la certification de la Haute Autorité de santé et des obligations issues de la transposition de NIS 2 — dont le périmètre et le calendrier sont à vérifier dans les textes en vigueur, comme l'indique le {{ch:cadre-juridique}} — s'appuie sur les mêmes preuves.

#### Budget et ressources

La part du budget d'exploitation consacrée au SI dans les hôpitaux français est couramment estimée autour de 1,5 à 2 %, et la part du budget SI consacrée à la sécurité souvent recommandée entre 5 et 10 %. Pour un établissement fictif dont le budget d'exploitation serait de 80 M€, cela donnerait un budget SI de 1,2 à 1,6 M€ et une enveloppe de sécurité de 60 à 160 k€ par an : de quoi entretenir un socle, rarement de quoi le construire. Les financements nationaux par programme et la mutualisation au sein du GHT comblent l'écart, à condition de budgéter dès l'origine les coûts récurrents qu'ils laissent derrière eux. Le tableau suivant donne des ordres de grandeur indicatifs pour un établissement fictif d'environ 400 postes, à recaler sur devis ; le {{ch:aspects-financiers-securite}} en détaille la méthode.

| Poste | Investissement indicatif | Fonctionnement annuel |
|---|---|---|
| Sauvegarde immuable et copie hors ligne | 40 à 120 k€ | 10 à 25 k€ |
| Authentification forte | 10 à 40 k€ | 5 à 15 k€ |
| EDR et surveillance externalisée | 15 à 40 k€ | 40 à 100 k€ |
| Exercices et continuité | 10 à 30 k€ | 5 à 15 k€ |
| Correspondant sécurité local (0,5 ETP) | Néant | 30 à 40 k€ |

### Le volet sécurité : un socle d'inspiration CaRE

Le programme CaRE (Cybersécurité accélération et Résilience des Établissements), lancé fin 2023 pour la période 2023-2027, finance par vagues successives des mesures de résilience : exercices de crise, sauvegardes, continuité et reprise d'activité, maîtrise des annuaires, réduction de l'exposition sur Internet, détection. L'enveloppe annoncée est de l'ordre de 750 M€ ; le détail des phases, des prérequis et des montants doit être vérifié auprès de l'ARS et de l'ANS. Indépendamment de son financement, ce socle constitue une liste de priorités cohérente, que la feuille de route reprend sous forme de mesures prouvables.

| Mesure du socle | Preuve attendue | Horizon | Porteur |
|---|---|---|---|
| Sauvegarde hors ligne ou immuable | Restauration chronométrée | J30, puis M6 | DSI |
| Authentification multifacteur | Taux de couverture des comptes | M8 | DSI, RSSI |
| Comptes à privilèges maîtrisés | Inventaire, cloisonnement engagé | M12 | DSI |
| Exposition Internet réduite | Registre des ouvertures revu et justifié | M6 | RSSI |
| Correctifs | Délai de correction des failles critiques | M12 | DSI |
| Détection | Couverture, alertes traitées 24 h/24 | M12 | DSI, prestataire |
| Exercices | Un exercice cyber par an, actions closes | J90, puis annuel | Direction |
| Sensibilisation | Taux de signalement des hameçonnages | Continu | RSSI |
| Continuité | Procédures dégradées testées | M12 | Cadres, DSI |

L'ordre n'est pas arbitraire. Un rançongiciel suit typiquement le même chemin : un accès initial par un service exposé ou un identifiant volé, une élévation de privilèges dans l'annuaire, la destruction des sauvegardes, puis le chiffrement. La sauvegarde hors ligne vient en premier parce qu'elle garantit la reprise quand tout le reste a échoué ; l'authentification multifacteur ensuite, parce qu'elle ferme l'accès initial le plus courant ; la maîtrise des privilèges enfin, parce qu'elle empêche la propagation. Chaque mesure coupe un maillon de la chaîne, et aucune ne suffit seule.

> **ASTUCE** — Rattachez chaque mesure du socle à trois usages de sa preuve : le dossier de financement, les éléments attendus par la certification HAS et le questionnaire de l'assureur. Une même restauration chronométrée, documentée une fois, répond aux trois et évite de produire trois dossiers différents pour la même réalité.

### Tableau de bord de progression

Le tableau de bord présenté chaque trimestre au comité tient sur une page. Il décrit, par domaine, la preuve disponible au départ, le résultat visé et l'instance qui le revoit ; il ne remplace pas les indicateurs détaillés, mais il rend visible la progression.

| Domaine | Preuve initiale | Résultat visé | Revue |
|---|---|---|---|
| Gouvernance | Rôles dispersés | Propriétaires et arbitrages consignés | Direction |
| Applications et flux | Inventaire partiel | Cartographie critique maintenue | Propriétaires |
| Identité et données | Écarts non mesurés | Indicateurs de qualité suivis | Identitovigilance, DIM |
| Accès | Droits non revus | Revue semestrielle, départs traités | RSSI, cadres |
| Sauvegarde et reprise | Restauration non testée | Tests réussis dans l'objectif | DSI, métiers |
| Détection et réponse | Alertes non suivies | Alertes traitées, exercice annuel | RSSI |
| Projets et adoption | Résultats imprécis | Bénéfices mesurés | Sponsors |

Chaque indicateur clé dispose d'une fiche courte. L'exemple suivant montre qu'un indicateur honnête peut afficher un échec : c'est précisément ce qui lui donne de la valeur.

```yaml
indicateur: restauration_application_critique
question: "Savons-nous restaurer le dossier patient dans le délai convenu ?"
definition: durée entre la panne simulée et la validation commune des agendas
cible: "8 heures au plus (objectif de reprise convenu avec les métiers)"
frequence: trimestrielle
source: procès-verbal de test signé par la DSI et les deux secrétariats
responsable: responsable de la production
derniere_valeur: "31 heures (test du troisième mois, échec partiel)"
prochaine_mesure: "J180, après révision de la procédure de rapprochement"
```

Les niveaux de maturité se lisent par preuves et non par une note : exploratoire quand un responsable et une procédure sont identifiés, structuré quand des contrôles et des revues sont planifiés, piloté quand les résultats sont mesurés, les exercices réalisés et l'amélioration démontrée. Le {{ch:maturite-amelioration}} détaille cette lecture.

### Risques de la feuille de route et erreurs fréquentes

Une feuille de route a ses propres risques, qui méritent le même traitement que ceux du SI : un signal d'alerte, une parade, un responsable.

| Risque | Signal d'alerte | Parade |
|---|---|---|
| Cartographie sans fin | Aucun test au troisième mois | Dates d'exercice fixées d'avance |
| Dispersion | Plus de six chantiers ouverts | Plafond de chantiers simultanés |
| Dépendance à une personne | Procédure connue d'un seul agent | Binômes, documentation |
| Saison cyclonique | Bascule prévue en septembre | Calendrier hors du pic |
| Financement temporaire | Coûts récurrents non budgétés | Coût complet sur cinq ans |
| Lassitude des équipes | Exercices reportés | Exercices courts, retours visibles |
| Socle sacrifié | Mesure reportée pour un projet | Socle protégé dans les arbitrages |

Les erreurs les plus fréquentes tiennent moins à la technique qu'au pilotage. Arriver avec un plan tout fait, importé d'un autre établissement, et le dérouler sans écouter. Confondre l'inventaire et la connaissance : une liste d'applications sans propriétaires ni dépendances ne sert à rien en crise. Présenter des intentions comme des résultats, au risque de découvrir pendant un incident que la sauvegarde « en place » n'était pas restaurable. Ouvrir des chantiers que l'équipe ne peut pas porter, puis les laisser s'enliser. Oublier que les financements par programme s'arrêtent, mais que les licences et les contrats de surveillance continuent. Enfin, traiter la sécurité comme un sujet distinct de la feuille de route, alors qu'elle en conditionne chaque étape.

Une revue trimestrielle de la feuille de route peut s'appuyer sur la liste suivante.

- [ ] Chaque mesure conservatoire dispose d'une preuve datée.
- [ ] Le dernier test de restauration a atteint l'objectif, ou un nouveau test est daté.
- [ ] Les risques du registre ont tous un propriétaire qui a accepté ou traité le risque.
- [ ] Le nombre de chantiers ouverts respecte le plafond convenu.
- [ ] Les bascules des six prochains mois évitent le cœur de la saison cyclonique.
- [ ] Les coûts récurrents des mesures financées sont inscrits au budget.
- [ ] Les actions issues des exercices sont closes ou replanifiées avec justification.
- [ ] Le tableau de bord a été présenté et a donné lieu à au moins une décision.

### En résumé

- La feuille de route découpe le temps en trois horizons : cent jours pour comprendre et protéger l'urgent, un an pour consolider, trois ans pour rendre durable.
- Dès la première semaine, six questions de sécurité appellent des preuves ; les réponses défavorables sur les sauvegardes, les privilèges et les accès distants sont traitées sans attendre.
- La cartographie s'appuie sur des fiches validées par leurs propriétaires et une grille publique de posture de sécurité, dans un cadre d'autorisation écrit.
- Le troisième mois est celui des tests : restauration chronométrée, exercice d'indisponibilité, exercice de crise cyber ; un échec en exercice est un résultat utile.
- Le socle de sécurité d'inspiration CaRE suit l'ordre de la chaîne d'attaque : sauvegarde hors ligne, authentification multifacteur, maîtrise des privilèges, puis détection et exercices.
- Le budget de sécurité courant entretient un socle mais le construit rarement ; financements nationaux et mutualisation GHT exigent de prévoir les coûts récurrents.
- Le calendrier tient compte du territoire : saison cyclonique, décalage horaire avec les éditeurs, délais d'approvisionnement.
- La feuille de route se pilote comme un risque : tableau de bord trimestriel, plafond de chantiers, revue des preuves et décisions consignées.
