## Architecture technique et modèle OSI

L'architecture technique décrit les moyens qui rendent les applications accessibles, échangent leurs données et résistent aux pannes. Pour la comprendre, il faut suivre un service de bout en bout : terminal, réseau local, services d'identité, serveurs, stockage, sauvegarde et liaisons externes. Le modèle OSI fournit un vocabulaire commun pour diagnostiquer les dépendances ; il ne remplace ni les schémas détaillés ni l'observation du réseau réel.

### Décrire le service plutôt que le seul serveur

Une application peut dépendre d'un poste, d'un réseau d'accès, d'un service de noms, d'une authentification, d'un serveur applicatif, d'une base de données, d'un stockage, d'une sauvegarde et d'un prestataire. La panne d'un seul de ces éléments peut rendre le service inutilisable même si le serveur principal répond. Pour chaque service critique, représenter les composants, leurs emplacements, leurs propriétaires, leurs dépendances, leurs redondances et leurs points uniques de défaillance.

| Couche de service | Exemples hospitaliers | Question de vérification |
|---|---|---|
| Poste et périphériques | Poste de soins, lecteur de badge, imprimante d'étiquettes | Peut-on accéder au service depuis le lieu de travail ? |
| Réseau d'accès | Commutateurs, Wi-Fi, câblage, alimentation | Les chemins sont-ils réellement indépendants ? |
| Services communs | DNS, DHCP, annuaire, synchronisation horaire | Une panne centrale bloque-t-elle plusieurs applications ? |
| Application et intégration | DPI, moteur d'échange, API, interface laboratoire | Les files d'attente et rejets sont-ils supervisés ? |
| Données et stockage | Base, fichiers, images, archives | Quelle est la cohérence entre copie et application ? |
| Hébergement et exploitation | Salle, cloud, fournisseur, supervision | Qui intervient, avec quel délai et quel accès ? |
| Continuité | Sauvegarde, site de reprise, procédures métier | Une restauration complète a-t-elle été testée ? |

Une redondance n'est réelle que si elle évite une cause commune : deux liaisons dans le même fourreau, deux équipements alimentés par le même circuit ou deux sauvegardes accessibles avec les mêmes identifiants ne constituent pas des secours indépendants.

### Le modèle OSI comme grille de diagnostic

Le modèle d'interconnexion des systèmes ouverts (OSI) décompose la communication en sept couches. Les implémentations réelles combinent parfois ces fonctions autrement ; l'intérêt du modèle est de localiser une question et de communiquer clairement entre équipes.

| Couche | Fonction | Exemple de question |
|---|---|---|
| 7 — Application | Service et format applicatif | L'application accepte-t-elle la requête ? |
| 6 — Présentation | Représentation et encodage | Les deux systèmes interprètent-ils les données de la même façon ? |
| 5 — Session | Établissement et maintien de session | La session expire-t-elle ou se réauthentifie-t-elle correctement ? |
| 4 — Transport | Communication de bout en bout | Le service écoute-t-il et le transport est-il autorisé ? |
| 3 — Réseau | Adressage et acheminement | L'adresse est-elle routable entre les segments ? |
| 2 — Liaison | Livraison sur le réseau local | Le port, le VLAN et l'adresse physique sont-ils cohérents ? |
| 1 — Physique | Support, signal et énergie | Le câble, le point d'accès et l'alimentation fonctionnent-ils ? |

**Exemple pédagogique.** Un poste ouvre le dossier mais les images ne s'affichent pas. Le diagnostic commence par confirmer le périmètre : un utilisateur, un site ou tous les sites ; une application ou plusieurs. Il vérifie ensuite l'accès au poste et au réseau, la résolution de noms, l'authentification, la connexion au service d'images, la disponibilité du stockage et les journaux applicatifs. On évite de conclure « c'est le réseau » avant d'avoir établi à quelle étape la chaîne échoue.

### Réseau hospitalier : segmenter sans rompre les soins

Un réseau hospitalier relie les utilisateurs, les services numériques, les dispositifs médicaux, la téléphonie, les équipements du bâtiment, les accès invités et les prestataires. Ces usages n'ont ni les mêmes contraintes ni le même niveau de confiance. La segmentation sépare les zones et limite les communications aux flux nécessaires ; elle doit être conçue avec les fabricants, le biomédical, les services techniques et les métiers afin de préserver les fonctions cliniques.

Les zones typiques comprennent les postes bureautiques, les serveurs, les équipements biomédicaux, l'administration technique, les invités et les accès de maintenance. Les règles de filtrage sont documentées avec propriétaire, justification, durée et revue. Les accès distants passent par un mécanisme contrôlé, nominatif, limité dans le temps et journalisé. Les exceptions sont approuvées et réexaminées plutôt que laissées permanentes.

La cartographie des flux commence par les communications observées et les spécifications applicatives ; les nouvelles règles sont testées en pilote, avec procédure de retour arrière. Une politique trop permissive entretient les déplacements latéraux ; une politique trop stricte peut interrompre des soins ou rendre invisibles des alarmes. La sécurité réseau est approfondie au chapitre dédié.

### Disponibilité, capacité et exploitation

Les engagements de disponibilité se définissent par service et par parcours, pas par équipement isolé. Un taux global de disponibilité peut masquer une panne de plusieurs heures dans une unité ou un service inutilisable malgré des serveurs « verts ». Les indicateurs incluent la disponibilité perçue, le délai de détection, le délai de rétablissement, les incidents récurrents et les résultats des tests.

Les fenêtres de maintenance sont coordonnées avec les activités et les fournisseurs. Les changements suivent une procédure qui précise l'impact, les approbations, les tests, le plan de retour arrière et la communication. Les configurations de référence et les schémas sont versionnés ; les comptes d'administration et les outils de supervision sont protégés comme des composants critiques.

**Scénario fictif — liaison inter-sites interrompue.** Un établissement d'un territoire insulaire perd sa liaison principale avec un service hébergé hors site. Les équipes vérifient si une route de secours existe, si elle utilise un autre opérateur et un autre chemin physique, si l'authentification locale fonctionne et si les applications disposent d'un mode de fonctionnement limité. Le plan est exercé avec les utilisateurs concernés ; une deuxième liaison jamais testée n'est pas considérée comme une capacité de reprise.

### À retenir / à faire

- Cartographier la chaîne complète d'un service critique et ses dépendances.
- Utiliser OSI pour localiser un incident, sans présumer que toute panne est réseau.
- Segmenter les zones selon les usages et valider les flux avec les fabricants et les métiers.
- Tester la diversité réelle des secours, les procédures de changement et les restaurations.

**En résumé.** L'architecture technique est la chaîne qui relie l'utilisateur au service et au rétablissement. La comprendre couche par couche aide à réduire les causes communes, à diagnostiquer plus vite et à protéger la continuité des soins.
