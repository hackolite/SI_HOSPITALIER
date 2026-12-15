## Trames de travail et exercices corrigés

Cette annexe rassemble les outils de travail du livre et une série d'exercices corrigés. Les trames reprennent et complètent les fiches de la première édition : observation d'un parcours, fiche application et flux, évaluation d'un domaine, atelier de cartographie, feu vert avant mise en production, contrôle d'une modification, registre des risques et fiche indicateur. Les exercices portent d'abord sur le système d'information hospitalier en général, puis sur la sécurité : besoins DICP, objectifs de reprise, calcul de risque, revue d'habilitations et premières heures d'un incident. Tous les cas sont fictifs ; ils situent l'action au Centre hospitalier des Alizés (CHA), établissement MCO de 650 lits, au sein du GHT fictif des Alizés, ou sur le site de Mangot-Vulcin, sans rien décrire de l'organisation réelle du CHMD. Les trames se prêtent à un usage en formation (EHESP, masters de SI de santé), à l'accueil d'un nouveau chef de projet ou à un atelier d'équipe ; elles ne doivent jamais contenir de données nominatives de patients.

### Trames d'analyse et de conception

#### Fiche d'observation d'un parcours

Cette fiche structure l'observation du travail réel décrite au {{ch:parcours-travail-reel}}. Elle se remplit pendant ou juste après une séance d'observation, puis se fait relire par les professionnels observés, qui corrigent les interprétations erronées.

| Champ | À documenter |
|---|---|
| Parcours et situation observée | Population, étape, contexte et date |
| Déclencheur et résultat attendu | Événement initial et preuve de fin |
| Acteurs et responsabilités | Rôle, équipe, partenaire et relais |
| Informations utilisées | Donnée ou document, source, nécessité, qualité |
| Actions et outils | Étapes réelles, saisies, copies, appels, vérifications |
| Exceptions | Identité incertaine, retard, panne, refus, correction |
| Risques | Confidentialité, erreur, délai, rupture, charge |
| Contrôles | Prévention, détection, escalade, rapprochement |
| Amélioration | Hypothèse, responsable, indicateur et échéance |

#### Fiche application et flux

Une fiche par application, complétée d'une fiche par flux critique, alimente la cartographie catégorisée (voir {{ch:cartographie-applicative}}). Elle se remplit en atelier avec le référent métier et se confirme auprès des exploitants et de l'éditeur.

**Application.** Nom, version, fonction, sites, utilisateurs, propriétaire métier, responsable technique, support, éditeur, contrat, hébergement, date de fin de support, criticité et dépendances.

**Données.** Catégories, finalités, origine, source de référence, accès, durée de conservation, exports, qualité, existence d'un environnement de test alimenté ou non par des données réelles, responsable.

**Flux.** Émetteur, destinataire, événement déclencheur, contenu, format, profil et version, transport, authentification, chiffrement, fréquence, accusé, journalisation, gestion des rejets, reprise, supervision, responsable et procédure de correction (voir {{ch:interoperabilite}}).

**Sécurité.** Besoins de disponibilité, d'intégrité, de confidentialité et de preuve ; profils d'habilitation ; comptes techniques et comptes de l'éditeur ; modalités de télémaintenance ; journaux produits et durée de conservation ; date de la dernière revue des droits et du dernier audit.

**Continuité.** Impact d'un arrêt, RTO, RPO, mode dégradé, contacts, sauvegarde, date et résultat de la dernière restauration testée, ordre de reprise, actions ouvertes.

#### Évaluer un domaine fonctionnel

Cette grille sert à faire le point sur un domaine (admissions, circuit du médicament, imagerie, facturation…) avant un schéma directeur ou un projet de remplacement.

| Question | Réponse à documenter |
|---|---|
| Quelle mission et quel parcours ? | Début, fin, bénéficiaires et exceptions |
| Qui est responsable ? | Métier, technique, données, sécurité, support |
| Quelles données ? | Sources, qualité, identité, accès, conservation |
| Quelles applications et interfaces ? | Périmètres, dépendances, fournisseurs, versions |
| Quels risques ? | Impact clinique, confidentialité, intégrité, disponibilité |
| Quelles preuves ? | Tests, contrôles, incidents, exercices et décisions |
| Quelle évolution ? | Bénéfice attendu, prérequis, coût complet, mesure |

#### Préparer un atelier de cartographie

**Avant.** Choisir un parcours et une question de décision ; identifier les participants et leurs responsabilités ; réunir les procédures et schémas disponibles ; préparer des exemples fictifs ou des données dont l'usage est autorisé.

**Pendant.** Décrire les événements dans l'ordre ; noter acteurs, outils, données, contrôles et délais ; faire émerger les variantes, les erreurs et les contournements ; distinguer les faits observés des hypothèses.

**Après.** Faire valider la carte ; attribuer chaque inconnue et chaque anomalie à un responsable ; relier les risques à des actions ; fixer une date de revue. Ne pas ajouter à la carte de données personnelles qui ne sont pas nécessaires. La méthode est détaillée au {{ch:cartographie-processus}}.

### Trames de décision et de suivi

#### Feu vert avant mise en production

Cette liste se passe en revue lors de la dernière porte de décision d'un projet (voir {{ch:conduite-projet-adoption}}). Une case non cochée donne lieu à une action datée, à une réserve explicitement acceptée ou à un report, jamais à une autorisation implicite.

- [ ] Le problème métier, les bénéficiaires, le périmètre et les critères de succès sont approuvés.
- [ ] Les parcours nominaux, les exceptions et les situations urgentes ont été testés par des utilisateurs représentatifs.
- [ ] Les propriétaires métier, technique, données, flux et support sont identifiés.
- [ ] Les données migrées ou échangées ont été rapprochées et les écarts traités selon des critères approuvés.
- [ ] Les droits sont fondés sur les rôles et le besoin ; leur revue et leur retrait sont organisés.
- [ ] Les comptes par défaut, de test et de recette ont été supprimés ou désactivés.
- [ ] Le DPO a été sollicité ; l'AIPD a été réalisée si elle est requise ; l'information des personnes et l'exercice des droits sont prévus.
- [ ] Le RSSI et les responsables ont examiné les risques, les contrôles, les comptes techniques et les accès du fournisseur.
- [ ] Les journaux nécessaires aux contrôles d'accès sont activés, horodatés et collectés.
- [ ] Les sauvegardes, restaurations, modes dégradés et retours arrière ont été testés selon la criticité.
- [ ] Le contrat, les niveaux de service, la chaîne de sous-traitance et la réversibilité sont compris.
- [ ] Les utilisateurs et le support ont reçu formation, consignes, documentation et voie de signalement.
- [ ] Les indicateurs de départ, la surveillance, les critères de suspension et la revue post-déploiement sont définis.
- [ ] Les réserves, risques résiduels, décisions et personnes qui les acceptent sont consignés.

#### Contrôler une modification

Avant mise en service, confirmer le besoin et son responsable, l'environnement de test, le périmètre des utilisateurs, l'impact sur la sécurité, les interfaces, la compatibilité, les données, la sauvegarde préalable, le retour arrière, la fenêtre d'intervention, la formation et le support. Après mise en service, vérifier les parcours métier concernés, surveiller les anomalies, corriger ou revenir en arrière selon les critères fixés d'avance. Enregistrer la décision et mettre à jour la cartographie. Une modification de profil d'habilitation, d'interface ou de paramétrage de prescription relève de ce contrôle au même titre qu'une montée de version.

#### Registre des risques

Le registre décrit des scénarios et leurs conséquences, jamais les dossiers concernés : on n'y inscrit aucune donnée nominative de patient. Les cotations utilisent les échelles de l'annexe consacrée aux métriques (voir {{ch:metriques-risques}}).

| Champ | Contenu attendu |
|---|---|
| Identifiant | Code stable, par exemple R-07 |
| Scénario | Source de risque, chemin, événement redouté |
| Actif ou activité | Service, application, processus touché |
| Propriétaire | Responsable de l'activité exposée |
| Cotation brute | Gravité par dimension, vraisemblance, niveau |
| Contrôles existants | Mesures en place et preuves de leur efficacité |
| Mesures décidées | Action, responsable, échéance, coût estimé |
| Cotation résiduelle | Niveau après mesures vérifiées |
| Décision | Traitement ou acceptation, signataire, date, durée |

Un registre tenu dans un outil ou un fichier structuré facilite les exports et le calcul automatique. L'entrée suivante, fictive, montre le niveau de détail attendu.

```yaml
id: R-07
scenario: >-
  Compromission du compte de télémaintenance de l'éditeur du PACS,
  puis chiffrement des serveurs d'imagerie
actif: imagerie (PACS, RIS, consoles de diagnostic)
proprietaire: chef de pôle imagerie
cotation_brute:
  gravite: {patients: 3, continuite: 3, donnees: 3}
  vraisemblance: 3
  niveau: critique (9)
controles_existants: [VPN de l'éditeur, mot de passe complexe]
mesures:
  - bastion avec authentification multifacteur
  - ouverture de l'accès à la demande et enregistrement des sessions
cotation_residuelle: {gravite: 3, vraisemblance: 2, niveau: élevé (6)}
decision: plan de traitement accepté par le directeur, échéance juin 2027
revue: décembre 2027
```

#### Canevas de fiche indicateur

Un indicateur sans fiche est une opinion chiffrée. Cette fiche, détaillée au {{ch:donnees-pilotage}}, s'applique aussi aux indicateurs de sécurité du tableau de bord (voir {{ch:tableau-de-bord-securite}}).

| Rubrique | À renseigner |
|---|---|
| Nom et question de décision | … |
| Définition et périmètre | … |
| Population et unité d'analyse | … |
| Numérateur, dénominateur, exclusions | … |
| Sources et règles de qualité | … |
| Période, fréquence, date d'extraction | … |
| Responsable métier et validateur | … |
| Limites, biais et petits effectifs | … |
| Décisions possibles et revue prévue | … |

### Exercices corrigés sur le système d'information hospitalier

#### Identifier les couches d'un incident

**Scénario fictif.** Une infirmière ne parvient pas à ouvrir le dossier patient. Le poste fonctionne ; un collègue accède au même dossier depuis une autre unité. L'assistance constate ensuite qu'une modification récente du profil a retiré un droit nécessaire.

**Questions.** Quel est le symptôme ? Quelles hypothèses faut-il envisager avant le diagnostic ? Quel contrôle évite la répétition ?

**Corrigé.** Le symptôme est une impossibilité d'accès au dossier pour une utilisatrice, dans un contexte donné. Avant de conclure, il faut examiner l'identité numérique, le rôle, l'application, le poste, le réseau et le périmètre du dossier ; qu'un collègue y accède n'exclut ni un problème local ni un problème d'habilitation. La cause observée est ici une modification de profil. La correction doit être autorisée et tracée. Une recette des changements de profils, une validation métier et une revue périodique des accès réduisent le risque ; étendre largement les droits « pour être tranquille » ne serait pas une réponse proportionnée et créerait un risque de confidentialité.

#### Définir un indicateur

**Scénario fictif.** La direction souhaite mesurer les rendez-vous non honorés. Sur une période, l'agenda contient 120 rendez-vous : 10 annulés à l'avance par les patients, 5 annulés par le service, 15 non honorés et 90 réalisés.

**Question.** Calculer le taux si la définition retenue exclut du dénominateur les 15 rendez-vous annulés.

**Corrigé.** La population éligible compte 120 − 10 − 5 = 105 rendez-vous. Le taux vaut 15 / 105, soit environ 14,3 %. Si les annulations étaient conservées au dénominateur, le résultat serait de 12,5 % et ne serait pas comparable au précédent. Avant tout usage réel, il faut fixer dans la fiche indicateur le traitement des annulations tardives, des reprogrammations, des doublons et des données manquantes.

#### Reconnaître un flux incomplet

**Scénario fictif.** Une application A transmet chaque nuit à une application B une liste de rendez-vous. Le fournisseur confirme que le fichier est bien déposé, mais personne ne surveille les rejets de B.

**Question.** Pourquoi le flux n'est-il pas maîtrisé et que faut-il documenter ?

**Corrigé.** Le dépôt d'un fichier ne prouve ni son intégration ni la cohérence des rendez-vous. Il faut définir les responsables, le format et sa version, l'identification des patients, les règles d'ajout, de modification et d'annulation, les accusés, les contrôles, les délais, la file de rejets, la gestion des doublons, la reprise et le rapprochement périodique. Les tests doivent couvrir un fichier invalide, une annulation, un renvoi et une coupure. Les équipes doivent savoir qui reçoit et traite les anomalies, et dans quel délai.

#### Choisir un objectif de reprise

**Scénario fictif.** Une unité estime qu'au-delà de quatre heures d'indisponibilité d'un service, les conséquences deviennent difficiles à maîtriser. Le fournisseur annonce un rétablissement en huit heures et une sauvegarde quotidienne.

**Question.** Que peut-on conclure ?

**Corrigé.** Il existe un écart entre le besoin exprimé et le délai annoncé. Une sauvegarde quotidienne ne garantit pas à elle seule une perte de données acceptable : il faut connaître l'heure de la sauvegarde, son taux de succès, l'existence de journaux, les mécanismes de restauration et les résultats des tests. Il convient de qualifier les impacts avec les métiers, d'étudier les solutions de continuité et les options techniques, puis de faire arbitrer le risque et les moyens. On n'annonce pas un RTO de quatre heures sans preuve que la chaîne complète peut l'atteindre.

#### Examiner une proposition d'intelligence artificielle

**Scénario fictif.** Un fournisseur propose de résumer automatiquement des comptes rendus à partir de données réelles envoyées vers un service externe.

**Questions.** Quelles questions poser avant tout essai ? Quel résultat justifie l'arrêt ?

**Corrigé.** Il faut définir la finalité, les données, les utilisateurs, le bénéfice attendu, l'alternative sans IA, les responsabilités, le cadre légal, l'information des personnes, l'AIPD si elle est requise, l'hébergement, les sous-traitants, les transferts, la conservation, la réutilisation éventuelle des données par le fournisseur, la sécurité et la qualification réglementaire du système (voir {{ch:ia-innovation}}). Un protocole d'évaluation des erreurs, omissions et biais, avec un contrôle humain réel, doit être arrêté avant l'essai. L'arrêt s'impose si les autorisations ou contrôles indispensables manquent, si les erreurs dépassent les seuils validés, ou si la vérification humaine n'est pas possible dans les conditions prévues.

### Exercices corrigés sur la sécurité du système d'information

#### Coter les besoins DICP de deux applications

**Scénario fictif — Mangot-Vulcin.** Le site de Mangot-Vulcin prépare le remplacement de l'application qui gère les soins sans consentement : décisions d'admission et de maintien, certificats médicaux, échéances, saisines du juge, ainsi que le registre des mesures d'isolement et de contention. Pour étalonner la démarche, le comité de projet demande de coter aussi l'intranet documentaire, qui publie les procédures et les menus du self. L'échelle de besoin va de 1 (faible) à 4 (très fort), selon les définitions du {{ch:dicp-risque}}.

**Questions.** Coter la disponibilité, l'intégrité, la confidentialité et la preuve pour chaque application, en justifiant chaque cote par une conséquence concrète. Quelles exigences de sécurité découlent directement de la cotation de la première application ?

**Corrigé.** Le tableau suivant propose une cotation argumentée ; d'autres cotations sont défendables si leur justification est explicite.

| Critère | Soins sans consentement | Intranet | Justification principale |
|---|---|---|---|
| Disponibilité | 3 | 1 | Échéances encadrées par les textes ; papier possible quelques heures |
| Intégrité | 4 | 2 | Une date ou un auteur erroné peut rendre une mesure irrégulière |
| Confidentialité | 4 | 1 | Santé mentale et privation de liberté, stigmatisation durable |
| Preuve | 4 | 1 | Le registre doit établir qui a décidé quoi, et quand |

La disponibilité n'est pas cotée 4 : une panne de quelques heures ne compromet pas les soins, à condition qu'une procédure papier existe et que l'on sache quelles échéances tombent dans les prochains jours. Au-delà d'une journée, le risque de manquer un délai de certificat ou de saisine devient réel, d'où un besoin fort. L'intégrité et la preuve sont maximales parce que ces informations conditionnent la régularité d'une mesure privative de liberté et peuvent être examinées par le juge et par les autorités de contrôle. La confidentialité est maximale pour des raisons évidentes de stigmatisation. Trois exigences en découlent : un horodatage fiable et des journaux non modifiables de toute création ou modification, conservés aussi longtemps que le dossier ; des habilitations restreintes par rôle (psychiatres, cadres, bureau des admissions), avec bris de glace tracé et contrôles a posteriori (voir {{ch:traces-journalisation}}) ; une procédure dégradée appuyée sur un export quotidien chiffré des échéances à sept jours, consultable hors ligne. L'erreur classique consiste à tout coter 4 « par prudence » : une cotation uniforme ne permet plus de hiérarchiser les mesures ni les budgets.

#### Fixer des objectifs de reprise et vérifier qu'ils sont tenables

**Scénario fictif.** Au CHA, la base du système de gestion de laboratoire occupe 1,2 To. Une sauvegarde complète est faite chaque nuit à 1 h ; les journaux de transactions sont sauvegardés toutes les 30 minutes sur une baie distincte, située dans la même salle et intégrée au domaine. Le dernier test de restauration, réalisé il y a quatorze mois, a mesuré un débit de 250 Mo/s. Le chef de service de biologie et la direction des soins indiquent qu'au-delà de deux heures sans résultats, les urgences et la réanimation basculent dans un mode dégradé lourd (résultats téléphonés, analyses urgentes sur automates délocalisés) et qu'au-delà de six heures, il faut envoyer des prélèvements vers un autre laboratoire du GHT. Par hypothèse, les automates conservent localement les résultats des 72 dernières heures.

**Questions.** Proposer un RTO et un RPO argumentés. Estimer le temps de reprise et la perte de données effective en cas de panne du serveur principal, puis en cas de rançongiciel atteignant aussi la baie des journaux. Conclure et proposer des mesures.

**Corrigé.** Le besoin métier fixe un RTO de deux heures. Un RPO de 30 minutes est tolérable, car les automates peuvent retransmettre leurs résultats ; seules les validations biologiques et les commentaires saisis depuis la dernière sauvegarde des journaux seraient à refaire. En cas de panne du serveur avec perte de son stockage, la reprise par restauration se décompose ainsi :

| Étape | Durée estimée |
|---|---|
| Détection, diagnostic et décision de restaurer, de nuit | 30 min |
| Restauration de la sauvegarde complète (1,2 To à 250 Mo/s) | 80 min |
| Rejeu des journaux depuis 1 h du matin | 45 min |
| Contrôles d'intégrité, interfaces, validation biologique | 45 min |
| Total | 3 h 20 |

Le calcul de la restauration est simple : 1 200 000 Mo divisés par 250 Mo/s donnent 4 800 secondes, soit 80 minutes, à condition que le débit mesuré il y a quatorze mois soit toujours valable, ce qui n'est pas acquis. Le RTO de deux heures n'est donc pas tenu par la restauration ; seule une réplique de la base dans une seconde salle, avec bascule exercée, peut l'atteindre. La perte de données effective reste de l'ordre de 30 minutes si la baie des journaux est intacte. Dans le scénario du rançongiciel, la baie des journaux, intégrée au domaine, est probablement chiffrée elle aussi : la perte remonte au moins à la sauvegarde complète de la nuit, si celle-ci a survécu, et la reprise ne commencera qu'après l'investigation et la reconstruction d'une infrastructure saine, ce qui se compte en jours. Il faut donc distinguer deux objectifs : un RTO de deux heures pour une panne technique, porté par la réplication, et un objectif de reprise « cyber » exprimé en jours, couvert par un mode dégradé et une convention de secours avec un autre laboratoire du GHT. Les mesures attendues sont une copie quotidienne immuable ou hors ligne, des journaux répliqués hors du domaine, un test de restauration annuel chronométré de bout en bout, interfaces comprises, et un exercice des procédures dégradées (voir {{ch:pca-pra}} et {{ch:sauvegarde-restauration}}).

#### Calculer et prioriser des risques

**Scénario fictif.** Le RSSI du CHA prépare le comité de sécurité. Quatre scénarios ont été cotés en atelier, dimension par dimension, avec les échelles de l'annexe sur les métriques.

| Scénario | Gravité par dimension | Vraisemblance |
|---|---|---|
| A Télémaintenance permanente de l'éditeur du PACS, sans MFA | Continuité 3, données 3 | V3 |
| B Vol d'un portable non chiffré contenant des exports de consultations | Données 3, image 2 | V2 |
| C Interface d'admission créant des doublons d'identité | Patients 3, continuité 1 | V3 |
| D Indisponibilité de l'intranet pendant deux heures | Continuité 1 | V3 |

**Questions.** Calculer la gravité, le score et le niveau de chaque scénario, puis les classer. Recalculer le risque résiduel de A après mise en place d'un bastion avec authentification multifacteur et ouverture des accès à la demande, de B après chiffrement intégral des portables, et de C après ajout d'un contrôle de doublons dans l'interface, traité chaque jour par la cellule d'identitovigilance. Qui accepte chaque risque résiduel ?

**Corrigé.** La gravité est le maximum des dimensions. A vaut G3 × V3 = 9, critique ; B vaut G3 × V2 = 6, élevé ; C vaut G3 × V3 = 9, critique ; D vaut G1 × V3 = 3, modéré. A et C sont à égalité de score et de gravité : la règle de départage place C en tête, car il atteint les patients (risque d'erreur de patient sur un résultat ou une prescription). Le classement est donc C, A, B, D. Un participant qui aurait moyenné les dimensions aurait coté B à 2,5 et l'aurait fait passer derrière D, ce qui est absurde.

Pour A, le bastion, l'authentification multifacteur et l'ouverture à la demande sont des mesures de prévention indépendantes : tant qu'elles ne sont pas vérifiées, on n'admet qu'un niveau de réduction (G3 × V2 = 6, élevé) ; après un audit ou un test d'intrusion concluant, on peut descendre à V1 (G3 × V1 = 3, modéré). Pour B, le chiffrement ne rend pas le vol moins vraisemblable, mais neutralise l'exposition des données : la dimension « données » tombe à 1, la gravité est désormais portée par l'image (G2), d'où G2 × V2 = 4, modéré, à condition que l'outil de gestion du parc prouve que tous les portables sont chiffrés. Pour C, le contrôle de doublons abaisse la vraisemblance d'un niveau (G3 × V2 = 6, élevé) ; il reste à agir sur l'interface elle-même. Le résiduel élevé de C est accepté par le directeur ou son délégataire, sur proposition du responsable des admissions et de la cellule d'identitovigilance ; les résiduels modérés de A et B relèvent respectivement du chef de pôle imagerie et du chef de service concerné ; D est accepté par la direction de la communication sans mesure supplémentaire (voir {{ch:appreciation-risques}}).

#### Revoir les habilitations d'un service

**Scénario fictif.** Le 1er décembre, la cellule de gestion des identités du CHA rapproche l'annuaire, l'export des ressources humaines et les journaux de connexion pour le pôle urgences-réanimation. On sait en outre que le compte de l'éditeur du DPI est actif en permanence et sans authentification multifacteur, que le compte de service de sauvegarde appartient au groupe des administrateurs du domaine avec un mot de passe inchangé depuis 2019, et que le journal du proxy montre une navigation sur Internet depuis le compte d'administration adm.lpaul.

| Compte | Titulaire ou usage | Situation | Dernière connexion |
|---|---|---|---|
| a.martin | Infirmière | Mutée de la réanimation au bloc le 1er octobre | 30 novembre |
| j.belrose | Interne | Stage terminé le 31 octobre | 28 octobre |
| s.joseph | Aide-soignant | Retraité depuis le 30 septembre | 15 novembre |
| urgences1 | Compte partagé de l'accueil | Aucun titulaire | 1er décembre |
| prest_dpi | Télémaintenance de l'éditeur | Contrat actif | 27 novembre |
| svc_sauvegarde | Compte de service | Aucun titulaire | 1er décembre |
| adm.lpaul | Administrateur système | Agent de la DSI en poste | 30 novembre |
| m.edouard | Cadre de santé | En poste, sans changement | 1er décembre |

**Questions.** Repérer les anomalies et les classer par priorité. Proposer les actions immédiates et les mesures structurelles. Proposer deux indicateurs de suivi.

**Corrigé.** Sept comptes sur huit présentent une anomalie ; seul celui du cadre de santé est conforme.

| Compte | Anomalie | Action immédiate | Priorité |
|---|---|---|---|
| s.joseph | Connexion six semaines après le départ | Désactiver, analyser les traces, ouvrir un incident | 1 |
| prest_dpi | Accès distant permanent sans MFA | Désactiver hors intervention, passer par le bastion | 1 |
| svc_sauvegarde | Privilèges excessifs, secret ancien | Réduire les droits, changer le secret, surveiller | 2 |
| adm.lpaul | Compte à privilèges utilisé pour naviguer | Séparer compte d'administration et compte bureautique | 2 |
| urgences1 | Compte générique en unité de soins | Remplacer par une session nominative rapide | 3 |
| a.martin | Cumul des droits de deux services | Retirer les droits de réanimation | 3 |
| j.belrose | Compte actif après la fin du stage | Vérifier la nouvelle affectation, puis désactiver | 3 |

La connexion de s.joseph n'est pas une simple question d'hygiène : quelqu'un a utilisé ce compte après le départ de son titulaire, qu'il s'agisse d'un collègue qui connaissait le mot de passe ou d'un attaquant. Il faut préserver les traces, informer le RSSI et le DPO, et déterminer s'il y a eu violation de données, ce qui déclencherait l'analyse de la notification à la CNIL dans les 72 heures. Le compte de sauvegarde est le deuxième point sensible : les groupes de rançongiciels ciblent en priorité l'infrastructure de sauvegarde, et un compte de service administrateur du domaine avec un secret ancien leur ouvre la voie. Pour j.belrose, la prudence s'impose avant de désactiver : l'interne peut avoir été affecté à un autre service de l'établissement pour le semestre suivant. Les mesures structurelles sont l'alimentation automatique de l'annuaire par les mouvements RH, avec désactivation le jour du départ ; une date de fin obligatoire pour les internes, intérimaires et prestataires ; une recertification trimestrielle des droits par les cadres des unités sensibles ; un modèle d'administration cloisonné par niveaux et un bastion pour les comptes à privilèges (voir {{ch:iam}}). Deux indicateurs suffisent pour commencer : le délai médian entre la sortie RH et la désactivation du compte, avec une cible d'un jour ouvré, et la part des comptes à privilèges protégés par authentification multifacteur, avec une cible de 100 %.

#### Conduire les premières heures d'un incident

**Scénario fictif.** Un dimanche à 3 h 10, le technicien d'astreinte du CHA reçoit une alerte de l'EDR : chiffrement massif de fichiers sur deux serveurs de fichiers et sur un serveur d'interfaces. À 3 h 25, l'infirmière de nuit des urgences appelle : le DPI répond très lentement et un fichier intitulé « LISEZ-MOI » est apparu sur un partage réseau. L'astreinte de direction n'a pas encore été prévenue. Le CHA partage son annuaire avec l'établissement de santé mentale du GHT.

**Questions.** Quelles actions mener dans la première heure, dans quel ordre et par qui ? Que faut-il éviter ? Quels signalements effectuer et dans quels délais ? Comment protéger la continuité des soins ?

**Corrigé.** La chronologie suivante est un ordre de grandeur réaliste ; l'essentiel est que l'isolement, l'alerte de la direction et le basculement en mode dégradé interviennent dans la première heure.

| Délai | Action | Acteur |
|---|---|---|
| 3 h 25 à 3 h 40 | Ouvrir la main courante, protéger les sauvegardes et appliquer le confinement prévu au plan local avec les équipes de soins | Astreintes technique et clinique |
| 3 h 30 | Prévenir l'astreinte de direction et l'astreinte DSI ou RSSI | Technicien d'astreinte |
| Sans délai dès qualification de la gravité | Signaler l'incident grave par le circuit sanitaire national et prévenir les partenaires concernés | Direction et RSSI |
| 3 h 45 | Confirmer le passage en mode dégradé aux urgences et dans les unités | Cadre de nuit, astreinte de direction |
| 4 h 00 | Arbitrer les liaisons à maintenir en fonction des besoins de soins et des relais disponibles | Direction, soignants et DSI |
| 4 h 30 | Réunir la cellule élargie, vérifier les alertes et les contacts de secours | Directeur ou son représentant |
| Matinée | Confirmer la mobilisation du prestataire de réponse et prévenir l'assureur | RSSI et direction |
| Sans tarder, si possible sous 72 h | Notifier la CNIL si la violation est susceptible d'engendrer un risque pour les personnes | Responsable du traitement avec le DPO |

Le piège de cet exercice serait de décider une coupure générale avant de savoir comment les unités vont appeler du renfort ou recevoir les résultats urgents. Utiliser les canaux de crise prévus, faire préserver les preuves par les intervenants compétents et attendre la validation technique puis métier avant toute remise en service. Le paiement d'une rançon ne garantit ni la restitution ni la non-publication des données. La direction organise aussi la plainte, la déclaration à l'assureur et le signalement à l'ANSSI si le régime applicable l'exige.

La perte de disponibilité peut à elle seule constituer une violation de données. Documenter chaque violation, même lorsqu'une notification n'est pas requise. Distinguer la notification de l'autorité de contrôle et l'information des personnes en cas de risque élevé, sous réserve des exceptions prévues par l'article 34 du RGPD. Pour la continuité, la direction évalue avec le SAMU l'opportunité d'orienter certains patients vers d'autres établissements et le déclenchement du plan blanc si l'activité est durablement compromise. L'annuaire partagé impose d'associer immédiatement l'établissement de santé mentale : la coupure des liaisons le touche directement (voir {{ch:incidents-crise}} et {{ch:cellule-de-crise}}).

> **NOTE** — Ces exercices gagnent à être joués en équipe pluridisciplinaire, avec un minuteur et un observateur. Le corrigé compte moins que la discussion qu'il provoque entre soignants, informaticiens, directeurs et DPO, qui découvrent souvent à cette occasion qu'ils n'avaient pas la même lecture des priorités.

### Questions de révision

Les questions suivantes se prêtent à un contrôle de connaissances ou à une discussion de fin de session. Les éléments de réponse figurent à la suite.

1. Pourquoi une source de référence doit-elle être définie par donnée et non uniquement par application ?
2. Quelle différence existe-t-il entre un accusé de transport, une intégration réussie et une prise en compte métier ?
3. Pourquoi un compte nominatif ne suffit-il pas à justifier l'accès à l'intégralité d'un dossier ?
4. Quelles étapes relient un soin réalisé à un recueil d'activité ou à une facture, et pourquoi ne sont-elles pas équivalentes ?
5. Comment distinguer une stratégie de continuité d'un plan technique de restauration ?
6. Pourquoi le SI biomédical exige-t-il une coordination particulière entre professionnels, ingénierie biomédicale, DSI et fournisseur ?
7. Quels éléments permettent de comparer deux indicateurs calculés dans des unités différentes ?
8. Pourquoi faut-il préparer la réversibilité avant le choix d'un fournisseur ?
9. Pourquoi la gravité d'un scénario se calcule-t-elle par le maximum des dimensions plutôt que par leur moyenne ?
10. Pourquoi une sauvegarde jamais restaurée ne réduit-elle pas le risque résiduel ?
11. Qu'est-ce qui distingue le RTO d'une application du délai de retour à la normale de l'activité ?
12. Pourquoi le RSSI ne doit-il pas signer l'acceptation d'un risque métier ?
13. Pourquoi faut-il séparer le compte d'administration du compte bureautique d'un administrateur ?
14. Quels signalements un établissement public de santé doit-il envisager après une attaque par rançongiciel avec vol de données ?

**Éléments de réponse.** Une application peut être source pour un champ et consommatrice pour un autre. Chaque accusé correspond à une étape distincte, et seule la prise en compte métier prouve que l'information a servi. L'accès dépend aussi du rôle et de la participation à la prise en charge. Soin, codage et facturation ont des finalités et des responsables différents. La continuité maintient les activités, éventuellement en mode dégradé, tandis que la reprise rétablit les services techniques. Les dispositifs médicaux ont des contraintes cliniques, réglementaires et de maintenance spécifiques. La comparaison d'indicateurs suppose des définitions, des périmètres et des périodes cohérents. La sortie d'un contrat engage données, coûts et continuité, et se négocie mal une fois le fournisseur choisi.

**Éléments de réponse (sécurité).** La moyenne masque la dimension la plus grave, qui est précisément celle qui appelle une décision. Une sauvegarde non testée n'apporte aucune preuve de restauration possible dans le délai voulu. Le RTO mesure le rétablissement d'un service technique ; le retour à la normale inclut la ressaisie, le rattrapage de l'activité déprogrammée et la levée des modes dégradés, souvent bien plus longs. Le RSSI instruit et conseille, mais le risque appartient au responsable de l'activité exposée et, en dernier ressort, au directeur. Un compte à privilèges utilisé pour lire ses messages ou naviguer expose ses identifiants à l'hameçonnage et aux codes malveillants. Après un rançongiciel avec vol de données, il faut envisager le signalement de l'incident grave à l'ARS et au CERT Santé, la notification à la CNIL et, le cas échéant, l'information des personnes concernées, le signalement à l'ANSSI selon le régime applicable, le dépôt de plainte et la déclaration à l'assureur.
