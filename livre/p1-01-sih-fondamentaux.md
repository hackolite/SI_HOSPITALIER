## Qu'est-ce qu'un système d'information hospitalier ?

On croit souvent savoir ce qu'est un système d'information hospitalier (SIH) : un dossier patient, des logiciels de gestion, des serveurs et une équipe informatique. Cette représentation est trop étroite pour décider : elle ignore le papier et l'oral, les référentiels qui donnent un sens aux données, les règles de partage, les tutelles qui attendent des comptes et les risques qui pèsent sur la disponibilité. Ce chapitre construit une définition opérationnelle du SIH : notions de donnée et de système, SI comme langage et comme point de vue, vision institutionnelle, grille de lecture en six vues plus une vue des risques, quatre résultats pour juger un service, spécificités hospitalières et ordres de grandeur.

### Donnée, information, système

#### De la donnée à la connaissance

Une donnée est une représentation élémentaire et codée d'un fait : une date, un code de diagnostic, une valeur numérique, un identifiant, une case cochée. Une information est une donnée située dans un contexte qui permet de l'interpréter et d'agir. Le nombre « 6,8 » ne signifie rien ; « kaliémie à 6,8 mmol/l » commence à signifier quelque chose ; « kaliémie à 6,8 mmol/l, prélevée à 2 h 10 chez tel patient, validée par le biologiste, contre 4,1 la veille » déclenche une décision. Entre la donnée et l'information se trouvent les métadonnées : l'unité, l'identité de la personne, la date et l'heure de l'événement (qui n'est pas celle de la saisie), l'auteur, le statut de validation, la version. La connaissance, enfin, est la capacité d'interpréter l'information et d'en tirer une action : règles cliniques, protocoles, expérience du professionnel.

Cette distinction n'a rien d'académique. Une grande partie des défaillances d'un SIH ne sont pas des pertes de données, mais des pertes de contexte. « Rendez-vous annulé » n'a pas le même sens selon que l'annulation vient du patient, du service, d'une erreur de saisie ou d'un rendez-vous remplacé par un autre ; un résultat provisoire affiché comme définitif, un compte rendu rattaché à une identité provisoire, une prescription dont on ne sait plus si elle a été administrée sont des données présentes et pourtant inutilisables, voire dangereuses. Concevoir un SIH, c'est d'abord décider quel contexte doit voyager avec chaque donnée.

#### La définition classique : acquérir, mémoriser, traiter, diffuser

La littérature de gestion définit classiquement un système d'information comme un ensemble organisé de ressources — personnes, données, procédures, matériels et logiciels — qui permet d'acquérir, de mémoriser, de traiter et de diffuser de l'information au service d'une organisation. Les quatre fonctions se retrouvent à chaque étape du travail hospitalier, et chacune a ses modes de défaillance propres.

| Fonction | Exemple hospitalier | Défaillance typique |
|---|---|---|
| Acquérir | Saisie de l'identité, scan d'un bracelet, résultat d'automate | Doublon, erreur de patient, saisie différée |
| Mémoriser | Dossier patient, base de résultats, archives d'imagerie | Perte, altération, conservation excessive |
| Traiter | Calcul de dose, alerte d'interaction, groupage PMSI | Règle fausse, référentiel périmé |
| Diffuser | Compte rendu au médecin traitant, flux vers le laboratoire | Mauvais destinataire, message rejeté en silence |

Le système d'information ne se confond pas avec le système informatique. Le second est la partie automatisée du premier : il en est aujourd'hui l'essentiel, mais pas la totalité. Le tableau des lits griffonné au poste de soins, le classeur des protocoles, l'appel au médecin de garde, les transmissions orales à la relève, le cahier de liaison d'un centre médico-psychologique font partie du SI. Les ignorer conduit à des projets qui « informatisent » un processus sans voir qu'ils suppriment une information dont quelqu'un avait besoin.

#### Un système socio-technique

Un SIH associe des professionnels, des patients, des règles, des logiciels, des équipements, des réseaux, des contrats et des modes de décision : c'est un système socio-technique, dont les propriétés naissent de l'interaction entre ces éléments. Un logiciel disponible ne rend aucun service si les professionnels n'ont pas été formés, si le Wi-Fi ne couvre pas la chambre ou si personne ne traite les messages rejetés. Améliorer un SIH exige donc souvent de revoir un processus, une responsabilité ou une formation, et pas seulement de changer d'outil.

> **NOTE** — Dans ce livre, « SIH » désigne le système d'information dans son ensemble, y compris ses composantes non informatisées. On parle de « système informatique » ou d'« applications » lorsqu'on vise la seule partie technique.

### Le SI, langage de l'organisation

Pour échanger de l'information, il faut parler la même langue. Le SI fournit à l'hôpital son vocabulaire commun à travers trois familles d'objets. Les référentiels de structure décrivent l'organisation elle-même : établissements, sites, pôles, services, unités fonctionnelles et médicales, lits, salles. Les nomenclatures codent les actes et les objets du soin : classification internationale des maladies (CIM-10) pour les diagnostics, classification commune des actes médicaux (CCAM), codes LOINC pour les examens de biologie, classification ATC pour les médicaments. Les répertoires identifient les acteurs : répertoire partagé des professionnels de santé (RPPS) pour les professionnels, fichier national des établissements sanitaires et sociaux (FINESS) pour les structures, identifiant national de santé (INS) pour les patients.

| Référentiel | Contenu | Source d'autorité usuelle | Risque s'il est mal tenu |
|---|---|---|---|
| Structure | Pôles, UF, lits, salles | Direction des finances, DIM | Activité imputée à la mauvaise unité |
| Identité patient | Traits d'identité, INS | Admissions, identitovigilance | Doublon, collision, erreur de soin |
| Professionnels | Nom, fonction, RPPS, affectation | RH, affaires médicales | Droits excessifs, comptes orphelins |
| Médicaments | Livret, présentations, codes | Pharmacie | Prescription d'un produit non disponible |
| Actes et examens | CCAM, catalogue d'examens | DIM, laboratoire, imagerie | Codage faux, demande non recevable |

Le vocabulaire est plus difficile à partager que les codes. « Séjour », « venue », « passage », « mouvement », « consultation » ou « file active » n'ont pas la même définition pour le service de soins, le département d'information médicale (DIM), la direction financière et l'éditeur du logiciel. Une hospitalisation de jour peut être comptée comme une venue par l'un, une journée par l'autre et un séjour par le troisième. Tant que ces différences ne sont pas explicitées, les tableaux de bord se contredisent et chacun soupçonne l'autre de se tromper.

Un logiciel impose son propre modèle de données, donc sa propre langue. Acheter un dossier patient, c'est aussi adopter sa manière de découper un séjour, de nommer un document ou de rattacher un acte à une unité. Ce n'est pas un problème si le choix est conscient et si les correspondances avec les autres langues de l'établissement sont documentées ; c'en est un si l'organisation découvre après coup que le produit ne sait pas représenter une activité qu'elle exerce, comme le suivi en équipe mobile ou l'activité de liaison. Chaque référentiel doit avoir un propriétaire, un historique et des dates de validité : une unité fermée dont le code est réutilisé sans historisation suffit à fausser des années d'indicateurs.

> **ASTUCE** — Tenez un dictionnaire des termes et des données partagé entre DIM, finances, soins et DSI : une ligne par terme, avec définition, source d'autorité, règle de calcul et propriétaire. Il coûte quelques jours de travail et évite des mois de querelles sur des chiffres.

### Le SI, point de vue sur l'organisation

Le SI ne se contente pas de refléter l'organisation : il en propose une lecture. Il rend visible ce qui est saisi, codé et horodaté, et laisse dans l'ombre tout le reste. Un acte codé, un séjour, une prescription, une facture existent pour la direction ; le temps passé à joindre une famille, à négocier une place avec un établissement médico-social, à rassurer un patient avant un entretien ou à rapprocher deux dossiers à la main n'existe pas, sauf si quelqu'un a décidé de le représenter. En santé mentale, où une part importante du travail est relationnelle et de coordination, cet angle mort est particulièrement large.

Ce point de vue a des effets concrets. Les indicateurs de pilotage ne mesurent que ce que le SI voit ; un service dont le travail est peu visible paraît moins productif, et les décisions d'allocation des ressources s'en ressentent. Les habilitations encodent un organigramme qui n'est pas toujours celui du travail réel : un infirmier qui intervient dans trois unités, un psychologue partagé entre deux centres, un interne de garde reçoivent des droits pensés pour une affectation unique. Les applications parallèles — tableurs, cahiers, messageries personnelles — sont souvent le symptôme de ce que le SI officiel ne permet pas de voir ou de faire : avant de les interdire, il faut comprendre quelle information elles portent.

Lire le SI comme un point de vue conduit à une discipline simple : devant chaque indicateur, chaque écran ou chaque cartographie, se demander ce qu'il ne montre pas. Le {{ch:parcours-travail-reel}} propose des méthodes d'observation pour faire apparaître ce travail invisible et décider, avec les équipes, ce qui mérite d'être représenté et ce qui doit rester hors du système.

> **ATTENTION** — Un indicateur qui ne voit qu'une partie du travail finit par orienter le travail vers ce qu'il voit. Avant de piloter un service sur un chiffre, vérifiez avec ses équipes ce que ce chiffre ignore.

### La vision institutionnelle du SI

Pour les tutelles, le SIH n'est pas seulement l'outil interne d'un établissement ; c'est un maillon d'un système de santé national, et ce regard extérieur structure une part croissante de ses exigences. Le SI est d'abord une source de données réglementaires. Les recueils d'activité — programme de médicalisation des systèmes d'information (PMSI) en médecine, chirurgie et obstétrique, recueil d'information médicalisé en psychiatrie (RIM-P), recueils propres aux soins médicaux et de réadaptation et à l'hospitalisation à domicile — alimentent le financement et la planification ; la statistique annuelle des établissements, les indicateurs de qualité et de sécurité des soins et de nombreuses enquêtes ponctuelles s'y ajoutent. Ces obligations imposent des délais, des formats et des contrôles qui pèsent sur la structure des données.

Le SI est ensuite un vecteur des politiques publiques. Les programmes nationaux successifs, décrits au {{ch:histoire-informatique-securite}}, ont fixé des prérequis, des domaines prioritaires et des cibles d'usage, souvent assortis de financements conditionnés. Il est aussi un élément d'un système d'information national : identité nationale de santé, dossier médical partagé et Mon espace santé, messagerie sécurisée de santé, authentification des professionnels, répertoire opérationnel des ressources, cadre d'interopérabilité des SI de santé (CI-SIS). Il est enfin un objet de contrôle : certification par la Haute Autorité de santé, certification des comptes, contrôles de la CNIL, obligations de signalement des incidents de sécurité, régime des opérateurs de services essentiels.

| Attente institutionnelle | Exemples | Conséquence pour le SIH |
|---|---|---|
| Rendre compte de l'activité | PMSI, RIM-P, statistique annuelle | Codage exhaustif, délais, contrôles de cohérence |
| Appliquer les politiques | Programmes à financement conditionné | Indicateurs d'usage à produire et à prouver |
| S'insérer dans le national | INS, DMP, MSSanté, CI-SIS | Interfaces normalisées, référentiels communs |
| Être contrôlé | HAS, comptes, CNIL, ARS | Traçabilité, preuves, documentation à jour |
| Se protéger collectivement | Signalement, statut d'OSE | Détection, déclaration, exercices de crise |

Cette vision institutionnelle est légitime, mais elle n'épuise pas le sujet. Un SIH conçu uniquement pour satisfaire ses obligations de recueil et ses indicateurs de programme peut être conforme et pourtant inutilisable au poste de soins. L'art de la stratégie numérique hospitalière consiste à faire coïncider autant que possible ce que demandent les tutelles et ce dont ont besoin les équipes, et à traiter explicitement les écarts lorsqu'ils existent. Le {{ch:hopital-acteurs}} présente plus en détail les tutelles et agences concernées, et le {{ch:interoperabilite}} les services nationaux.

### Six vues pour décrire un SIH, et une septième pour les risques

Aucun schéma unique ne permet de décrire un SIH. Une cartographie utile se lit à travers plusieurs vues complémentaires, chacune répondant à une question différente et produisant un livrable distinct. La grille proposée ici en compte six, auxquelles s'ajoute une vue transverse consacrée aux risques.

| Vue | Ce qu'elle décrit | Question type | Livrable |
|---|---|---|---|
| Missions et parcours | Services rendus, étapes vécues | Comment passe-t-on de l'évaluation au suivi ? | Carte de parcours |
| Organisation | Équipes, rôles, sites, partenaires | Qui est responsable, qui prend le relais ? | Organigramme fonctionnel, RACI |
| Processus | Activités, décisions, exceptions | Que fait-on si l'identité est incertaine ? | Logigrammes, procédures |
| Information | Données, documents, référentiels | Quelle source fait foi ? | Dictionnaire, modèle de données |
| Applications et échanges | Fonctions logicielles et flux | Qui envoie, qui reçoit, qui voit l'échec ? | Cartographie applicative et des flux |
| Technologie et services | Réseau, postes, hébergement, contrats | Qu'est-ce qui empêche la reprise ? | Schéma d'infrastructure, dépendances |

La vue des parcours dit pour quoi le SI existe et sert de point de départ. Les vues de l'organisation et des processus révèlent les frontières où l'information se perd et les exceptions, qui consomment l'essentiel de l'énergie des équipes. La vue de l'information désigne les sources d'autorité, celle des applications montre comment on détecte un échec d'échange, et celle de la technologie met au jour les dépendances cachées : électricité, climatisation, annuaire, résolution de noms, horloge.

La septième vue traverse les six autres. Elle examine pour chaque élément les besoins de disponibilité, d'intégrité, de confidentialité et de preuve, les menaces et les contrôles en place, le risque résiduel et son propriétaire, la capacité de reprise. Ce n'est pas une vue à part réservée au RSSI : un parcours a des risques, un processus a des points de contrôle, un flux a des modes d'échec. Le {{ch:dicp-risque}} en donne le vocabulaire précis.

L'intérêt de la grille tient à la cohérence entre les vues. Ouvrir une équipe mobile modifie le parcours, l'organisation (une nouvelle équipe, de nouveaux horaires), les processus (visites à domicile, comptes rendus différés), l'information (données collectées hors les murs), les applications (accès mobile au dossier) et la technologie (ordinateurs portables, couverture 4G, VPN) ; elle crée aussi des risques nouveaux, comme la perte d'un terminal ou la consultation d'un dossier dans un lieu public. Un projet qui ne traite qu'une vue laisse les autres s'ajuster d'elles-mêmes, généralement par des contournements. Le {{ch:cartographie-processus}} et le {{ch:architecture-technique-osi}} outillent respectivement les vues fonctionnelles et techniques.

### Quatre résultats : utile, utilisable, maîtrisé, résilient

Un service numérique se juge sur ce qu'il produit, non sur sa présence. Quatre questions suffisent à en évaluer l'essentiel, et chacune appelle une preuve plutôt qu'une opinion.

| Résultat | Question | Preuve attendue | Signal d'alerte |
|---|---|---|---|
| Utile | Résout-il un problème du parcours ? | Problème décrit, mesure avant-après | « On l'a acheté parce qu'il fallait » |
| Utilisable | S'insère-t-il dans le travail réel ? | Tests en situation, taux d'usage | Contournements, ressaisies, papier |
| Maîtrisé | Données, droits, coûts, fournisseurs connus ? | Fiche service, propriétaire, revue des droits | Personne ne sait qui décide |
| Résilient | L'activité continue-t-elle en cas de panne ? | Mode dégradé et restauration testés | Procédure jamais exercée |

Le bénéfice d'un service utile n'est pas nécessairement financier — information retrouvée plus vite, double saisie supprimée, erreur d'identité évitée — mais il doit être vérifiable : on distingue le bénéfice attendu, la mesure observée et l'hypothèse qui relie les deux. L'utilisabilité se prouve par un essai en situation réelle, de nuit, en mobilité, sur poste partagé, jamais par une démonstration. La maîtrise suppose un propriétaire métier, des données localisées, des habilitations revues, un coût complet et un contrat réversible. La résilience exige un mode dégradé exercé, des restaurations testées et une ressaisie organisée des actes réalisés pendant la coupure. Les deux premiers résultats concernent la valeur, les deux derniers la confiance : un service qui excelle sur les uns et échoue sur les autres n'est pas un bon service.

### Ce qui distingue un SIH du SI d'une entreprise

Les méthodes de l'informatique d'entreprise s'appliquent à l'hôpital, mais plusieurs caractéristiques en modifient profondément l'usage. La première est la continuité : l'hôpital fonctionne sans interruption, et il n'existe pas de fenêtre de maintenance naturelle. Une intervention programmée un dimanche à 3 heures touche encore les urgences, la réanimation, la maternité et les unités d'hospitalisation psychiatrique. La deuxième est l'enjeu vital : une erreur d'intégrité ou une indisponibilité peut nuire directement à une personne, ce qui place la sécurité du patient au sommet de la hiérarchie des besoins.

La troisième est le secret. Les données de santé sont une catégorie particulière de données au sens du RGPD et sont couvertes par le secret professionnel ; l'accès à un dossier se justifie par la participation à la prise en charge, non par la position hiérarchique. La quatrième est la multiplicité des métiers : médecins, internes, infirmiers, aides-soignants, pharmaciens, biologistes, manipulateurs en électroradiologie, psychologues, assistants sociaux, secrétaires médicales, agents administratifs, techniciens et ingénieurs ont chacun leurs outils, leurs vocabulaires et leurs rythmes. Le renouvellement est permanent — internes chaque semestre, intérimaires, étudiants en stage — et les postes de travail sont souvent partagés.

La cinquième est le financement public. Un établissement public de santé arbitre ses dépenses dans un état prévisionnel contraint, achète selon les règles de la commande publique et dépend pour ses investissements numériques de programmes nationaux ponctuels. La part du budget d'exploitation consacrée au SI y est couramment estimée autour de 1,5 à 2 %, sensiblement moins que dans d'autres pays et que dans de nombreux secteurs d'activité comparables par leur dépendance au numérique.

| Dimension | Entreprise de services typique | Établissement de santé |
|---|---|---|
| Continuité | Heures ouvrées, maintenance la nuit | 24 h sur 24, 365 jours par an |
| Conséquence d'une erreur | Perte financière, image | Atteinte à la santé d'une personne |
| Confidentialité | Secret des affaires | Secret médical, données sensibles |
| Utilisateurs | Population stable, poste attitré | Rotation forte, postes partagés |
| Applications | Quelques progiciels intégrés | Nombreuses applications spécialisées |
| Financement | Retour sur investissement | Budget public contraint, aides ciblées |
| Régulation | Sectorielle variable | Dense : santé, données, sécurité, archives |

À ces différences s'ajoute la présence croissante du patient comme acteur du SI : il consulte ses documents, reçoit des messages, prend rendez-vous en ligne, exerce ses droits d'accès et peut demander qui a consulté son dossier. Le SIH doit donc être conçu pour un public qui n'est pas formé et qui n'appartient pas à l'organisation.

### Ordres de grandeur : applications, utilisateurs et flux

Pour mesurer l'ampleur de l'objet, il est utile de disposer d'ordres de grandeur. Ceux qui suivent sont des valeurs plausibles pour les deux établissements fictifs de ce livre : le CHA, établissement de court séjour de 650 lits, et un établissement public de santé mentale réparti sur une vingtaine de sites. Ils varient fortement selon ce que l'on compte — progiciels seulement, ou aussi logiciels embarqués dans les équipements biomédicaux, outils bureautiques métier et tableurs critiques — et ne remplacent pas un inventaire.

| Indicateur | CHA (fictif) | Santé mentale (fictif) | Remarque |
|---|---|---|---|
| Applications recensées | 150 à 250 | 50 à 100 | Selon le périmètre compté |
| Comptes utilisateurs actifs | 4 000 à 5 500 | 1 200 à 2 000 | Dont étudiants, intérimaires |
| Postes de travail | 2 000 à 3 000 | 700 à 1 200 | Dont postes partagés |
| Interfaces actives | 150 à 300 | 30 à 80 | Hors échanges manuels |
| Messages applicatifs par jour | 20 000 à 50 000 | 2 000 à 6 000 | Admissions, résultats, documents |
| Stockage | Plusieurs centaines de To | Quelques dizaines de To | Imagerie dominante au CHA |

Le nombre d'applications a une conséquence directe sur la complexité des échanges. Entre n applications, le nombre de liaisons bilatérales possibles est $n(n-1)/2$ : il croît comme le carré du nombre d'applications, alors qu'un moteur d'intégration ramène le nombre de connexions à n. Le nombre de messages, lui, dépend des événements métier et du nombre de destinataires de chacun : une admission diffusée à une douzaine d'applications abonnées pèse davantage qu'un résultat envoyé à deux. Le calcul suivant, à reprendre avec des mesures locales, illustre ces deux effets.

```python
from math import comb


def liaisons_point_a_point(applications: int) -> int:
    """Nombre maximal de liaisons bilatérales entre applications."""
    return comb(applications, 2)


def messages_par_jour(evenements: dict[str, int], abonnes: dict[str, int]) -> int:
    """Événements quotidiens multipliés par le nombre de destinataires."""
    return sum(n * abonnes.get(flux, 1) for flux, n in evenements.items())


# Hypothèses fictives pour le CHA (650 lits), à remplacer par des mesures locales
evenements = {"ADT": 1_400, "commandes": 2_500, "resultats": 6_000, "documents": 900}
abonnes = {"ADT": 12, "commandes": 1, "resultats": 2, "documents": 2}

for n in (20, 60, 150):
    print(f"{n:>3} applications : {liaisons_point_a_point(n):>6} liaisons possibles")
total = messages_par_jour(evenements, abonnes)
print(f"Messages estimés par jour : {total:,}".replace(",", " "))
```

```text
 20 applications :    190 liaisons possibles
 60 applications :   1770 liaisons possibles
150 applications :  11175 liaisons possibles
Messages estimés par jour : 33 100
```

Les messages d'admission, de sortie et de mouvement (ADT, pour *admission, discharge, transfer*) représentent ici la moitié du volume, alors qu'ils ne correspondent qu'à une fraction des événements : c'est leur diffusion à de nombreux abonnés qui les rend massifs. Une panne du moteur d'intégration pendant une heure laisse donc en attente plus d'un millier de messages, qu'il faudra rejouer dans l'ordre. Ces chiffres expliquent pourquoi la supervision des flux et l'identité des patients occupent une place centrale dans ce livre ({{ch:interoperabilite}}).

### Scénario fictif : un compte rendu introuvable

**Scénario fictif — Mangot-Vulcin.** Un psychiatre de centre médico-psychologique prépare la première consultation d'un patient sorti d'hospitalisation dix jours plus tôt. Le rendez-vous figure bien dans l'agenda, mais le compte rendu d'hospitalisation est introuvable dans le dossier qu'il consulte. Le réflexe de l'équipe est de demander « un nouvel écran » qui afficherait les documents de l'hospitalisation. Avant de l'accorder, le chef de projet propose d'analyser la situation avec la grille des six vues, sur un échantillon de quarante sorties récentes.

L'analyse fait apparaître plusieurs causes, qui relèvent de vues différentes. Dans la vue des processus, le compte rendu n'est considéré comme finalisé qu'après signature du médecin de l'unité, et le délai médian de signature atteint neuf jours. Dans la vue de l'information, trois patients de l'échantillon ont été admis sous une identité provisoire jamais rapprochée de leur identité qualifiée : leurs documents existent, mais sous un autre dossier. Dans la vue des applications, le flux qui transmet les documents validés vers le module ambulatoire rejette les messages dont l'unité émettrice a changé de code, sans alerte et sans propriétaire chargé de surveiller les rejets. Dans la vue de l'organisation, deux psychologues partagés entre sites n'ont pas les droits sur le centre qui les accueille. Dans la vue des risques, enfin, une secrétaire a pris l'habitude d'envoyer les comptes rendus urgents par messagerie non sécurisée, ce qui constitue un risque de confidentialité.

Au total, sur quarante sorties, neuf comptes rendus n'étaient pas disponibles au centre médico-psychologique au septième jour, pour quatre raisons distinctes, dont aucune ne se corrigeait par un nouvel écran. Le plan d'action retenu porte sur un délai cible de validation suivi chaque semaine, une procédure de rapprochement des identités provisoires confiée à la cellule d'identitovigilance, la mise à jour de la table de correspondance des unités et la désignation d'un responsable des rejets de flux, la revue des habilitations des professionnels multisites et l'ouverture d'une messagerie sécurisée de santé pour les envois urgents. La bonne question n'était pas « quel écran ajouter ? », mais « quelle information est nécessaire à quel professionnel, à quelle étape, sous quelle responsabilité, et comment détecte-t-on un échec ? ».

### Erreurs fréquentes

Les erreurs suivantes reviennent dans la plupart des établissements, quelle que soit leur taille. Elles ont en commun de réduire le SIH à l'une de ses composantes.

- **Confondre SI et informatique** — On informatise un processus sans voir l'information que portaient le papier ou l'oral, et l'on découvre après la mise en service qu'un tableau blanc ou un appel téléphonique assurait une coordination essentielle.
- **Compter les applications plutôt que les services rendus** — Un inventaire de deux cents logiciels ne dit rien de la qualité du service ; trois services bien maîtrisés valent mieux que dix mal connus.
- **Prendre la disponibilité technique pour la qualité** — Un serveur disponible à 99,9 % peut porter une application inutilisable aux urgences ou un flux qui rejette des messages sans alerte.
- **Laisser l'outil imposer la langue** — Adopter sans examen le modèle de données d'un progiciel conduit à des activités non représentables et à des indicateurs contradictoires.
- **Piloter uniquement ce que le SI voit** — Les activités peu codées, fréquentes en santé mentale, disparaissent des arbitrages.
- **Isoler la vue des risques** — Confier les risques au seul RSSI, sans propriétaire métier, revient à les laisser sans décision.
- **Ignorer les outils de l'ombre** — Les tableurs et cahiers parallèles sont des symptômes ; les interdire sans comprendre leur usage déplace le problème.

La liste de contrôle suivante permet de vérifier, en une demi-journée de travail avec les bonnes personnes, qu'un service ou un parcours est décrit de manière suffisante pour décider.

- [ ] Le parcours ou le service est décrit de bout en bout, exceptions comprises.
- [ ] Chaque étape a un responsable nommé et un moyen de détecter son échec.
- [ ] Les termes clés ont une définition partagée et une source d'autorité.
- [ ] Les référentiels utilisés ont un propriétaire, un historique et des dates de validité.
- [ ] Les applications et flux impliqués sont recensés, avec leur propriétaire.
- [ ] Les dépendances techniques sont identifiées, y compris annuaire, réseau et énergie.
- [ ] Les besoins de disponibilité, d'intégrité, de confidentialité et de preuve sont évalués.
- [ ] Un mode dégradé existe et a été exercé au moins une fois.
- [ ] Les obligations de recueil et de signalement concernées sont identifiées.
- [ ] Ce qui est connu, supposé et à vérifier est explicitement distingué.

### En résumé

- Une donnée devient information par son contexte : identité, horodatage, auteur, statut, version. Beaucoup de défaillances sont des pertes de contexte plutôt que des pertes de données.
- Un SI acquiert, mémorise, traite et diffuse l'information ; il inclut le papier et l'oral, et ne se confond pas avec le système informatique.
- Le SI est le langage de l'organisation : référentiels, nomenclatures et vocabulaire doivent avoir un propriétaire, un historique et des définitions partagées.
- Le SI est aussi un point de vue : il rend visible ce qui est codé et masque le travail de coordination, d'où la question systématique « que ne montre pas cet indicateur ? ».
- Les tutelles voient le SIH comme une source de données, un vecteur de politiques, un maillon national et un objet de contrôle ; ces attentes doivent être conciliées avec les besoins du terrain.
- Six vues — parcours, organisation, processus, information, applications, technologie — et une vue transverse des risques permettent de décrire un SIH sans en oublier de dimension.
- Un service numérique se juge sur quatre résultats prouvés : utile, utilisable, maîtrisé, résilient.
- Continuité permanente, enjeu vital, secret, multiplicité des métiers et financement public distinguent le SIH du SI d'une entreprise.
- Avec plus d'une centaine d'applications et des dizaines de milliers de messages par jour dans un établissement de court séjour, la complexité croît plus vite que le nombre d'applications : elle se gouverne.
