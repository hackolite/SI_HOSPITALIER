## Conduire un projet SIH et réussir l'adoption

Un projet de système d'information hospitalier n'est pas terminé quand le logiciel est installé, ni quand le contrat est soldé : il l'est quand le service fonctionne durablement dans les unités, la nuit comme le jour, et qu'il améliore ce qu'il devait améliorer. Entre la signature et ce résultat s'étend un chemin semé de risques propres à l'hôpital : professionnels peu disponibles, activité qui ne s'arrête jamais, erreurs d'identité aux conséquences cliniques, données sensibles, dépendance à des éditeurs éloignés. Ce chapitre décrit ce chemin : cadrage, phases et portes de décision, choix entre cycle en V et méthodes agiles, gestion des exigences, recette (y compris de sécurité et d'identitovigilance), migration, bascule et retour arrière, conduite du changement, formation, accompagnement de proximité, réseau des référents métiers, ergonomie et prévention de la fatigue numérique, et mesure de l'usage. Il s'appuie sur la répartition des rôles posée au {{ch:gouvernance-moa-moe}} et débouche sur l'exploitation traitée au {{ch:achats-exploitation}}.

### Cadrer avant de construire

Une note de cadrage définit le problème, les bénéficiaires, le périmètre et le hors-périmètre, les objectifs mesurables, les hypothèses, les contraintes, les risques, les dépendances, la gouvernance, les ressources, le coût complet, le calendrier et les critères de succès. Elle précise aussi ce qui invaliderait le projet : un projet sans critère d'arrêt ne s'arrête jamais, il s'enlise. Un objectif comme « moderniser le dossier de soins » est trop large pour piloter ; il faut le traduire en résultats observables, par exemple supprimer un type précis de retranscription ou réduire un délai documenté. Ces résultats supposent une situation de référence mesurée avant le projet, faute de quoi l'évaluation finale se réduira à des impressions.

Le cadrage désigne nommément les rôles : un sponsor de direction qui arbitre, un chef de projet métier qui porte le besoin et la recette, un chef de projet technique côté DSI, un référent médical et un référent soignant, ainsi que les fonctions de conseil (RSSI, DPO, identitovigilance, pharmacie, DIM selon le sujet). Le temps métier est chiffré et obtenu, pas supposé : pour un projet structurant, un chef de projet métier à mi-temps et des référents à hauteur de 10 à 20 % de leur temps sont des ordres de grandeur courants, à financer par des remplacements. L'analyse de risques du projet et, lorsque le traitement de données le justifie, l'analyse d'impact relative à la protection des données (AIPD) démarrent dès le cadrage, car elles influencent l'architecture (voir {{ch:appreciation-risques}}).

La note de cadrage tient en quelques pages. Sa structure peut être formalisée comme suit, ici pour un projet fictif repris dans le scénario de fin de chapitre :

```yaml
projet: Traçabilité informatisée des administrations (fictif)
probleme: >-
  Retranscription manuelle des prescriptions sur un plan de soins papier
  dans six unités ; écarts relevés lors d'un audit de dossiers.
beneficiaires: [patients hospitalisés, infirmiers, médecins, pharmacie]
perimetre: six unités d'hospitalisation complète
hors_perimetre: [CMP, hôpital de jour, dispensation nominative]
objectifs:
  - "Lignes de prescription retranscrites : de 100 % à 0 %"
  - "Administrations tracées en temps réel : au moins 90 % à trois mois"
situation_de_reference: audit de 60 dossiers avant lancement
contraintes: [activité 24/7, couverture Wi-Fi inégale, rotation des équipes]
risques: [erreur d'identité, panne de nuit, charge de saisie]
gouvernance:
  sponsor: directeur des soins
  chef_de_projet_metier: cadre supérieur de santé
  chef_de_projet_technique: ingénieur de la DSI
  validation_clinique: pharmacien et représentant de la CME
criteres_arret:
  - "Pas de mode dégradé testé pour la nuit avant la bascule"
  - "Erreur d'identité non résolue en recette de bout en bout"
```

### Phases et portes de décision

Un projet hospitalier se découpe en phases séparées par des portes de décision. Chaque porte précise qui approuve, quelles preuves sont exigées et comment traiter une réserve. Les réserves se classent en bloquantes (pas de passage), majeures (passage avec plan de correction daté) et mineures (corrigées dans le fil de l'eau). Décider d'arrêter à une porte n'est pas un échec : c'est l'usage normal du dispositif, et c'est beaucoup moins coûteux qu'un abandon après déploiement.

| Phase | Livrables principaux | Porte et preuve exigée |
|---|---|---|
| Découverte | Irritants, situation de référence | Problème confirmé, sponsor désigné |
| Cadrage | Note de cadrage, risques initiaux | Objectifs, budget et critères d'arrêt validés |
| Conception | Parcours cibles, données, architecture | Validation par métier, DSI, RSSI et DPO |
| Réalisation | Paramétrage, interfaces, documentation | Tests unitaires passés, prêt pour recette |
| Recette | Procès-verbaux, réserves classées | Aucune réserve bloquante, homologation |
| Préparation | Formation, support, plan de bascule | Liste de contrôle de bascule signée |
| Déploiement | Bascules successives, suivi renforcé | Poursuivre, suspendre ou revenir en arrière |
| Évaluation | Bilan comparé à la référence | Généraliser, faire évoluer ou sortir |

En santé, une recette technique réussie n'autorise pas par elle-même un usage clinique : la porte de préparation exige la validation des responsables médicaux et soignants, et celle de déploiement la vérification que les modes dégradés sont connus des équipes. Lorsque le logiciel relève du règlement (UE) 2017/745 sur les dispositifs médicaux, la conception vérifie son marquage et sa destination revendiquée, et le déploiement organise la matériovigilance.

#### Cycle en V, agilité et approches hybrides

La plupart des projets hospitaliers ne développent pas de logiciel : ils déploient un progiciel d'éditeur, et la véritable « construction » est le paramétrage, les interfaces et l'adaptation des pratiques. Le cycle en V reste dominant parce qu'il s'accorde avec la commande publique : un marché décrit un périmètre, des livrables et des opérations de vérification formelles, souvent désignées par les sigles VABF (vérification d'aptitude au bon fonctionnement) et VSR (vérification de service régulier). Son défaut connu est de découvrir tard un besoin mal compris. Les méthodes agiles livrent par incréments courts, de deux à quatre semaines, montrés aux utilisateurs et ajustés ; elles conviennent aux développements internes, aux portails et aux produits de données, à condition de disposer d'un responsable de produit réellement disponible, ce qui est rare chez les cliniciens.

| Approche | Adaptée à | Condition de succès | Risque principal |
|---|---|---|---|
| Cycle en V | Progiciel au forfait, infrastructure | Spécifications complètes, recette formelle | Besoin mal compris découvert tard |
| Agile | Développement interne, portail, données | Responsable de produit disponible | Dérive du périmètre |
| Hybride | Progiciel fortement paramétrable | Cadre contractuel en V, paramétrage itératif | Jalons mal compris des parties |

L'approche hybride est la plus réaliste : le cadre contractuel et l'infrastructure suivent un cycle en V, tandis que le paramétrage des formulaires, des protocoles et des écrans se fait par itérations courtes, avec démonstration à un groupe d'utilisateurs toutes les deux ou trois semaines. Le contrat doit le permettre, par exemple au moyen d'unités d'œuvre de paramétrage plutôt que d'un forfait figé.

### Gérer les exigences

Les exigences se rédigent à partir de situations de travail plutôt que sous la forme « le logiciel doit permettre de… ». Un scénario du type « à 3 heures du matin, l'infirmière administre un traitement si besoin à un patient agité, sans poste fixe à proximité » dit davantage qu'une liste de fonctions et sert directement de cas de recette. Chaque exigence porte une priorité — obligatoire, importante, souhaitable —, une justification et une source : qui l'a exprimée, pour quel besoin, au titre de quelle règle. Les exigences recopiées du cahier des charges d'un établissement voisin, sans source locale, sont à écarter ou à requalifier.

Les exigences non fonctionnelles sont intégrées dès le début : disponibilité et plages critiques, temps de réponse (par exemple deux secondes au plus pour 95 % des transactions courantes, valeur à adapter), sécurité, traçabilité, accessibilité, interopérabilité (identité nationale de santé, profils d'échange), exploitabilité, réversibilité. L'analyse de conformité et de sécurité ne peut pas être un contrôle de dernière minute avant la mise en production ; les exigences de sécurité dans les projets et les achats sont développées au {{ch:domaines-connexes}}.

Une matrice de traçabilité relie chaque exigence aux scénarios de recette qui la vérifient et au résultat obtenu. Elle sert à trois moments : vérifier qu'aucune exigence obligatoire n'est orpheline de test, mesurer l'avancement réel de la recette et instruire les demandes de changement. Car le périmètre bouge : chaque demande d'évolution passe devant un comité de projet qui en évalue l'impact sur le calendrier, le coût et les risques, et décide de l'intégrer, de la reporter à une version ultérieure ou de la refuser.

### Recetter : prouver que le service est sûr

La recette vérifie les scénarios métier de bout en bout, l'intégrité des données, les droits d'accès, l'interopérabilité, les performances, l'exploitabilité (supervision, sauvegarde, restauration) et les modes dégradés. Elle se déroule sur un environnement représentatif de la production, distinct de l'environnement de formation, avec des jeux de données fictifs ou pseudonymisés. Utiliser une copie des données de production en recette expose des données de santé à des acteurs et à des environnements moins protégés ; si c'est inévitable, la copie bénéficie du même niveau de sécurité que la production, d'une durée de vie limitée et d'une décision tracée. Les tests de non-régression sont rejoués à chaque nouvelle version livrée par l'éditeur.

#### Recette d'identitovigilance

Une erreur d'identité dans un nouveau système se propage à toutes les applications alimentées par ses flux. La recette d'identitovigilance, conduite avec la cellule d'identitovigilance, couvre la création d'identité et l'appel au téléservice INSi, les statuts définis par le référentiel national (identité provisoire, récupérée, validée, qualifiée), la gestion des traits stricts (nom de naissance, prénoms de naissance, date et lieu de naissance, sexe) avec leurs particularités typographiques, les homonymes, les fusions et défusions de dossiers et leur propagation aux applications aval, l'impression des bracelets et étiquettes. Les situations fréquentes en santé mentale y ont leur place : patient sans pièce d'identité, personne sans domicile, majeur protégé, demande de confidentialité. Le détail des règles est présenté au {{ch:identite-admissions}}.

#### Recette de sécurité

La recette de sécurité vérifie que les profils d'habilitation correspondent à la matrice des droits validée par les métiers, que les accès d'urgence (bris de glace) sont motivés et tracés, que les traces enregistrent qui a consulté quoi, quand et pour quel patient, que les comptes par défaut ont été supprimés, que les flux sont chiffrés et que l'authentification respecte la politique de l'établissement. Elle inclut une restauration réelle sur une plateforme de recette. Le métier vérifie qu'il retrouve les dossiers synthétiques et leurs pièces jointes avec les droits attendus. Ces preuves alimentent le dossier d'homologation : l'autorité désignée décide d'accepter les risques résiduels ou de différer la mise en service.

| Domaine | Scénario de recette | Résultat attendu |
|---|---|---|
| Identité | Création avec appel INSi et contrôle de la pièce | Identité qualifiée, INS utilisable pour les échanges |
| Identité | Nom composé avec tiret, apostrophe et accent | Traits identiques dans toutes les applications aval |
| Identité | Fusion de deux dossiers, puis défusion | Documents et résultats correctement rattachés |
| Identité | Patient sans pièce d'identité | Identité non qualifiée, INS non utilisée |
| Sécurité | Infirmier ouvrant un dossier d'une autre unité | Refus, ou accès d'urgence motivé et tracé |
| Sécurité | Départ d'un agent enregistré dans l'annuaire | Compte désactivé dans le délai fixé |
| Sécurité | Consultation d'un dossier | Trace horodatée : auteur, action, patient |
| Exploitation | Restauration complète de la base | Service rétabli dans le délai visé |

> **ATTENTION** — Une recette réalisée par l'éditeur sur son propre jeu d'essai ne remplace pas la recette de l'établissement. Seuls les professionnels peuvent dire si un écran est utilisable à 3 heures du matin avec un patient agité, et seule la cellule d'identitovigilance peut juger qu'une fusion est correcte.

### Migrer, basculer, prévoir le retour

La migration est un chantier métier autant que technique. Il faut définir les données reprises et exclues, les correspondances entre nomenclatures, les transformations, le sort des données non migrées (archivage, application maintenue en consultation), la qualité attendue, les essais, le rapprochement et le traitement des écarts. Un mapping indique, pour chaque champ cible, sa source, sa signification, les conversions, les valeurs manquantes et le responsable qui valide la règle. Les documents et leurs métadonnées doivent rester associés à la bonne personne et au bon séjour.

#### Rapprocher les données migrées

Un plan de rapprochement compte d'abord les éléments attendus et reçus par catégorie, puis vérifie l'attribution et l'intégrité de chaque élément. Un total identique ne garantit rien : cent documents migrés peuvent en contenir deux échangés entre dossiers. Le contrôle suivant, volontairement simple, illustre cette double vérification sur des extraits des deux systèmes.

```python
from collections import Counter
from hashlib import sha256
from typing import NamedTuple


class Document(NamedTuple):
    ident: str  # identifiant stable du document dans le système source
    ipp: str  # patient de rattachement
    categorie: str
    contenu: str


def empreinte(texte: str) -> bytes:
    return sha256(texte.encode("utf-8")).digest()


def rapprocher(source: list[Document], cible: list[Document]) -> Counter[str]:
    """Compare les volumes par catégorie, puis chaque document migré."""
    ecarts = Counter(d.categorie for d in source)
    ecarts.subtract(d.categorie for d in cible)
    bilan = Counter(ecart_volume=sum(abs(n) for n in ecarts.values()))
    index = {d.ident: d for d in cible}
    for doc in source:
        migre = index.get(doc.ident)
        if migre is None:
            bilan["manquant"] += 1
        elif migre.ipp != doc.ipp:
            bilan["mal_attribue"] += 1
        elif empreinte(migre.contenu) != empreinte(doc.contenu):
            bilan["altere"] += 1
    return bilan


src = [
    Document("D1", "IPP-001", "compte-rendu", "CR de consultation"),
    Document("D2", "IPP-002", "compte-rendu", "CR d'hospitalisation"),
    Document("D3", "IPP-003", "ordonnance", "Ordonnance de sortie"),
]
migres = [src[0]._replace(ipp="IPP-002"), src[1]._replace(ipp="IPP-001"), src[2]]
print(dict(rapprocher(src, migres)))
```

Le résultat, `{'ecart_volume': 0, 'mal_attribue': 2}`, montre des volumes parfaitement conformes et deux documents attribués au mauvais patient. En situation réelle, le rapprochement automatique est complété par un échantillon métier vérifié par des professionnels, incluant les situations rares ou sensibles. Les répétitions de migration, au moins deux, mesurent la durée réelle, les erreurs, les actions manuelles et la faisabilité du retour.

#### Bascule et plan de retour arrière

La bascule précise la fenêtre, les responsables, les déclencheurs, les communications, la disponibilité des équipes, le gel éventuel des données, le mode de travail pendant l'interruption (papier, puis ressaisie de rattrapage), les contrôles après reprise et le mécanisme de retour. La décision se prend lors d'une réunion de passage ou de report (*go/no-go*) sur la base d'une liste de contrôle signée. Le plan de retour arrière fixe un point de non-retour, des critères de déclenchement objectifs et la manière de conserver et de réconcilier les actes saisis dans le nouveau système : un retour qui perd des administrations ou des prescriptions est pire que l'incident qu'il prétend corriger. Le calendrier évite les périodes à risque : congés d'été, changement semestriel des internes début mai et début novembre, et, aux Antilles, le cœur de la saison cyclonique.

| Stratégie | Avantage | Risque | Adaptée quand |
|---|---|---|---|
| Bascule unique | Pas de coexistence | Incident généralisé, support saturé | Petit périmètre très intégré |
| Par unités ou sites | Apprentissage progressif | Coexistence, interfaces temporaires | Cas le plus fréquent |
| Par fonctions | Complexité réduite par étape | Ressaisies entre modules | Modules peu couplés |
| En parallèle | Comparaison des résultats | Double saisie, divergences | Rarement soutenable en soins |

### Conduire le changement

L'adoption se construit : expliquer le problème que le projet résout, associer les équipes à la conception, adapter les procédures, former au rôle, fournir un soutien accessible, mesurer les irritants et répondre aux retours. Une analyse d'impact organisationnel identifie, pour chaque métier, ce qui change concrètement : qui saisit quoi, à quel moment, avec quel matériel, et ce qui disparaît. La prescription informatisée, par exemple, modifie le travail du médecin, mais aussi celui de l'infirmier qui ne retranscrit plus et du pharmacien qui valide à distance ; chacun perd et gagne quelque chose, et le projet doit le dire honnêtement.

Les modèles classiques d'acceptation des technologies retiennent deux déterminants principaux : l'utilité perçue et la facilité d'usage perçue. À l'hôpital, l'utilité perçue dépend de ce que l'outil apporte au soin ou au patient, pas de ce qu'il apporte à la direction ; la facilité d'usage se joue au nombre de clics, aux temps de réponse et au matériel disponible au bon endroit. La résistance est une information : elle signale souvent un défaut de conception, une charge sous-estimée ou une perte de sens. Les contournements persistants — impressions, cahiers parallèles, sessions partagées — se traitent comme des symptômes à analyser, pas comme des fautes à sanctionner.

Le réseau de référents, ou super-utilisateurs, est le levier le plus efficace : un ou deux par unité et par équipe de nuit, formés en avance, disposant de temps dédié et d'un canal direct vers l'équipe projet. La communication suit le projet de bout en bout : pourquoi, quand, ce qui change, où trouver de l'aide, puis ce qui a été corrigé grâce aux retours. En santé mentale, il faut penser aux équipes ambulatoires et mobiles, souvent moins équipées, aux personnels médico-sociaux et à la confidentialité des écrans en présence du patient.

### Former et accompagner au plus près du terrain

La formation se conçoit par rôle et par situation de travail, pas par module du logiciel. Elle utilise un environnement dédié peuplé de patients fictifs et des cas réalistes, y compris les situations dégradées. Elle intervient au plus près de la bascule, idéalement dans les deux à trois semaines qui précèdent, faute de quoi elle est oubliée. Les durées dépendent du périmètre ; à titre indicatif, quelques heures pour un module de soins et une demi-journée pour un prescripteur sont des ordres de grandeur fréquents. Une formation unique avant lancement ne suffit jamais : il faut un dispositif permanent pour les nouveaux arrivants, les remplaçants et intérimaires, les internes à chaque changement de semestre, les équipes de nuit et de week-end, complété par des fiches réflexes et de courts tutoriels.

L'accompagnement de proximité des premières semaines, parfois appelé *hypercare*, conditionne l'adoption davantage que la formation. Pendant deux à quatre semaines, des référents et des membres de l'équipe projet sont présents physiquement dans les unités, y compris la nuit pour les secteurs fonctionnant en continu ; un numéro d'assistance dédié traite les demandes en priorité ; un point quotidien trie les irritants et décide des corrections. L'intensité décroît ensuite selon des critères observés (volume d'appels, incidents) et non selon une date fixée d'avance. En territoire insulaire, la présence sur site d'experts de l'éditeur pendant la bascule se négocie dans le contrat : le décalage horaire avec la métropole, de cinq ou six heures, rend l'assistance à distance indisponible une partie de l'après-midi local.

> **ASTUCE** — Planifiez les sessions de formation des équipes de nuit sur leurs horaires, rémunérées comme du temps de travail, et non en journée « quand elles peuvent ». C'est presque toujours sur la nuit que se concentrent les contournements des premières semaines.

### Le réseau des référents, ambassadeurs du SI

La section consacrée à la conduite du changement a présenté les référents comme le levier le plus efficace de l'adoption. Leur rôle mérite d'être précisé, car un réseau mal conçu s'épuise en quelques mois. Un référent métier — on dit aussi super-utilisateur ou ambassadeur du SI — est un professionnel de l'unité, infirmier, secrétaire médicale, médecin ou préparateur en pharmacie, qui maîtrise l'outil un peu mieux que ses collègues et fait le lien entre l'équipe et le projet. Il n'est ni un informaticien de proximité ni un formateur à plein temps : sa légitimité vient de ce qu'il fait le même travail que ceux qu'il aide.

| Phase | Rôle du référent | Ce que le projet lui doit |
|---|---|---|
| Conception | Décrire le travail réel, participer aux ateliers et aux maquettes | Temps dégagé, retour sur la prise en compte de ses remarques |
| Recette | Dérouler les scénarios de son métier, y compris de nuit et en mode dégradé | Environnement de test, jeux de données fictifs réalistes |
| Formation | Coanimer les sessions, adapter les exemples à l'unité | Formation anticipée et approfondie, supports modifiables |
| Bascule | Premier niveau d'aide dans l'unité, remontée des irritants | Présence de l'équipe projet, canal prioritaire vers le support |
| Vie courante | Accueillir les nouveaux arrivants, relayer les évolutions, porter les demandes de l'unité | Réunion périodique du réseau, information sur les versions |

Le profil compte davantage que l'appétence technique : un référent écouté de ses pairs, présent sur les horaires de l'unité et capable de dire quand l'outil est en cause plutôt que l'utilisateur. Chaque unité en compte au moins un pour le jour et un pour la nuit et le week-end ; un référent unique part en congé au moment de la bascule. Son temps se négocie avec l'encadrement et figure au budget du projet : à titre indicatif, une à deux demi-journées par semaine pendant la conception et la recette, une présence renforcée pendant les semaines de bascule, puis quelques heures par mois. La reconnaissance n'est pas un détail : formation qualifiante, mention dans l'entretien professionnel, participation aux comités où se décident les évolutions. Le réseau survit au projet. Animé par la DSI ou par la cellule de maîtrise d'ouvrage, il se réunit régulièrement, partage ses astuces et dispose d'une voie directe pour signaler un irritant.

> **ATTENTION** — Un référent qui devient le support informatique officieux de son unité — mots de passe, imprimantes, comptes bloqués — s'épuise et finit par abandonner le rôle. Son périmètre est l'usage métier ; les pannes relèvent du centre de services, qui doit être joignable de jour comme de nuit.

### Ergonomie et fatigue numérique

La documentation pèse lourd dans la journée des soignants, et un dossier informatisé mal conçu l'alourdit encore. Aux États-Unis, Sinsky et ses collègues ont observé, dans quatre spécialités de médecine ambulatoire, près de deux heures de travail sur dossier et de tâches administratives pour chaque heure passée face au patient (2016). Dans une enquête nationale publiée en 2020, Melnick et ses collègues ont relevé une association entre une faible utilisabilité perçue du dossier, mesurée par l'échelle SUS (*System Usability Scale*), et l'épuisement professionnel. Cette association ne prouve pas que le DPI cause à lui seul le *burn-out*, et ces chiffres ne se transposent pas tels quels aux hôpitaux français (voir {{ch:references}}). Ils invitent à repérer les sources de fatigue numérique : saisies redondantes, écrans surchargés, alertes trop nombreuses, reconnexions répétées, documentation achevée après la fin du service. L'enjeu touche aussi la sécurité des soins : un professionnel saturé peut manquer une alerte importante.

#### Concevoir pour le travail réel

L'ergonomie des logiciels dispose de références solides. La norme ISO 9241-11 définit l'utilisabilité par l'efficacité, l'efficience et la satisfaction obtenues par des utilisateurs donnés, pour des tâches données, dans un contexte d'utilisation donné ; la norme ISO 9241-210 décrit la démarche de conception centrée sur l'humain ; pour les logiciels qui sont des dispositifs médicaux, la norme IEC 62366-1 encadre l'ingénierie de l'aptitude à l'utilisation. Leur message commun est simple : on ne juge pas l'ergonomie sur une démonstration, mais en observant de vrais utilisateurs accomplir leurs tâches les plus fréquentes, dans leurs conditions réelles, et en mesurant le temps, les erreurs et les hésitations. Quelques utilisateurs par profil suffisent à révéler les défauts majeurs, à condition de les tester de nuit, en situation d'interruption et sur le matériel de l'unité.

| Symptôme | Cause fréquente | Levier |
|---|---|---|
| Double saisie | Interface manquante, formulaire créé pour le pilotage | Saisie unique à la source, reprise automatique des données |
| Trop de clics pour une tâche fréquente | Paramétrage générique, non adapté au service | Favoris, protocoles et modèles par service |
| Alertes ignorées | Alertes nombreuses, peu spécifiques, non hiérarchisées | Réduire et hiérarchiser, suivre le taux de passage outre |
| Reconnexions répétées | Verrouillage court sans authentification rapide | Badge, changement rapide d'utilisateur (voir {{ch:iam}}) |
| Documentation après le service | Pas de matériel au lit du patient, temps de réponse lents | Postes mobiles, dictée, performance mesurée côté utilisateur |
| Copier-coller massif | Notes longues obligatoires | Synthèse structurée, mise en évidence des nouveautés |
| Boîte de résultats saturée | Chaque résultat adressé à tous | Règles de destinataire et d'accusé de lecture |

#### Mesurer la charge plutôt que la supposer

La fatigue numérique se mesure. Les journaux applicatifs donnent le temps passé dans le dossier par patient et par profil, la part de la documentation réalisée hors des heures de service et le taux de passage outre des alertes ; un chronométrage de cinq tâches de référence, répété à chaque montée de version, révèle les régressions ; le score SUS par profil, recueilli deux fois par an, suit la perception des utilisateurs. Ces mesures s'interprètent collectivement, jamais pour évaluer un individu, et leur finalité est annoncée aux équipes et aux instances (voir {{ch:traces-journalisation}}). Elles complètent la dimension « charge » du tableau de mesure présenté plus loin.

#### Gouverner l'ergonomie

Un registre des irritants, tenu avec les référents, donne à chaque défaut un propriétaire, une priorité et une version cible ; chaque lot d'évolutions réserve une part de sa capacité à leur correction. Les marchés exigent des preuves d'ergonomie — tests utilisateurs réalisés par l'éditeur, possibilités de paramétrage par service — et la démonstration scénarisée chronomètre les tâches fréquentes (voir {{ch:achats-exploitation}}). La médecine du travail et les instances représentatives du personnel, consultées selon les règles en vigueur lorsque l'introduction d'une technologie modifie les conditions de travail, sont associées au suivi. Les services destinés aux patients relèvent en outre des obligations d'accessibilité numérique des services publics, dont le référentiel général d'amélioration de l'accessibilité (RGAA) précise les critères, version en vigueur à vérifier.

**Scénario fictif.** Après une montée de version du DPI, la direction des soins du CHA constate une hausse des heures supplémentaires consacrées à la documentation en médecine. La mesure sur les journaux, annoncée aux équipes, et l'observation de deux postes de soins montrent que la traçabilité d'un pansement demande désormais quatorze clics répartis sur trois écrans, contre cinq auparavant, et qu'une alerte d'allergie s'affiche à chaque administration, même lorsque l'allergie ne concerne pas le produit. Le comité de portefeuille inscrit deux corrections au lot suivant : un favori « soins de plaie » paramétré avec les référents, et une règle d'alerte limitée aux produits concernés, validée par la pharmacie. Trois mois plus tard, le temps de documentation par patient a retrouvé son niveau antérieur et le taux de passage outre des alertes d'allergie, proche de la totalité, a nettement baissé.

### Mesurer l'usage et les résultats

La réussite ne se mesure pas au nombre de connexions. Il faut suivre le résultat métier promis dans la note de cadrage, comparé à la situation de référence, et les dimensions qui disent si le service est réellement adopté. Les journaux applicatifs fournissent beaucoup d'indicateurs à faible coût, à condition de respecter les règles d'usage des traces et d'informer les agents des finalités de ce suivi.

| Dimension | Exemple d'indicateur | Signal faible |
|---|---|---|
| Usage | Administrations tracées en temps réel | Écart entre jour et nuit |
| Qualité | Doublons créés, erreurs de rattachement | Hausse après une rotation d'équipe |
| Délais | Délai de signature des comptes rendus | Pics en fin de semaine |
| Charge | Temps de saisie par patient, sur échantillon | Heures supplémentaires de documentation |
| Contournements | Impressions, papier parallèle, sessions partagées | Volume d'impression en hausse |
| Satisfaction | Score d'utilisabilité, verbatim | Demandes de retour à l'ancien outil |

Le score d'utilisabilité peut s'appuyer sur un questionnaire standardisé et public comme le *System Usability Scale*, dix questions qui produisent un score de 0 à 100 comparable dans le temps. L'évaluation formelle intervient en général à trois mois puis à un an ; elle compare les résultats à la référence, liste les écarts, décide des évolutions, de la généralisation ou, plus rarement, de la sortie. La mise en œuvre des modes dégradés et leur entretien dans la durée relèvent du {{ch:pca-pra}}.

### Scénario fictif : la traçabilité des administrations

**Scénario fictif — Mangot-Vulcin.** Le projet décrit par la note de cadrage ci-dessus est conduit dans six unités d'hospitalisation. L'audit initial de soixante dossiers établit la référence : toutes les prescriptions sont retranscrites à la main sur un plan de soins papier, avec des écarts de retranscription dans plusieurs dossiers. La recette d'identitovigilance révèle que les identités provisoires créées pour des patients sans pièce d'identité ne sont pas transmises avec leur statut à l'application de pharmacie, qui les affiche comme qualifiées ; l'anomalie, classée bloquante, est corrigée par l'éditeur avant toute bascule. La recette de sécurité découvre qu'un profil « étudiant infirmier » donne accès aux patients de toutes les unités ; il est restreint à l'unité d'affectation. Le calendrier retient une unité pilote pendant trois semaines, puis deux unités par quinzaine, de mi-janvier à fin mars, pour éviter à la fois la saison cyclonique et le changement de semestre des internes. Le point de non-retour est fixé à soixante-douze heures après chaque bascule ; au-delà, un retour imposerait de retranscrire sur papier toutes les prescriptions actives. Aucun retour n'est nécessaire. À six semaines, la mesure montre 92 % d'administrations tracées en temps réel le jour, mais 61 % seulement la nuit. Plutôt que de rappeler la règle, l'équipe projet passe deux nuits dans les unités : dans un bâtiment, la couverture Wi-Fi des chambres est insuffisante et les infirmiers saisissent en fin de tournée depuis le poste de soins. Le renforcement du Wi-Fi porte le taux de nuit à 88 % en deux mois. L'évaluation à six mois confirme la suppression des retranscriptions et ouvre la discussion sur l'extension aux hôpitaux de jour.

### Erreurs fréquentes

- **Démarrer sans référence** — lancer le projet sans mesurer la situation initiale, puis ne rien pouvoir démontrer à l'évaluation.
- **Supposer le temps métier** — inscrire des référents au planning sans les remplacer ; ils abandonnent la recette dès la première tension sur l'effectif.
- **Confondre recette éditeur et recette établissement** — valider sur un jeu d'essai qui ignore les cas rares, les homonymes et les situations de nuit.
- **Migrer des volumes sans vérifier l'attribution** — se contenter de totaux identiques sans contrôler le rattachement de chaque document.
- **Un retour arrière théorique** — prévoir un retour qui n'a jamais été répété ou qui perd les actes saisis dans le nouveau système.
- **Former trop tôt et une seule fois** — oublier les nouveaux arrivants, les internes, les intérimaires et les équipes de nuit.
- **Ignorer la charge de documentation** — juger un outil sur sa conformité fonctionnelle sans mesurer le temps et les clics qu'il impose ; la fatigue numérique se paie en contournements, en erreurs et en départs.
- **Sanctionner les contournements** — traiter comme une indiscipline ce qui signale un défaut de conception ou de matériel.
- **Clore le projet à la mise en service** — démobiliser l'équipe avant l'évaluation et laisser l'exploitation hériter des réserves.

#### Liste de contrôle avant la décision de bascule

- [ ] Aucune réserve bloquante ouverte ; les réserves majeures ont un plan de correction daté.
- [ ] Les recettes d'identitovigilance et de sécurité sont signées, l'homologation est prononcée.
- [ ] Deux répétitions de migration ont respecté les seuils d'acceptation, rapprochement compris.
- [ ] Le plan de retour arrière fixe le point de non-retour et la réconciliation des actes saisis.
- [ ] Toutes les équipes, y compris de nuit, sont formées ; les référents sont identifiés par unité.
- [ ] Les tâches les plus fréquentes ont été chronométrées en recette par des utilisateurs réels, de jour comme de nuit.
- [ ] L'accompagnement de proximité est planifié, avec numéro dédié et point quotidien.
- [ ] Les modes dégradés sont connus des unités et le matériel de secours est en place.
- [ ] Les indicateurs d'usage et de résultat sont prêts, avec leur situation de référence.

### En résumé

- Un projet est terminé quand le service fonctionne durablement et produit le résultat promis, pas quand le logiciel est installé.
- La note de cadrage fixe des objectifs mesurables, une situation de référence, des rôles nommés, un temps métier financé et des critères d'arrêt.
- Les portes de décision exigent des preuves ; une recette technique n'autorise pas à elle seule un usage clinique.
- L'approche hybride, contractuelle en V et itérative pour le paramétrage, convient à la plupart des projets hospitaliers.
- Les exigences partent de situations de travail, incluent dès le départ les exigences non fonctionnelles et sont tracées jusqu'aux tests.
- La recette couvre explicitement l'identitovigilance et la sécurité, et débouche sur une homologation formelle.
- Une migration se contrôle en volumes et en attribution ; la bascule s'appuie sur un retour arrière répété et un calendrier évitant les périodes à risque.
- L'adoption repose sur les référents, la formation par rôle et l'accompagnement de proximité ; les contournements sont des informations à exploiter.
- Les référents, dotés de temps et reconnus, portent l'usage métier sans devenir le support informatique de leur unité ; l'ergonomie se conçoit, se mesure et se gouverne, car la fatigue numérique est un risque pour les équipes comme pour les patients.
- L'usage se mesure par des indicateurs de résultat, de qualité, de charge et de contournement, comparés à la référence.
