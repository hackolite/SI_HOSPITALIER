## Sauvegarder et restaurer

La sauvegarde est le plus ancien des dispositifs de sécurité et le plus mal compris. Tout le monde en a une ; peu d'établissements savent dire en combien de temps elle remettrait en service le dossier patient, ni si elle aurait survécu à l'attaque qui a détruit la production. Ce chapitre la traite comme une capacité de restauration, qui ne vaut que par les preuves qu'on en a : menace, règle 3-2-1-1-0, projet de refonte, sauvegarde des applications, tests et priorités de restauration, coûts et externalisation, avec un script de contrôle d'intégrité par empreintes SHA-256.

### Pourquoi les sauvegardes sont devenues la cible

Pendant des décennies, la sauvegarde a protégé contre des accidents : panne de disque, suppression par erreur, mise à jour ratée. Les copies étaient en ligne, pilotées depuis une console intégrée au domaine et administrées avec les mêmes comptes que le reste du système. Les groupes qui conduisent des attaques par rançongiciel ont renversé ce modèle : obtenir des droits d'administration sur l'annuaire, repérer l'infrastructure de sauvegarde, supprimer catalogue, points de restauration et instantanés, chiffrer les dépôts accessibles, et seulement ensuite chiffrer la production. Une sauvegarde que l'attaquant peut atteindre n'est qu'un serveur de plus à chiffrer. Les établissements touchés depuis 2021 ont mesuré l'écart entre une reprise en quelques jours à partir de copies intactes et une reconstruction de plusieurs semaines.

Le cadre juridique en fait une obligation de moyens explicite. L'article 32 du RGPD range parmi les mesures appropriées la capacité de rétablir la disponibilité des données à caractère personnel et l'accès à celles-ci dans des délais appropriés en cas d'incident physique ou technique, ainsi qu'une procédure pour tester régulièrement l'efficacité des mesures. La sauvegarde externalisée de données de santé figure parmi les activités soumises à la certification HDS. Le programme CaRE a fait de la capacité de restauration l'un de ses axes prioritaires ; ses modalités de financement sont à vérifier dans les instructions en vigueur.

Quatre mécanismes sont régulièrement confondus, alors qu'ils ne protègent pas contre les mêmes événements.

| Mécanisme | Finalité | Protège contre | Ne protège pas contre |
|---|---|---|---|
| Sauvegarde | Revenir à un état antérieur | Erreur, corruption, rançongiciel | Un attaquant qui peut l'atteindre |
| Réplication | Basculer sans perte | Perte d'une salle ou d'une baie | Suppression, chiffrement, corruption propagés |
| Instantané | Retour arrière rapide local | Mise à jour ratée, erreur récente | Perte de la baie qui le porte |
| Archivage | Conserver et prouver dans la durée | Obsolescence, contestation | Interruption de service |

La réplication relève du plan de continuité ({{ch:pca-pra}}), l'archivage de sa propre discipline ({{ch:archivage}}). Ce chapitre traite de la copie indépendante, versionnée et restaurable.

### Délimiter le périmètre et les responsabilités

Le périmètre se déduit des services et de leurs classes de continuité, pas de la liste des serveurs. Pour chaque service, la cartographie fournit les composants à protéger, le RPO, qui fixe la fréquence, et le RTO, qui fixe la technologie de restauration. Le premier inventaire révèle presque toujours des oubliés : le partage où la stérilisation exporte ses enregistrements, la base locale d'un automate, les configurations des pare-feu, une application SaaS dont personne n'a vérifié la sauvegarde.

La rétention se fixe par classe de données, par exemple des points quotidiens conservés quelques semaines, hebdomadaires sur quelques mois, mensuels sur un an. Vers le bas, elle doit couvrir le temps de présence d'un attaquant avant qu'il ne se révèle, sans quoi tous les points disponibles sont contaminés. Vers le haut, les sauvegardes contiennent des données personnelles : leur durée se justifie, et l'effacement s'y opère en pratique par expiration du cycle, ce qui doit être documenté. La sauvegarde n'est pas un archivage : conserver dix ans de bandes pour répondre à une obligation de conservation du dossier médical est une erreur coûteuse, car on ne saura ni les relire ni y retrouver un dossier.

| Activité | Propriétaire métier | Exploitation DSI | RSSI | Prestataire |
|---|---|---|---|---|
| Définir RPO, rétention et périmètre | A | R | C | I |
| Configurer et superviser les travaux | I | A, R | I | C |
| Protéger l'infrastructure et les clés | I | R | A | C |
| Tester les restaurations | C | A, R | C | R |
| Valider fonctionnellement un service restauré | A, R | C | I | I |
| Revoir la politique chaque année | C | R | A | I |

Le propriétaire métier valide la restauration de son service : seul un utilisateur sait reconnaître qu'un dossier restauré est complet et cohérent.

### La règle 3-2-1-1-0 et l'immuabilité

#### Lire la règle chiffre par chiffre

La règle historique 3-2-1 a été complétée pour tenir compte des attaques. Chaque chiffre répond à un mode de défaillance différent.

| Chiffre | Exigence | Défaillance couverte | Exemple fictif au CHA |
|---|---|---|---|
| 3 | Trois exemplaires des données, production comprise | Perte simultanée de deux copies | Production, dépôt disque, copie externe |
| 2 | Deux supports ou technologies distincts | Défaut d'une technologie | Disque et bande |
| 1 | Une copie hors du site | Sinistre de campus | Copie chez un hébergeur HDS |
| 1 | Une copie hors ligne ou immuable | Rançongiciel, administrateur malveillant | Bandes éjectées, dépôt verrouillé |
| 0 | Zéro erreur aux vérifications de restauration | Sauvegarde illisible ou incomplète | Tests automatisés et contrôles d'intégrité |

Le second « 1 » est le cœur du dispositif. Une copie hors ligne est physiquement déconnectée, comme une bande éjectée et rangée en coffre. Une copie immuable reste en ligne, mais le stockage refuse toute modification ou suppression avant l'échéance fixée à l'écriture, y compris à un administrateur. L'immuabilité offre des restaurations rapides, la bande une rupture physique qu'aucune compromission logicielle ne franchit ; les deux se combinent.

#### Durcir la chaîne de sauvegarde

L'infrastructure de sauvegarde forme une zone de confiance séparée. Ses serveurs et dépôts ne sont pas joints au domaine de production ; ils sont administrés par des comptes dédiés, avec authentification multifacteur, depuis des postes d'administration réservés ({{ch:iam}}). La console n'est pas joignable depuis le réseau bureautique et les flux sont limités au strict nécessaire. Les opérations destructrices — suppression d'un point, réduction de la rétention, désactivation du verrouillage — exigent l'approbation d'une seconde personne et déclenchent une alerte. L'immuabilité reposant sur l'horloge du dépôt, sa source de temps doit être protégée. Le chiffrement protège les copies externalisées et les bandes transportées, à condition que les clés soient conservées hors de l'infrastructure qu'elles protègent, avec un séquestre testé ({{ch:chiffrement}}) : une clé perdue rend la sauvegarde aussi inutile qu'un dépôt chiffré par l'attaquant.

> **ATTENTION** — Un serveur de sauvegarde joint au domaine et administré avec un compte d'administrateur du domaine est la première cible d'un attaquant qui contrôle l'annuaire. Sortez-le du domaine, donnez-lui ses propres comptes et vérifiez qu'aucun mot de passe n'est partagé avec la production.

#### Choisir les supports

| Support | Atouts | Limites | Usage type |
|---|---|---|---|
| Dépôt disque durci | Restauration rapide, déduplication | Atteignable s'il est mal isolé | Copies récentes, restaurations courantes |
| Stockage objet verrouillé | Immuabilité native, extensible | Dépend de la bonne configuration du verrou | Copie immuable sur site ou hors site |
| Bande LTO | Déconnexion physique, coût au téraoctet faible | Manipulations, restauration lente des petits fichiers | Copie hors ligne, rétention longue |
| Copie chez un hébergeur HDS | Hors site, gestion déléguée | Débit de restauration, réversibilité | Protection contre le sinistre de campus |

La bande n'est pas un archaïsme : éjectée et rangée, elle est la seule copie qu'aucune commande à distance ne peut effacer. Ses limites sont opérationnelles : rotations à tracer, lecteurs compatibles avec les cartouches conservées, restauration lente des petits fichiers.

### Conduire le projet de refonte

La refonte, souvent déclenchée par un audit, un incident ou une fin de support, gagne à commencer par une mesure de la réalité plutôt que par un appel d'offres.

| Phase | Contenu | Livrable | Durée indicative |
|---|---|---|---|
| 1. Diagnostic | Inventaire, couverture réelle, restaurations témoins, débits mesurés | Rapport d'état | 1 à 2 mois |
| 2. Besoins | RPO, RTO et rétention par classe, contraintes d'isolement | Exigences validées | 1 mois |
| 3. Architecture | Zones, supports, copies, clés, supervision | Dossier d'architecture | 1 mois |
| 4. Achat | Consultation, maquette, choix | Marché notifié | 3 à 6 mois |
| 5. Déploiement | Installation, migration des travaux, double fonctionnement | Travaux en production | 3 à 6 mois |
| 6. Recette | Restaurations complètes par classe, contrôle métier | Procès-verbaux | 1 à 2 mois |
| 7. Exploitation | Tests récurrents, revue annuelle | Tableau de bord | Continu |

Le diagnostic inclut des restaurations réelles, car la couverture déclarée par les rapports surestime presque toujours la couverture effective. La maquette se juge sur la restauration complète d'une application de référence, pas sur une démonstration commerciale. Pendant le déploiement, on conserve la capacité de lire les anciennes sauvegardes jusqu'à l'expiration de leur rétention : décommissionner trop tôt l'ancien logiciel ou le dernier lecteur compatible rend des années de copies illisibles.

### Sauvegarder des applications, pas des fichiers

Une application hospitalière ne se résume pas à ses fichiers. Le DPI se compose d'une base de données, d'une gestion électronique de documents (GED), de serveurs applicatifs et de leur paramétrage, d'un moteur d'interfaces et de ses files, de licences parfois liées à une adresse matérielle, de certificats et de leurs clés privées. Restaurer la base sans le reste ne rend pas le service.

La cohérence des bases est le premier piège : copier les fichiers d'une base en cours d'écriture produit une image que le moteur refusera ou corrigera mal. On utilise les mécanismes natifs de la base ou des instantanés applicatifs qui figent les écritures le temps de la copie. Les journaux de transactions, sauvegardés à intervalle court, permettent une restauration à un instant choisi et ramènent le RPO à quelques minutes. La base et la GED se référencent mutuellement : on les sauvegarde sur des points rapprochés et l'on prévoit un rapprochement après restauration. La procédure de restauration de l'éditeur est obtenue, testée et annexée au contrat de maintenance.

| Composant | Méthode adaptée | Point d'attention |
|---|---|---|
| Bases cliniques | Sauvegarde native et journaux de transactions | Cohérence avec la GED, droits de restauration |
| Imagerie (PACS) | Copie incrémentale continue, seconde copie distante | Volumes de centaines de téraoctets |
| Annuaire | Sauvegardes d'état de plusieurs contrôleurs, copie hors ligne | Procédure de restauration de forêt |
| Réseau et sécurité | Exports de configuration datés | Secrets et clés contenus dans les exports |
| Infrastructure de clés | Copie hors ligne de l'autorité, séquestre | Restauration sous double contrôle |
| Applications SaaS | Export périodique, clauses contractuelles | Responsabilité partagée avec le fournisseur |
| Dispositifs médicaux | Paramétrage et données locales avec le biomédical | Procédures du fabricant |

L'imagerie produit des volumes considérables, mais une image validée ne change plus : une copie incrémentale continue et une restauration par priorité, examens récents d'abord, suffisent souvent. L'annuaire conditionne tout le reste ; ses sauvegardes, conservées hors du domaine, se restaurent dans un environnement isolé selon une procédure exercée. Les configurations du réseau et des hyperviseurs, le coffre des mots de passe d'administration et la clé de l'autorité de certification interne ({{ch:cryptographie}}) existent en copie hors ligne : sans eux, on ne reconstruit pas le socle. Pour les applications hébergées, la sauvegarde du fournisseur protège son service, pas la capacité de l'établissement à récupérer ses données : le contrat précise fréquence, rétention, délai et format de restitution, et un export périodique complète le dispositif. Sur les postes, la règle reste de rediriger documents et profils vers des espaces sauvegardés.

### Restaurer : la seule preuve qui compte

#### Un programme de tests gradué

Une sauvegarde n'existe qu'à partir du jour où sa restauration a été vérifiée. Le programme combine quatre niveaux : fichiers tirés au hasard chaque semaine ; machines virtuelles complètes chaque mois, par rotation ; restauration applicative complète avec contrôle par un utilisateur métier, au moins une fois par an pour chaque service de classes 1 et 2 ; exercice de reconstruction à grande échelle dans l'environnement isolé, en lien avec le plan de continuité. Chaque test laisse une trace : périmètre, durée mesurée, anomalies, actions.

> **ASTUCE** — Faites tirer au sort les éléments à restaurer par un outil plutôt que de les choisir. Un exploitant choisit inconsciemment ce qui marche ; le hasard trouve le serveur oublié, la base exclue du périmètre ou le dépôt dont la rétention a été réduite.

#### Prioriser et dimensionner la restauration

En cas de sinistre majeur, tout ne se restaure pas en même temps. L'ordre découle du graphe de dépendances du plan de continuité : socle, annuaire et DNS, puis services de classe 1, puis le reste. Le débit est la contrainte la plus souvent ignorée, et un calcul simple suffit à la faire apparaître.

```text
Durée théorique = volume / débit utile (hors vérifications et reprise applicative)

  50 To  à 1 Gbit/s  : 50e12 x 8 / 1e9  = 400 000 s  ≈ 111 h ≈ 4,6 jours
  200 To à 1 Go/s    : 200e12 / 1e9     = 200 000 s  ≈ 56 h  ≈ 2,3 jours
  5 To   à 1 Go/s    : 5e12 / 1e9       =   5 000 s  ≈ 1,4 h
```

Ces durées sont des minimums : le débit utile est souvent inférieur au nominal, et les dépôts dédupliqués restaurent moins vite qu'ils ne sauvegardent. Depuis une île, restaurer plusieurs dizaines de téraoctets à travers une liaison sous-marine prend des jours ; acheminer des disques chiffrés par avion peut aller plus vite, si la procédure est prévue.

#### Choisir un point de restauration sain

Après un rançongiciel, la question devient « restaurer quoi ? ». Les attaquants sont souvent présents plusieurs jours ou semaines avant le chiffrement, et restaurer le dernier point disponible peut restaurer aussi leurs comptes, leurs tâches planifiées et leurs portes dérobées. Le point se choisit avec les équipes de réponse à incident ({{ch:incidents-crise}}), à partir des indicateurs de compromission : les copies candidates sont restaurées dans l'environnement isolé, analysées, puis seulement reconnectées.

> **NOTE** — Le RPO réel après une attaque est celui du dernier point sain, pas du dernier point disponible. Une rétention de quelques jours seulement peut ne laisser que des copies contaminées : c'est l'argument le plus solide pour conserver des points mensuels hors ligne.

#### Un test de restauration au CHA

**Scénario fictif.** La DSI du Centre hospitalier des Alizés restaure son DPI dans l'environnement isolé, avec un RTO cible de huit heures. La base est restaurée en trois heures. Les difficultés commencent ensuite. Le serveur de la GED, installé sur un stockage réseau ajouté par un projet antérieur, n'a jamais été inscrit au périmètre : deux ans de comptes rendus et de documents numérisés manquent. Le serveur de licences, lié à l'adresse matérielle de l'ancienne machine, refuse de démarrer l'application, et le support métropolitain de l'éditeur est fermé en fin d'après-midi locale. Le certificat du moteur d'interfaces a été restauré sans sa clé privée. La procédure de l'éditeur date d'une version antérieure, et deux personnes seulement savent la corriger. Le service est déclaré utilisable au bout de trente et une heures. Le retour d'expérience produit cinq actions : GED intégrée au périmètre, licence de secours négociée, séquestre des clés privées, procédure mise à jour, troisième ingénieur formé. Six mois plus tard, le test tient en sept heures. Aucune de ces anomalies n'apparaissait dans les rapports quotidiens, tous au vert.

#### Contrôler l'intégrité par empreintes

Les rapports de travaux disent qu'une sauvegarde s'est terminée, pas que les fichiers sont intacts. Un contrôle par empreintes répond à cette seconde question : lors de la sauvegarde ou de l'export d'une copie externalisée, on inscrit l'empreinte SHA-256 de chaque fichier dans un manifeste ; après un transfert, une restauration ou à intervalle régulier, on recalcule et on compare. Le contrôle détecte corruptions silencieuses, altérations et oublis ; un nombre massif de fichiers « modifiés » signale probablement un chiffrement malveillant.

Le script suivant se compose de trois blocs successifs d'un même module, `controle_sauvegardes.py`, qui n'utilise que la bibliothèque standard de Python 3.11 ou ultérieure. Le premier regroupe les imports et construit le manifeste, en chemins relatifs pour que la comparaison fonctionne quel que soit le point de restauration.

```python
import argparse
import hashlib
import json
import sys
from dataclasses import dataclass, field
from pathlib import Path


def empreinte(fichier: Path) -> str:
    with fichier.open("rb") as flux:
        return hashlib.file_digest(flux, "sha256").hexdigest()


def construire_manifeste(racine: Path) -> dict[str, str]:
    if not racine.is_dir():
        raise NotADirectoryError(racine)
    fichiers = {}
    for chemin in sorted(racine.rglob("*")):
        if chemin.is_symlink():
            raise ValueError(f"Lien symbolique hors périmètre : {chemin}")
        if chemin.is_file():
            fichiers[chemin.relative_to(racine).as_posix()] = empreinte(chemin)
    return fichiers


def ecrire_manifeste(racine: Path, destination: Path) -> int:
    if destination.resolve().is_relative_to(racine.resolve()):
        raise ValueError("Placer la référence hors de la sauvegarde")
    manifeste = construire_manifeste(racine)
    if not manifeste:
        raise ValueError("Aucun fichier de référence")
    texte = json.dumps(manifeste, indent=2, sort_keys=True)
    with destination.open("x", encoding="utf-8") as sortie:
        sortie.write(texte + "\n")
    return len(manifeste)
```

Le deuxième bloc compare l'arborescence au manifeste et classe les écarts en trois catégories.

```python
@dataclass
class Ecarts:
    manquants: list[str] = field(default_factory=list)
    modifies: list[str] = field(default_factory=list)
    inattendus: list[str] = field(default_factory=list)

    @property
    def conforme(self) -> bool:
        return not (self.manquants or self.modifies or self.inattendus)


def verifier(racine: Path, manifeste: dict[str, str]) -> Ecarts:
    actuel = construire_manifeste(racine)
    ecarts = Ecarts(inattendus=sorted(set(actuel) - set(manifeste)))
    for nom, attendu in sorted(manifeste.items()):
        if nom not in actuel:
            ecarts.manquants.append(nom)
        elif actuel[nom] != attendu:
            ecarts.modifies.append(nom)
    return ecarts
```

Le troisième fournit l'interface en ligne de commande. Le code de retour 2 en cas d'écart permet à l'ordonnanceur ou à l'outil de supervision de lever une alerte sans analyser le texte.

```python
def main() -> int:
    parser = argparse.ArgumentParser(description="Contrôle d'intégrité")
    parser.add_argument("racine", type=Path, help="arborescence à contrôler")
    parser.add_argument("manifeste", type=Path, help="manifeste JSON de référence")
    parser.add_argument("--creer", action="store_true", help="créer le manifeste")
    args = parser.parse_args()
    if args.creer:
        nombre = ecrire_manifeste(args.racine, args.manifeste)
        print(f"Manifeste créé. Nombre de fichiers : {nombre}")
        return 0
    reference = json.loads(args.manifeste.read_text(encoding="utf-8"))
    if not isinstance(reference, dict) or not reference:
        parser.error("Le manifeste doit contenir des empreintes")
    ecarts = verifier(args.racine, reference)
    if ecarts.conforme:
        print(f"CONFORME. Nombre de fichiers vérifiés : {len(reference)}")
        return 0
    for categorie in ("manquants", "modifies", "inattendus"):
        noms = getattr(ecarts, categorie)
        print(f"{categorie} : {len(noms)}")
        for nom in noms[:10]:
            print(f"  {nom}")
    return 2


if __name__ == "__main__":
    sys.exit(main())
```

On crée le manifeste avec `python controle_sauvegardes.py /export/dpi manifeste.json --creer`, puis on contrôle avec la même commande sans l'option. Sur une arborescence où un fichier a été modifié, un autre supprimé et un troisième ajouté, le script affiche chaque catégorie suivie des noms concernés et se termine avec le code 2. Trois limites sont à connaître. Une empreinte prouve l'identité des fichiers, pas la restaurabilité du service : une base intacte mais inutilisable sans sa licence passera le contrôle. Le calcul relit toutes les données, à un débit de l'ordre de quelques centaines de mégaoctets par seconde et par cœur : sur de très grands volumes, on échantillonne ou on calcule l'empreinte à l'écriture. Enfin, le manifeste n'a de valeur que s'il échappe à l'attaquant.

> **NOTE** — Le programme refuse les liens symboliques et les références vides et ne remplace pas un manifeste existant. Il suppose une copie figée, lisible dans son intégralité, constituée de fichiers ordinaires. Conservez le manifeste hors de l'arborescence contrôlée, sur un stockage immuable distinct, et scellez-le. La comparaison n'a de sens que si la référence elle-même est digne de confiance.

### Exploiter et financer dans la durée

L'architecture en place, la valeur de la sauvegarde dépend de la rigueur de son exploitation et de la constance de son financement.

#### L'exploitation au quotidien

La sauvegarde est une activité d'exploitation quotidienne, qui ne se pilote pas par courriel. Chaque matin, un exploitant revoit les travaux en échec ou partiels et les relance ; l'absence d'un rapport est traitée comme un échec. Chaque semaine, les tests aléatoires sont menés ; chaque mois, un tableau de bord est présenté à l'exploitation et au RSSI ; chaque année, la politique est revue avec les propriétaires métier. Les administrateurs de la sauvegarde ne sont pas ceux du domaine, et l'astreinte dispose d'une documentation hors ligne : procédures, emplacement des bandes, comptes d'urgence, contacts des éditeurs. La croissance des volumes, notamment en imagerie, se suit pour anticiper la saturation des dépôts.

| Indicateur | Définition | Cible indicative |
|---|---|---|
| Taux de réussite | Travaux réussis sur travaux planifiés, sur 30 jours | Proche de 100 % |
| Couverture | Services de classes 1 et 2 sauvegardés selon leur politique | 100 % |
| Fraîcheur des tests | Âge de la dernière restauration complète par service vital | Moins de 12 mois |
| RTO mesuré | Durée de la dernière restauration complète comparée au RTO | Inférieure à la cible |
| Copie isolée | Dernière copie hors ligne ou immuable à jour | Conforme à la politique |
| Intégrité | Écarts relevés par le contrôle d'empreintes | Zéro écart inexpliqué |

#### Coûts et financement

Une infrastructure de sauvegarde moderne représente un investissement significatif, modeste toutefois au regard d'une reconstruction de plusieurs semaines en mode dégradé. Pour un établissement fictif de 650 lits, les ordres de grandeur suivants sont indicatifs, à recaler sur devis.

| Poste | Investissement | Fonctionnement annuel |
|---|---|---|
| Logiciel de sauvegarde (licences, mise en œuvre) | 80 à 250 k€ | Maintenance 15 à 25 % |
| Dépôt disque durci et stockage immuable | 150 à 400 k€ | Maintenance 10 à 20 % |
| Bibliothèque de bandes et cartouches | 50 à 150 k€ | Cartouches, coffre, transport |
| Copie externalisée chez un hébergeur HDS | Mise en service | 30 à 120 k€ selon volume |
| Tests, exercices, accompagnement | 20 à 60 k€ | 10 à 30 k€ |
| Exploitation | — | 0,5 à 1 ETP |

Le coût complet inclut la croissance des volumes, le renouvellement des supports et le temps des tests, souvent oublié. Ces montants se consolident avec ceux des autres projets de sécurité ({{ch:aspects-financiers-securite}}). Lorsqu'il faut prioriser, l'ordre est clair : d'abord une copie isolée et des tests de restauration, ensuite la performance.

### Externaliser sans perdre la main

L'externalisation d'une copie protège contre le sinistre de campus, mais elle déplace le risque plus qu'elle ne le supprime. S'agissant de données de santé, le prestataire doit être certifié HDS ({{ch:hebergement-hds-cloud}}). Le contrat précise localisation, fréquence et rétention, immuabilité de la copie, délai, débit et format de restitution, droit de tester les restaurations, notification des incidents, sous-traitants, réversibilité et effacement en fin de contrat. Les clés de chiffrement restent détenues par l'établissement : une copie lisible par le seul prestataire n'est pas une sauvegarde de l'établissement.

En territoire insulaire, la localisation se raisonne en deux niveaux. Une copie hors du territoire protège contre un séisme ou un cyclone majeur, mais se restaure lentement à travers le câble ; une copie sur l'île, dans un autre établissement, permet une reprise rapide après un sinistre local. Le GHT se prête aux copies croisées, à une condition : si les établissements partagent un annuaire ou une administration commune, une compromission atteint toutes les copies d'un coup. Les infrastructures croisées ont donc leurs propres comptes, hors du domaine commun.

Lorsque l'exploitation est confiée à un infogérant, l'établissement garde la maîtrise de la politique, des clés, du catalogue et des tests, et doit pouvoir restaurer sans lui, avec une documentation, des licences et des accès qui lui appartiennent.

### Erreurs fréquentes et liste de contrôle

#### Erreurs fréquentes

- **Confondre réplication et sauvegarde** — La réplique reproduit instantanément la suppression ou le chiffrement.
- **Joindre la sauvegarde au domaine** — L'attaquant qui contrôle l'annuaire efface catalogue et dépôts avant de se révéler.
- **Se fier aux rapports au vert** — Un travail réussi ne prouve ni la complétude du périmètre ni la restaurabilité du service.
- **Sauvegarder des fichiers au lieu d'applications** — Base sans GED, licences, certificats ou paramétrage : le service ne redémarre pas.
- **Sous-estimer les débits** — Plusieurs dizaines de téraoctets ne se restaurent pas en une nuit, encore moins à travers un câble sous-marin.
- **Restaurer le dernier point par réflexe** — Après une attaque, il peut contenir les portes dérobées de l'attaquant.
- **Perdre les clés** — Des sauvegardes chiffrées sans séquestre testé sont irrécupérables.
- **Utiliser la sauvegarde comme archive** — Des bandes conservées dix ans sans lecteur ni index ne prouvent rien.

#### Liste de contrôle

- [ ] Le périmètre est dérivé des services et de leurs classes, et chaque service a un RPO, une rétention et un propriétaire.
- [ ] Au moins une copie est hors ligne ou immuable, et une copie est hors du site.
- [ ] L'infrastructure de sauvegarde est hors du domaine de production, avec comptes dédiés et authentification multifacteur.
- [ ] Les opérations destructrices exigent une double validation et déclenchent une alerte.
- [ ] Les clés de chiffrement sont séquestrées hors de l'infrastructure et leur restauration a été testée.
- [ ] Chaque service de classes 1 et 2 a été restauré intégralement depuis moins de douze mois, avec contrôle métier.
- [ ] Les durées de restauration sont calculées et mesurées pour les volumes réels, y compris depuis la copie distante.
- [ ] Les contrats d'externalisation prévoient tests, restitution, réversibilité et clés détenues par l'établissement.

### En résumé

- La sauvegarde est devenue la première cible des rançongiciels : une copie atteignable par l'attaquant ne protège pas.
- La règle 3-2-1-1-0 combine trois exemplaires, deux supports, une copie hors site, une copie hors ligne ou immuable et zéro erreur aux vérifications.
- L'infrastructure de sauvegarde est une zone de confiance séparée : hors domaine, comptes dédiés, double validation des suppressions, clés séquestrées.
- On sauvegarde des applications complètes — bases cohérentes, documents, paramétrage, licences, certificats — et non des fichiers.
- Seule une restauration vérifiée prouve une sauvegarde ; les tests se planifient, se tirent au sort et se mesurent.
- Les débits et le choix d'un point sain déterminent le délai réel de reprise après un sinistre majeur.
- Le contrôle d'intégrité par empreintes SHA-256 rend une partie des preuves automatique, sans remplacer la restauration.
- Externaliser déplace le risque : l'établissement garde la maîtrise des clés, du catalogue et des tests.
