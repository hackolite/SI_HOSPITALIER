## Sécuriser le parc de postes, de serveurs et d'équipements

Un hôpital compte davantage d'équipements connectés que de salariés : postes fixes et portables, chariots de soins, serveurs, imprimantes, smartphones, dispositifs biomédicaux, équipements du bâtiment. Chacun peut servir de porte d'entrée ou de relais à l'attaquant qui progresse vers l'annuaire avant de tout chiffrer. Ce chapitre couvre le cadrage du projet, la politique (inventaire, masters, droits d'administration, mises à jour, supports amovibles, chiffrement), les dispositifs techniques (correctifs, durcissement, modèle en tiers de l'Active Directory, LAPS, contrôle applicatif, mobiles, postes partagés), les dispositifs biomédicaux et systèmes obsolètes, les questions diverses et les indicateurs. Chantier peu spectaculaire, il est l'un des plus rentables : la plupart des compromissions exploitent une faille corrigée de longue date, un mot de passe d'administration local partagé ou un droit excessif.

### Contexte et enjeux

#### Un parc hétérogène en service continu

Le Centre hospitalier des Alizés (CHA), établissement fictif de 650 lits, gère environ 2 200 postes dont 400 portables et chariots, 350 serveurs majoritairement virtualisés, 600 imprimantes et 1 500 dispositifs biomédicaux, dont un tiers raccordés au réseau. Chaque population a son propriétaire, son cycle de vie et ses contraintes : le poste d'un secrétariat se redémarre sans difficulté, pas celui de la réanimation, et la console d'un échographe n'est mise à jour qu'avec l'accord du fabricant. Aucune fenêtre de maintenance ne convient à tous, puisque l'activité ne s'arrête jamais. Certains équipements échappent même à la DSI : matériels loués, postes de télémaintenance installés par un fournisseur, gestion technique du bâtiment pilotée par les services techniques.

#### Ce que cherche l'attaquant

Un rançongiciel suit une chaîne classique : premier accès (pièce jointe piégée, accès distant sans second facteur, équipement exposé non corrigé), élévation de privilèges sur le poste, vol d'empreintes de mots de passe en mémoire, déplacement latéral grâce au mot de passe d'administrateur local commun, capture d'un compte d'administration du domaine, destruction des sauvegardes, puis chiffrement déployé par les propres outils d'administration de l'établissement. Chaque étape exploite une faiblesse du parc. En mai 2017, WannaCry a durement touché le NHS britannique en exploitant une faille de SMBv1 dont le correctif était disponible depuis environ deux mois ; bien des machines n'étaient pas à jour, d'autres ne pouvaient pas l'être. L'hygiène du parc protège davantage que l'outil le plus sophistiqué, et le guide d'hygiène informatique de l'ANSSI y consacre une large part de ses 42 mesures.

### Cadrer le projet

Le périmètre couvre tout équipement relié au réseau ou traitant les données de l'établissement, y compris ceux qu'il ne possède pas : dispositifs loués, postes de prestataires, équipements gérés par un concessionnaire. Exclure une catégorie est une décision motivée, jamais un oubli. Le projet associe l'exploitation de la DSI, le RSSI, l'ingénierie biomédicale, les services techniques, les pôles qui fixent les contraintes de continuité et les fournisseurs. Une instance mensuelle examine les indicateurs, les vulnérabilités critiques et les demandes de dérogation ; l'acceptation d'un risque résiduel durable revient à la direction, sur instruction du RSSI. Les livrables sont une politique de sécurité du parc rattachée à la PSSI, des standards de configuration par catégorie, une procédure de correctifs, un registre des dérogations et un tableau de bord.

| Activité | DSI | RSSI | Biomédical | Direction et pôles |
|---|---|---|---|---|
| Inventaire et CMDB | A, R | C | R (DM) | I |
| Standards de configuration | R | A | C | I |
| Correctifs des postes et serveurs | A, R | C | I | C (fenêtres) |
| Correctifs des DM | C | C | A, R | I |
| Dérogations et risque résiduel | C | R | C | A |
| Indicateurs et revue | R | A | C | I |

### Fixer la politique de sécurité du parc

La politique tient en une dizaine de pages et se décline en standards vérifiables ; chaque thème associe une règle, ses exceptions admises et un indicateur.

#### Inventaire

On ne protège pas ce que l'on ne connaît pas. Un agent alimente l'inventaire (OCS Inventory ou GLPI en sont des exemples ouverts) et une découverte réseau révèle ce qu'il ignore : baux DHCP, tables des commutateurs, contrôle d'accès au réseau, balayages planifiés. Chaque fiche porte la catégorie, l'emplacement, le propriétaire métier, le système et sa version, la criticité, l'exposition, la date de fin de support et l'éventuelle dérogation. Un rapprochement trimestriel confronte inventaire, annuaire, console antivirale, scanner de vulnérabilités et base de maintenance biomédicale : chaque écart désigne une machine non gérée, un agent en panne ou un équipement fantôme. La cible est de connaître plus de 98 % des équipements actifs.

#### Masters

Le master est l'image de référence d'une catégorie : poste administratif, poste de soins partagé, poste d'imagerie, serveur Windows ou Linux. Une installation automatisée et versionnée, rejouable à l'identique, vaut mieux qu'une image figée clonée pendant trois ans. Le master intègre le durcissement, les agents de sécurité configurés et le seul catalogue utile ; il est reconstruit au moins chaque semestre, testé dans des services pilotes puis publié. Le jour d'une crise, reconstruire un poste en trente minutes plutôt que le nettoyer change l'échelle de la remise en service (voir {{ch:sauvegarde-restauration}}). Le piège classique est un compte local au mot de passe identique gravé dans l'image.

#### Droits d'administration

Aucun utilisateur n'est administrateur de son poste. Les rares exceptions (ingénierie biomédicale, développement) sont nominatives, temporaires et tracées, par compte distinct ou élévation à la demande. Une application ancienne qui exige l'administration se traite en ouvrant les droits sur ses seuls répertoires et clés de registre, et les marchés exigent désormais l'inverse. Les administrateurs utilisent des comptes séparés de leur compte quotidien, sans messagerie ni navigation.

#### Mises à jour et cycle de vie

Aucun équipement n'est acquis si son support s'arrête avant sa fin d'amortissement. La date de fin de support de chaque système et logiciel figure dans l'inventaire et nourrit le plan de renouvellement pluriannuel. Navigateurs, environnements d'exécution et lecteurs de documents entrent dans le périmètre : ils concentrent une grande part des failles exploitées. Un système sans support est remplacé ou placé sous dérogation datée, avec mesures compensatoires.

> **NOTE** — Repères de fin de support chez l'éditeur dominant des postes : Windows 7 en janvier 2020, Windows Server 2012 et 2012 R2 en octobre 2023, Windows 10 le 14 octobre 2025, avec un programme payant de mises à jour de sécurité étendues (ESU) pour les organisations, et Windows Server 2016 annoncé pour janvier 2027 ; vérifiez chaque date et chaque édition sur le site de l'éditeur.

#### Supports amovibles

Le stockage de masse USB est bloqué par défaut, claviers, souris et lecteurs de cartes restant autorisés par classe de périphérique ; seules des clés chiffrées fournies par l'établissement font exception. Le CD d'imagerie qu'apporte un patient passe par une station blanche ou une station d'import dédiée, jamais par le poste du radiologue. Le technicien d'un fabricant fait analyser son support avant de le brancher, ce que le contrat de maintenance prévoit.

#### Chiffrement

Portables, chariots et tablettes sont chiffrés intégralement (BitLocker adossé à la puce TPM, LUKS sous Linux), avec une clé de recouvrement séquestrée ; de même les postes fixes accessibles au public et les supports amovibles autorisés. La perte d'un portable chiffré est un incident mineur ; celle d'un portable en clair contenant des extractions de patients est une violation de données à évaluer au titre de l'article 33 du RGPD. Un code au démarrage renforce la protection des portables nomades, mais ne convient pas aux chariots partagés. La gestion des clés est détaillée au {{ch:chiffrement}}.

### Mettre en œuvre les dispositifs techniques

#### Gestion des correctifs

La veille agrège les bulletins des éditeurs, dont la publication mensuelle de Microsoft le deuxième mardi du mois, et les avis du CERT-FR et du CERT Santé. La qualification croise la gravité (score CVSS), l'exploitation avérée (catalogue KEV de l'agence américaine CISA, alertes nationales), la probabilité d'exploitation (score EPSS du FIRST) et l'exposition : la même faille n'a pas la même urgence sur une passerelle d'accès distant et sur un poste isolé. Suivent le test, le déploiement par anneaux et la vérification par scanner, car la console de déploiement indique ce qui a été envoyé, non ce qui est corrigé.

| Situation | Délai cible indicatif | Exemples |
|---|---|---|
| Exploitée, équipement exposé à Internet | 48 à 72 h | Passerelle VPN, messagerie |
| Exploitée, équipement interne | 7 jours | Poste, navigateur, serveur |
| Critique, sans exploitation connue | 30 jours | Serveur applicatif |
| Importante | 60 jours | Bibliothèque interne |
| Modérée ou faible | 90 jours | Composant peu exposé |

Au CHA, l'anneau 0 (postes de la DSI) reçoit les correctifs le lendemain de leur publication, l'anneau 1 (pilotes de chaque pôle, dont un poste de réanimation et un des urgences) à trois jours, l'anneau 2 (tous les postes) à sept jours, l'anneau 3 (serveurs et postes critiques) dans des fenêtres négociées. Un correctif sans redémarrage n'est pas appliqué : les postes de soins redémarrent de façon échelonnée, jamais deux voisins en même temps, après avertissement et dans un délai maximal. Les serveurs en grappe se corrigent nœud par nœud. Restent à surveiller les logiciels tiers, les micrologiciels, les hyperviseurs et surtout les équipements de bordure, traités avec le {{ch:securite-reseau}}.

#### Durcissement

Le durcissement s'appuie sur des référentiels publics : guides de l'ANSSI, *benchmarks* du CIS, lignes de base de l'éditeur. Sur les postes Windows, les mesures les plus rentables désactivent SMBv1, LLMNR, NetBIOS et NTLMv1, bloquent les macros des documents venant d'Internet, journalisent PowerShell, protègent le processus d'authentification local et activent le pare-feu local. Ce dernier, s'il refuse les connexions entrantes entre postes, freine fortement la propagation latérale : un poste de soins n'a aucune raison d'accepter une connexion d'administration d'un autre poste. Le microprogramme est protégé par mot de passe, le démarrage sécurisé activé, le démarrage sur support externe interdit. L'application est contrôlée, par exemple avec le module d'évaluation de configuration de Wazuh, et chaque écart accepté est documenté.

#### Active Directory et modèle en tiers

Qui contrôle l'Active Directory contrôle le parc. Le modèle en tiers distingue le tiers 0 (contrôleurs de domaine, autorité de certification interne, outil de gestion des identités, consoles de déploiement et de sauvegarde), le tiers 1 (serveurs applicatifs et bases de données) et le tiers 2 (postes et imprimantes). Règle cardinale : un compte ne se connecte jamais à une machine d'un tiers inférieur, où il laisserait des secrets réutilisables. Les administrateurs du tiers 0 travaillent depuis des postes d'administration dédiés, sans messagerie ni navigation, conformément aux recommandations de l'ANSSI sur l'administration sécurisée. Les premières mesures sont rapides : réduire à quelques comptes nominatifs les administrateurs du domaine, retirer les comptes de service des groupes privilégiés, supprimer les délégations non contraintes, renouveler deux fois le mot de passe du compte krbtgt après tout incident sérieux. L'outil ORADAD de l'ANSSI collecte les données d'un audit de l'annuaire. La séparation complète prend plusieurs mois, en commençant par le tiers 0.

#### LAPS

Un mot de passe d'administrateur local identique sur tous les postes, fixé dans le master, livre tout le parc dès qu'un poste tombe. LAPS (*Local Administrator Password Solution*) attribue à chaque machine un mot de passe aléatoire, renouvelé automatiquement et stocké dans l'annuaire, avec une lecture restreinte et tracée. Windows LAPS est intégré nativement aux versions récentes de Windows depuis une mise à jour d'avril 2023, avec chiffrement du secret et renouvellement après usage ; l'ancienne version distincte est dépréciée. Sous Linux, un outil de gestion de configuration fait de même. Le coût est faible et le gain immédiat.

> **ATTENTION** — Le mot de passe identique se cache aussi ailleurs que dans le master : comptes de maintenance des dispositifs biomédicaux, administration des multifonctions, comptes locaux des serveurs installés par les fournisseurs. Inventoriez-les, exigez leur personnalisation par équipement et conservez-les dans un coffre-fort de mots de passe.

#### Contrôle applicatif

Le contrôle applicatif n'autorise que ce qui est connu. Sous Windows, AppLocker et WDAC (*Windows Defender Application Control*) autorisent l'exécution par éditeur signataire, par chemin ou par empreinte. La règle la plus rentable interdit l'exécution depuis les répertoires inscriptibles par l'utilisateur (téléchargements, fichiers temporaires, profil), d'où partent la plupart des charges malveillantes. Les postes de soins, au catalogue restreint, acceptent une liste stricte ; les postes administratifs, des règles par éditeur. Les interpréteurs de scripts sont restreints pour les utilisateurs non administrateurs. Ce dispositif complète la détection décrite au {{ch:antivirale-detection}}.

> **ASTUCE** — Déployez d'abord le contrôle applicatif en mode audit pendant quatre à six semaines : les blocages simulés dressent l'inventaire réel des usages et évitent qu'une application de soins soit bloquée le premier lundi.

#### Gestion des mobiles

Smartphones des unités, tablettes de saisie au lit du patient, portables des équipes mobiles sortent de l'établissement et se perdent. Une solution de gestion de flotte mobile (MDM) les enrôle dès la livraison, impose verrouillage et chiffrement, distribue les applications, isole les données professionnelles dans un profil de travail, efface à distance et conditionne l'accès au SI à la conformité du terminal. Les tablettes partagées fonctionnent en mode kiosque, et les photographies de plaies passent par une application qui les verse au dossier sans les laisser dans la galerie.

**Scénario fictif — Mangot-Vulcin.** Une équipe mobile de psychiatrie d'un établissement fictif du Lamentin se fait voler un portable dans un véhicule lors d'une visite à domicile. Chiffré et géré, le portable est effacé à distance dans l'heure et le compte de l'infirmier est réinitialisé. L'analyse révèle toutefois que deux autres portables de l'équipe ne remontaient plus dans la console depuis des mois : la revue mensuelle des terminaux silencieux entre dans la procédure.

#### Postes partagés

Sur le poste de soins utilisé par toute une équipe, la session générique ruine l'imputabilité et le verrouillage trop court suscite les contournements, de la souris agitée à l'objet posé sur une touche. La réponse associe ouverture de session nominative par badge, authentification unique et verrouillage au retrait du badge, décrits au {{ch:iam}}. Le poste est durci en kiosque : pas de navigation libre, profils temporaires, redémarrage nocturne, ports USB désactivés, câble antivol, écran à l'abri des regards. L'ergonomie se mesure en observant une relève, pas depuis le bureau de la DSI.

### Dispositifs biomédicaux et systèmes obsolètes

#### Dispositifs biomédicaux

Moniteurs, pompes, modalités d'imagerie et automates sont des ordinateurs, souvent sous un système ancien, placés sous le contrôle du fabricant : une modification non validée peut compromettre la conformité réglementaire du dispositif. Le règlement (UE) 2017/745 impose aux fabricants, dans les exigences générales de son annexe I, une conception conforme à l'état de l'art en sécurité de l'information ; le guide MDCG 2019-16 en précise l'interprétation et le partage des responsabilités. Le fabricant conçoit, valide les correctifs et informe ; l'établissement intègre, exploite et surveille. Tout se joue à l'achat : questionnaire MDS2 (*Manufacturer Disclosure Statement for Medical Device Security*), nomenclature logicielle (SBOM), durée de support, délai de validation des correctifs, comptes de maintenance personnalisables, télémaintenance encadrée. Le règlement (UE) 2024/2847 sur la cyberrésilience exclut ces dispositifs, mais s'appliquera progressivement, jusqu'en 2027 environ (calendrier à vérifier), à bien d'autres produits connectés de l'hôpital. Le {{ch:infrastructures-dm}} décrit l'intégration de ces équipements.

> **ATTENTION** — N'appliquez jamais un correctif, n'installez jamais un agent sur un dispositif médical sans l'accord écrit du fabricant. N'acceptez pas pour autant la réponse « aucun correctif possible » : exigez une position écrite, des mesures compensatoires et une date, et faites-en un critère des prochains achats.

#### Systèmes obsolètes

Certains systèmes hors support sont inévitables : automate piloté par un logiciel lié à un système ancien, console de scanner qui attend le renouvellement de l'équipement. On les identifie, on évalue leur exposition, leur criticité et les données traitées, puis on décide : remplacer, isoler ou accepter avec des mesures compensatoires. Toute dérogation est écrite, signée, datée et revue au moins chaque année ; le registre devient alors un outil de programmation des investissements.

| Mesure compensatoire | Apport | Limite |
|---|---|---|
| Segment réseau dédié | Coupe la propagation | Flux à maintenir à jour |
| Filtrage des seuls flux nécessaires | Réduit l'exposition | Exige de connaître les flux |
| Ni Internet ni messagerie | Supprime l'accès initial courant | Gêne la télémaintenance |
| Télémaintenance par bastion | Trace et limite l'accès | Organisation à prévoir |
| Blocage USB, station blanche | Bloque l'infection par support | Discipline des intervenants |
| Sonde de détection réseau | Détecte un comportement anormal | Ne prévient pas |
| Image de restauration | Accélère la reprise | Tests réguliers |

### Questions diverses

#### Appareils personnels

Internes et praticiens photographient une plaie ou échangent avec un confrère depuis leur smartphone personnel. Interdire sans alternative revient à laisser faire. La position raisonnable refuse l'accès direct au SI depuis un appareil non géré, ne l'autorise que par un profil de travail géré ou un portail en accès conditionnel avec second facteur et sans stockage local, et proscrit les données de patients dans les messageries et galeries grand public. L'établissement fournit en contrepartie une messagerie sécurisée de santé, une application de photographie médicale et un Wi-Fi invité séparé. Il ne peut ni inspecter l'appareil ni l'effacer au-delà du conteneur professionnel, ce que précise la charte d'usage.

#### Objets connectés et équipements du bâtiment

Gestion technique du bâtiment, contrôle d'accès, vidéoprotection, transport pneumatique, enceintes réfrigérées de la pharmacie, téléviseurs des chambres : ces équipements sont souvent gérés par les services techniques ou un concessionnaire, avec mots de passe par défaut, micrologiciels jamais mis à jour et routeurs cellulaires posés pour la télémaintenance. Or la climatisation de la salle informatique dépend de la gestion technique du bâtiment. Inventaire partagé, segmentation, changement des identifiants par défaut, clauses de mise à jour et interdiction de toute exposition directe à Internet s'imposent. En territoire insulaire, la télémaintenance est souvent la seule option des fournisseurs éloignés : elle passe alors par le bastion de l'établissement.

#### Imprimantes et multifonctions

Une multifonction est un ordinateur : disque conservant les documents, carnet d'adresses, identifiants d'envoi par messagerie, interface d'administration au mot de passe d'usine. L'impression libérée par badge évite les ordonnances oubliées dans un bac de couloir. Le disque est chiffré et effacé, avec une clause de destruction en fin de location ; les micrologiciels suivent le processus de correctifs et les services inutiles (FTP, Telnet, anciennes versions de SNMP) sont désactivés. La télécopie, encore utilisée avec certaines officines, passe par un serveur dédié et recule avec la messagerie sécurisée de santé. Les imprimantes de bracelets, essentielles à l'identitovigilance, entrent dans l'inventaire.

### Organiser, financer, externaliser

#### Ordres de grandeur

Le principal levier financier est le respect du cycle de vie : prolonger des systèmes obsolètes à coups de dérogations et de supports étendus coûte plus cher qu'un renouvellement régulier. Les montants suivants sont des ordres de grandeur indicatifs, à recaler sur devis ; le cadrage d'ensemble relève du {{ch:aspects-financiers-securite}}.

| Poste de dépense | Ordre de grandeur indicatif | Remarque |
|---|---|---|
| Poste de travail renouvelé | 700 à 1 200 € | Durée de vie de 5 à 6 ans |
| Renouvellement annuel (2 200 postes) | 300 à 450 k€ par an | Lissage indispensable |
| Station blanche | Quelques k€ par station | Plus la maintenance |
| Support étendu d'un système en fin de vie | Coût par poste croissant | À vérifier auprès de l'éditeur |
| Gestion des correctifs | 1 à 2 ETP | Hors projets de migration |

#### Externalisation et GHT

L'infogérance du poste de travail est fréquente ; l'établissement garde la maîtrise des standards, des droits d'administration et des dérogations. Le contrat fixe des délais de correction par gravité, un rapport mensuel de conformité vérifié par l'établissement, des comptes nominatifs passant par le bastion, des clauses de sécurité et de réversibilité. Si le prestataire administre des systèmes contenant des données de santé, la certification HDS peut être exigée : à vérifier avec le juriste (voir {{ch:hebergement-hds-cloud}}). Dans le GHT, la convergence pousse à des standards communs et souvent à un annuaire commun, dont le tiers 0 mutualisé exige la même rigueur partout : un hôpital de proximité mal administré expose tout le groupement. En territoire insulaire, l'éloignement des fournisseurs justifie un stock de postes masterisés de quelques pour cent du parc.

### Mesurer : indicateurs et inventaire de correctifs

#### Indicateurs

Ces indicateurs supposent un inventaire exact ; leurs cibles sont indicatives, et c'est leur tendance mensuelle, écart par écart, qui compte.

| Indicateur | Calcul | Cible indicative |
|---|---|---|
| Couverture de l'inventaire | Équipements connus / détectés | Plus de 98 % |
| Conformité des correctifs | Équipements sans retard / total | Plus de 95 % |
| Exploitées hors délai | Équipements concernés | Zéro |
| Systèmes hors support | Sans dérogation valide | Zéro |
| Mot de passe local unique | Postes sous LAPS / total | 100 % |
| Portables chiffrés | Chiffrés / total | 100 % |

#### Analyser un inventaire de correctifs

Le scanner exporte les correctifs manquants par hôte ; l'outil d'inventaire, les équipements avec leur catégorie, leur système et leur dérogation éventuelle. Leur croisement produit les indicateurs et la liste des actions de la semaine. Le premier bloc fixe les délais de la politique et calcule le retard de chaque correctif manquant.

```python
import csv
import io
from collections import Counter
from datetime import date

HORS_SUPPORT = {"Windows 7", "Windows 10", "Windows Server 2012 R2"}
DELAIS_JOURS = {"critique": 30, "importante": 60, "moderee": 90}
DELAI_EXPLOITEE = 7


def lire(export: str) -> list[dict[str, str]]:
    """Lit un export CSV (séparateur point-virgule) en liste de dictionnaires."""
    return list(csv.DictReader(io.StringIO(export.strip()), delimiter=";"))


def delai_cible(manque: dict[str, str]) -> int:
    """Délai de correction en jours selon la gravité et l'exploitation active."""
    if manque["exploitee"] == "oui":
        return DELAI_EXPLOITEE
    return DELAIS_JOURS[manque["gravite"]]


def en_retard(manque: dict[str, str], jour: date) -> bool:
    publie = date.fromisoformat(manque["publie"])
    return (jour - publie).days > delai_cible(manque)
```

Le deuxième bloc croise les exports : conformité par catégorie, vulnérabilités exploitées hors délai, retards couverts par une dérogation, systèmes hors support non couverts et hôtes inconnus de l'inventaire.

```python
def analyser(parc_csv: str, manques_csv: str, jour: date) -> None:
    parc = {poste["hote"]: poste for poste in lire(parc_csv)}
    manques = lire(manques_csv)
    retard = [m for m in manques if en_retard(m, jour)]
    derogations = {h for h, p in parc.items() if p["derogation"] == "oui"}
    en_faute = {m["hote"] for m in retard} & parc.keys()
    total = Counter(p["categorie"] for p in parc.values())
    fautifs = Counter(parc[h]["categorie"] for h in en_faute)
    print(f"Conformité au {jour.isoformat()}")
    for categorie in sorted(total):
        a_jour = total[categorie] - fautifs[categorie]
        taux = 100 * a_jour / total[categorie]
        print(f"  {categorie:<10} : {a_jour}/{total[categorie]} à jour ({taux:.0f} %)")
    urgents = sorted(
        f"{m['hote']} ({m['id']})"
        for m in retard
        if m["exploitee"] == "oui" and m["hote"] not in derogations
    )
    obsoletes = {h for h, p in parc.items() if p["systeme"] in HORS_SUPPORT}
    inconnus = {m["hote"] for m in manques} - parc.keys()
    print("Exploitées hors délai :", ", ".join(urgents) or "aucune")
    print("En retard, dérogation :", ", ".join(sorted(derogations & en_faute)))
    print("Hors support, sans dérogation :", ", ".join(sorted(obsoletes - derogations)))
    print("Hors inventaire :", ", ".join(sorted(inconnus)) or "aucun")
```

Le troisième bloc fournit un échantillon fictif, dont les identifiants de vulnérabilités sont inventés.

```python
PARC = """
hote;categorie;systeme;derogation
PC-URG-014;poste;Windows 11;non
PC-URG-015;poste;Windows 11;non
PC-REA-022;poste;Windows 10;non
SRV-DPI-01;serveur;Windows Server 2022;non
SRV-LABO-02;serveur;Windows Server 2012 R2;oui
ECHO-CARD-3;dispositif;Windows 7;oui
"""

MANQUES = """
hote;id;gravite;exploitee;publie
PC-URG-014;C-2026-12-A;critique;non;2026-12-08
PC-REA-022;C-2026-11-B;importante;oui;2026-11-10
PC-REA-022;C-2026-09-C;moderee;non;2026-09-08
SRV-DPI-01;C-2026-10-D;critique;non;2026-10-13
SRV-LABO-02;C-2026-08-E;critique;oui;2026-08-11
ECHO-CARD-3;C-2025-06-F;critique;non;2025-06-10
PC-LABO-INC;C-2026-11-B;importante;oui;2026-11-10
"""

analyser(PARC, MANQUES, date(2026, 12, 15))
```

L'exécution produit le résultat suivant.

```text
Conformité au 2026-12-15
  dispositif : 0/1 à jour (0 %)
  poste      : 2/3 à jour (67 %)
  serveur    : 0/2 à jour (0 %)
Exploitées hors délai : PC-LABO-INC (C-2026-11-B), PC-REA-022 (C-2026-11-B)
En retard, dérogation : ECHO-CARD-3, SRV-LABO-02
Hors support, sans dérogation : PC-REA-022
Hors inventaire : PC-LABO-INC
```

Le correctif critique publié une semaine plus tôt sur PC-URG-014 n'est pas en retard. Deux machines portent une vulnérabilité exploitée depuis plus de sept jours, dont une inconnue de l'inventaire : c'est le signal le plus inquiétant. Le poste de réanimation cumule retard et système hors support sans dérogation. Les équipements sous dérogation restent en retard, ce qui est attendu, mais leurs mesures compensatoires sont à vérifier, surtout pour le serveur exposé à une faille exploitée. Le modèle simplifie la politique (ni exposition à Internet, ni prise en compte de l'ESU) ; en production, il se branche sur les exports réels.

### Mise en pratique

**Scénario fictif.** Au CHA, le rapport hebdomadaire signale PC-LABO-INC, inconnu de l'inventaire et porteur d'une vulnérabilité activement exploitée. Il s'agit d'un poste installé deux ans plus tôt par le fournisseur d'un automate de biologie pour sa télémaintenance, avec un accès distant permanent et un compte local au mot de passe d'usine. Le poste est isolé le jour même en accord avec le laboratoire, la télémaintenance passe désormais par le bastion, à la demande, et le contrat sera amendé à son renouvellement. Le poste de réanimation PC-REA-022, resté sous Windows 10 parce qu'un logiciel de calcul de doses n'était pas validé sur la version suivante, obtient une dérogation de trois mois avec segmentation renforcée, le temps que l'éditeur livre une version compatible. Le comité mensuel décide enfin que tout raccordement d'un équipement de fournisseur passe par une demande validée par la DSI et que la découverte réseau devient hebdomadaire.

#### Erreurs fréquentes

- **Mesurer l'envoi plutôt que l'application** — La console affiche 99 % de réussite alors que les postes n'ont pas redémarré ; seul le scanner fait foi.
- **Oublier les logiciels tiers et la bordure** — Navigateurs, lecteurs de documents et passerelle d'accès distant échappent au suivi.
- **Garder un mot de passe local commun** — La compromission d'un poste devient celle du parc.
- **Accorder des dérogations sans échéance** — Plus personne ne revoit les mesures compensatoires.
- **Durcir sans observer le terrain** — Un verrouillage trop court provoque des contournements pires que le risque traité.
- **Ignorer les équipements des autres** — Biomédical, bâtiment et fournisseurs restent hors inventaire jusqu'à l'incident.

#### Liste de contrôle

- [ ] Inventaire automatisé, rapproché chaque trimestre avec l'annuaire, l'antivirus, le scanner et le biomédical.
- [ ] Masters versionnés par catégorie, reconstruits au moins chaque semestre.
- [ ] Aucun utilisateur administrateur de son poste hors exceptions nominatives.
- [ ] LAPS déployé sur tous les postes et serveurs.
- [ ] Correctifs gérés par gravité, par anneaux, avec contrôle par scanner.
- [ ] Pare-feu local bloquant les connexions entrantes entre postes.
- [ ] Tiers 0 identifié et administré depuis des postes dédiés.
- [ ] Stockage USB bloqué par défaut, station blanche en service.
- [ ] Portables et tablettes chiffrés et gérés par MDM.
- [ ] Registre des dérogations datées, revu en comité.

### En résumé

- Le parc hospitalier est hétérogène et en service continu ; il inclut dispositifs biomédicaux, équipements du bâtiment et machines des fournisseurs.
- Un inventaire automatisé, rapproché de plusieurs sources, conditionne toutes les autres mesures.
- La politique fixe des règles vérifiables : masters reproductibles, aucun droit d'administration pour les utilisateurs, cycle de vie maîtrisé, supports amovibles bloqués, terminaux mobiles chiffrés.
- Les correctifs se qualifient selon la gravité, l'exploitation et l'exposition, se déploient par anneaux et se vérifient par scanner.
- Durcissement, pare-feu local, modèle en tiers, LAPS et contrôle applicatif cassent la chaîne de propagation d'un rançongiciel.
- Les dispositifs médicaux se sécurisent avec leur fabricant, dès l'achat ; les systèmes obsolètes relèvent de dérogations datées et de mesures compensatoires.
- Appareils personnels, objets connectés et multifonctions exigent des règles explicites et des alternatives fournies par l'établissement.
- Croiser inventaire et scanner produit les indicateurs qui pilotent le comité mensuel.
