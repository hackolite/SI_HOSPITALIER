## Sécuriser le réseau

Après l'étude des accès extérieurs, examinons les communications internes. Un hôpital raccorde à son réseau des milliers d'équipements de natures très différentes : postes de soins partagés, serveurs, scanners et automates, pompes et moniteurs, téléphones, bornes Wi-Fi, automates de gestion technique, imprimantes, caméras. Si tous peuvent se joindre librement, la compromission d'un seul poste donne accès à l'ensemble. Sécuriser le réseau consiste à découper cet ensemble en zones de confiance, à contrôler qui s'y raccorde, à n'autoriser entre zones que les flux nécessaires, à administrer les équipements par un chemin dédié et à observer le trafic. Les couches et les équipements sont présentés au {{ch:architecture-technique-osi}}, les flux avec l'extérieur au {{ch:bloc-acces}}.

### Contexte et enjeux

Beaucoup de réseaux hospitaliers se sont construits par accrétion : un réseau plat, quelques VLAN créés au fil des projets pour des raisons de performance plus que de sécurité, des équipements biomédicaux branchés sur la prise la plus proche, des automates de chauffage ou d'ascenseurs installés par les services techniques sur le même câblage. Un tel réseau est commode à exploiter et désastreux en cas d'attaque. Les rançongiciels qui ont frappé des établissements de santé ont presque toujours suivi le même chemin : un premier poste compromis, une reconnaissance du réseau, la prise de contrôle de l'annuaire, puis le déploiement simultané du chiffrement sur des centaines de machines par les partages de fichiers (SMB), le bureau à distance (RDP) ou les outils d'administration. Chaque flux superflu entre postes, chaque serveur joignable de partout, raccourcit ce chemin.

Le réseau hospitalier a en outre trois particularités. Il porte des équipements qu'on ne peut ni corriger ni équiper d'un antivirus : un échographe sous un système d'exploitation ancien, certifié dans sa configuration d'origine par son fabricant, restera vulnérable pendant des années et ne peut être protégé que par son environnement réseau. Il fonctionne sans interruption : une modification de filtrage qui coupe la remontée des moniteurs vers la centrale de surveillance d'une réanimation est un incident de soins, ce qui impose des fenêtres de changement, des retours arrière préparés et une connaissance fine des flux avant toute restriction. Il est enfin étendu : sites distants, structures extrahospitalières, établissements du GHT, prestataires.

### Objectifs et principes

Cinq objectifs structurent le chantier et se suivent par des indicateurs simples.

| Objectif | Mesures principales | Indicateur |
|---|---|---|
| Limiter la propagation | Zones, filtrage inter-zones, micro-segmentation | Part des flux couverts par la matrice |
| Maîtriser les raccordements | 802.1X, NAC, ports inutilisés coupés | Part des ports authentifiés |
| Protéger ce qui ne se corrige pas | Zones biomédicales et techniques dédiées | Équipements hors zone dédiée |
| Protéger l'administration | Réseau d'administration, bastion, protocoles sûrs | Équipements administrables hors bande |
| Voir et réagir | Collecte des flux, sondes, isolement rapide | Délai d'isolement d'une zone |

Le modèle dit « zero trust », formalisé notamment par le NIST dans sa publication SP 800-207 de 2020, pose qu'aucune confiance ne doit découler de la seule position sur le réseau : chaque accès à une ressource est authentifié et autorisé selon l'identité, l'état du terminal et le contexte. Il ne rend pas la segmentation inutile ; il la complète. À l'hôpital, où une grande partie des équipements ne sait pas s'authentifier, la segmentation reste la première ligne de défense, et l'approche zero trust s'applique d'abord aux utilisateurs et aux applications qui s'y prêtent. Trois principes guident la conception : refus par défaut entre zones, moindre privilège pour chaque flux, et défense en profondeur, chaque couche supposant que la précédente peut céder.

### Segmenter le réseau

#### Définir les zones

Une zone regroupe des équipements de même niveau de sensibilité et d'exposition, soumis aux mêmes règles. Le découpage suivant convient à la plupart des établissements ; les grands centres hospitaliers le subdivisent, les petits en regroupent certaines zones.

| Zone | Contenu | Règle principale |
|---|---|---|
| Cœur d'infrastructure | Annuaire, DNS, DHCP, PKI | Joignable par services nommés uniquement |
| Sauvegarde | Serveurs et stockage de sauvegarde | Aucun accès depuis les postes |
| Serveurs de soins | Dossier patient, PACS, laboratoire | Accès applicatifs depuis les postes |
| Serveurs de gestion | Finances, paie, achats | Isolés des serveurs de soins |
| Postes de soins | Postes partagés des unités | Aucun flux de poste à poste |
| Postes administratifs | Bureautique, gestion | Accès limité aux serveurs de gestion |
| Biomédical | Modalités, moniteurs, pompes, automates | Flux vers serveurs désignés seulement |
| Technique | GTB, ascenseurs, vidéo, contrôle d'accès | Isolée du SIH, sortie contrôlée |
| Téléphonie | Téléphones IP, autocommutateur | Flux SIP et RTP uniquement |
| Invités | Wi-Fi public, patients | Accès Internet seul, isolation des clients |
| Administration | Postes d'administration, bastion | Seule source des flux d'administration |

La zone de sauvegarde mérite une attention particulière : les attaquants cherchent systématiquement à détruire les sauvegardes avant de chiffrer, et une sauvegarde joignable depuis un poste compromis ne protège de rien (voir {{ch:sauvegarde-restauration}}). Le cœur d'infrastructure, qui porte l'annuaire, est la cible ultime : ses contrôleurs de domaine ne s'administrent que depuis la zone d'administration.

#### VLAN, VRF et filtrage entre zones

Le VLAN sépare les domaines de diffusion au niveau 2 ; il n'est pas en lui-même une mesure de sécurité, car un routeur qui route librement entre VLAN annule la séparation. La sécurité vient du filtrage entre zones, assuré par un pare-feu interne (souvent un cluster dédié au cœur de réseau) ou par des listes de contrôle d'accès sur les commutateurs de cœur. Le pare-feu offre l'inspection à états, la journalisation et une administration lisible ; les listes de contrôle d'accès coûtent moins cher mais deviennent illisibles au-delà de quelques dizaines de règles. Les VRF, qui créent des tables de routage séparées sur un même équipement, permettent d'isoler des ensembles de zones, par exemple tout le technique ou tout le biomédical, en forçant leur passage par le pare-feu.

Au niveau de l'accès, plusieurs protections des commutateurs, souvent disponibles mais rarement activées, ferment des attaques classiques : désactivation et affectation à un VLAN mort des ports inutilisés, limitation du nombre d'adresses MAC par port, surveillance DHCP (DHCP snooping) contre les serveurs DHCP pirates, inspection ARP dynamique contre l'usurpation d'adresses, protection contre les annonces de topologie (BPDU guard) sur les ports utilisateurs. Leur déploiement demande des tests, car un équipement biomédical au comportement réseau atypique peut s'y heurter.

#### Micro-segmentation

La micro-segmentation descend le filtrage au niveau de chaque machine. Pour les postes, le pare-feu local configuré par stratégie de groupe interdit les connexions entrantes de poste à poste (SMB, RDP, WinRM), sauf depuis la zone d'administration : c'est la mesure la plus rentable contre la propagation latérale, car un poste de soins n'a pratiquement jamais besoin d'en joindre un autre. Pour les serveurs virtualisés, les fonctions de filtrage de l'hyperviseur ou d'un réseau défini par logiciel appliquent des règles par machine virtuelle, indépendamment de l'adressage. La micro-segmentation exige une connaissance précise des flux et une gestion outillée des règles ; elle se déploie par groupes homogènes, en commençant par les postes.

#### La matrice de flux

La matrice de flux est le document central de la segmentation : elle décrit, pour chaque flux autorisé entre zones, sa source, sa destination, son service, sa justification et son propriétaire. Tout ce qui n'y figure pas est interdit. Tenue dans un format structuré et versionné, elle sert à la fois de référence pour les demandes d'ouverture, de source pour générer ou contrôler les règles du pare-feu et de support d'audit. L'extrait suivant, fictif, en montre la forme.

```yaml
version: 7
politique_par_defaut: refus
zones:
  postes_soins: {vlan: 110, description: "postes partagés des unités"}
  serveurs_soins: {vlan: 210, description: "dossier patient, PACS, laboratoire"}
  biomed_imagerie: {vlan: 310, description: "modalités d'imagerie"}
  coeur_infra: {vlan: 20, description: "annuaire, DNS, DHCP, PKI"}
  technique_gtb: {vlan: 410, description: "gestion technique du bâtiment"}
  administration: {vlan: 10, description: "postes d'administration, bastion"}
flux:
  - id: F-012
    source: postes_soins
    destination: serveurs_soins
    services: [tcp/443]
    objet: client web du dossier patient
    proprietaire: DSI, pôle applications
    revue: 2026-09
  - id: F-031
    source: biomed_imagerie
    destination: serveurs_soins
    services: [tcp/104]
    objet: envoi DICOM des modalités vers le PACS
    proprietaire: biomédical
    revue: 2026-09
  - id: F-044
    source: serveurs_soins
    destination: serveurs_soins
    services: [tcp/2575]
    objet: messages HL7 v2 (MLLP) entre dossier patient et laboratoire
    proprietaire: DSI, pôle interopérabilité
    revue: 2026-12
  - id: F-050
    source: [postes_soins, serveurs_soins]
    destination: coeur_infra
    services: [udp/53, tcp/53, tcp/88, udp/88, tcp/389, tcp/445, udp/123]
    objet: DNS, Kerberos, LDAP, stratégies de groupe, heure
    proprietaire: DSI, pôle infrastructure
    revue: 2026-12
  - id: F-090
    source: administration
    destination: [serveurs_soins, coeur_infra]
    services: [tcp/22, tcp/443, tcp/3389]
    objet: administration, uniquement depuis le bastion
    proprietaire: RSSI
    revue: 2026-06
interdits_explicites:
  - {source: postes_soins, destination: postes_soins, motif: propagation latérale}
  - {source: technique_gtb, destination: "*", motif: "zone isolée, sortie via F-120"}
```

La matrice ne vaut que si elle correspond au trafic réel. Avant de durcir le filtrage, on observe les flux pendant plusieurs semaines (journaux du pare-feu interne, NetFlow) pour découvrir ceux que personne n'avait déclarés ; après, on compare régulièrement le trafic observé à la matrice. Le script suivant illustre ce rapprochement sur un export simplifié ramené aux zones.

```python
import csv
import io
from collections import Counter

AUTORISES = {
    ("postes_soins", "serveurs_soins", "tcp/443"),
    ("biomed_imagerie", "serveurs_soins", "tcp/104"),
    ("serveurs_soins", "serveurs_soins", "tcp/2575"),
}
OBSERVES = """zone_src,zone_dst,service
postes_soins,serveurs_soins,tcp/443
postes_soins,postes_soins,tcp/445
biomed_imagerie,serveurs_soins,tcp/104
technique_gtb,serveurs_soins,tcp/1433
postes_soins,postes_soins,tcp/445
postes_soins,postes_soins,tcp/3389
"""


def ecarts(observes: str) -> Counter[tuple[str, str, str]]:
    compteur: Counter[tuple[str, str, str]] = Counter()
    for ligne in csv.DictReader(io.StringIO(observes)):
        cle = (ligne["zone_src"], ligne["zone_dst"], ligne["service"])
        if cle not in AUTORISES:
            compteur[cle] += 1
    return compteur


if __name__ == "__main__":
    for (src, dst, service), nombre in ecarts(OBSERVES).most_common():
        print(f"{src:>15} -> {dst:<15} {service:<9} {nombre} occurrence(s)")
```

Il fait apparaître des partages de fichiers et une session de bureau à distance entre postes de soins, précisément les flux qu'exploitent les rançongiciels, et un automate de gestion technique qui interroge une base de données de la zone des serveurs de soins, flux à instruire avec les services techniques avant de le bloquer ou de l'inscrire à la matrice.

> **NOTE** — La segmentation sert aussi la reprise après sinistre : une zone saine peut être rouverte pendant que les autres restent isolées, et la matrice de flux indique dans quel ordre rétablir les communications (voir {{ch:pca-pra}}).

### Contrôler l'accès au réseau

Dans la plupart des hôpitaux, n'importe qui peut brancher un ordinateur sur une prise murale d'un couloir ou d'une salle d'attente et obtenir une adresse sur le réseau interne. Le contrôle d'accès au réseau ferme cette porte. Le standard IEEE 802.1X fait authentifier chaque équipement par le commutateur ou la borne Wi-Fi auprès d'un serveur RADIUS (FreeRADIUS en est l'implémentation ouverte de référence) avant de lui ouvrir le port et de l'affecter au VLAN de sa zone. La méthode EAP-TLS, fondée sur des certificats machine délivrés par la PKI interne, est la plus robuste : pas de mot de passe à voler, révocation centralisée. Les postes du domaine s'y prêtent bien ; les certificats se déploient automatiquement par l'annuaire.

Le problème vient des équipements qui ne savent pas faire de 802.1X : imprimantes anciennes, dispositifs médicaux, automates, caméras. On les authentifie alors par leur adresse MAC (MAB), ce qui est faible, puisqu'une adresse MAC se lit sur l'étiquette et s'usurpe en une commande. Une solution de contrôle d'accès (NAC) compense en partie par le profilage : elle observe le comportement de l'équipement (requêtes DHCP, empreinte du système, protocoles utilisés) et le place en quarantaine si un équipement déclaré comme imprimante se met à ouvrir des sessions RDP. Elle peut aussi vérifier la conformité des postes (correctifs, antivirus) avant de les admettre.

| Type d'équipement | Méthode | Zone d'affectation |
|---|---|---|
| Poste du domaine | 802.1X EAP-TLS, certificat machine | Postes de soins ou administratifs |
| Téléphone IP | 802.1X ou MAB et profilage | Téléphonie |
| Dispositif médical | MAB, profilage, liste validée | Biomédical |
| Imprimante, caméra, automate | MAB, profilage | Zone dédiée |
| Équipement inconnu | Aucune authentification | Quarantaine ou invités |

Le déploiement est délicat dans un environnement de soins : un port qui se ferme sur un moniteur au moment d'une mise à jour de la politique est un risque pour le patient. On définit donc une politique de repli pour les équipements critiques (un dispositif médical connu reste admis même si le serveur RADIUS est injoignable), on duplique les serveurs RADIUS, et on procède unité par unité, avec le biomédical.

> **ASTUCE** — Déployez 802.1X d'abord en mode observation, où le commutateur authentifie sans jamais bloquer. Quelques semaines de journaux suffisent à recenser les équipements inconnus et à corriger les profils avant de passer en mode bloquant.

### Le Wi-Fi : soignants, invités, dispositifs médicaux

Le Wi-Fi hospitalier porte des usages qui n'ont rien en commun : chariots de soins et tablettes des soignants, téléphones des équipes, pompes et moniteurs sans fil, localisation d'équipements, accès des patients et visiteurs. Chaque population dispose de son réseau (SSID), relié à sa zone et doté de sa méthode d'authentification ; on limite leur nombre, car chaque SSID consomme du temps d'antenne.

| Réseau | Population | Authentification | Zone |
|---|---|---|---|
| Soignants | Postes mobiles, tablettes, téléphones | WPA3-Entreprise, EAP-TLS | Postes de soins |
| Dispositifs médicaux | Pompes, moniteurs, localisation | WPA2 ou WPA3 à clé par équipement | Biomédical |
| Technique | Capteurs, automates sans fil | Clé dédiée, liste d'équipements | Technique |
| Invités | Patients, visiteurs | Portail captif, chiffrement OWE | Invités |

Pour les soignants, WPA3-Entreprise avec EAP-TLS offre le même niveau que le filaire. Les dispositifs médicaux n'acceptent souvent qu'une clé partagée (PSK) ; quand les bornes le permettent, une clé différente par équipement ou par famille limite l'impact d'une fuite, et la clé ne doit jamais être celle d'un autre réseau. Pour les invités, le chiffrement opportuniste (OWE, commercialisé sous le nom Wi-Fi Enhanced Open) protège les échanges contre l'écoute sans exiger de mot de passe, tandis que le portail captif recueille l'acceptation des conditions d'utilisation ; les obligations juridiques liées à cet accès sont traitées au {{ch:bloc-acces}}. La téléphonie sans fil et les dispositifs mobiles exigent une itinérance rapide entre bornes et une couverture validée par une étude radio, y compris dans les escaliers, les sous-sols et les blocs. Un système de détection des bornes non autorisées (WIPS) repère les points d'accès posés par un service ou les bornes pirates imitant le SSID des soignants.

En psychiatrie, l'accès des patients obéit aux décisions médicales individuelles ; techniquement, on prévoit la possibilité de restreindre un appareil ou une plage horaire pour une unité sans toucher aux autres. Les spécificités des dispositifs connectés sont détaillées au {{ch:infrastructures-dm}}.

### Réseaux biomédicaux et techniques

Les dispositifs médicaux connectés et les automates de gestion technique du bâtiment (GTB) partagent trois traits : ils fonctionnent souvent sur des systèmes anciens que leur fabricant interdit de modifier, ils parlent des protocoles conçus sans sécurité, et leur indisponibilité a des conséquences physiques. Leur protection repose donc d'abord sur le réseau.

Côté biomédical, la norme IEC 80001-1 organise la gestion des risques des réseaux qui intègrent des dispositifs médicaux et répartit les responsabilités entre l'établissement et les fabricants. Concrètement, chaque famille de dispositifs est placée dans une zone ou une sous-zone dédiée (imagerie, monitorage, perfusion, laboratoire), dont les seuls flux autorisés mènent vers les serveurs désignés (PACS, centrale de surveillance, middleware de laboratoire) et vers la plateforme de télémaintenance du fabricant via le bastion. Le formulaire de déclaration de sécurité que de nombreux fabricants fournissent (MDS2) renseigne sur les ports, les protocoles et les correctifs ; il s'exige à l'achat. Côté technique, les protocoles de la GTB (BACnet, Modbus, KNX) ne prévoient généralement ni authentification ni chiffrement : quiconque atteint le réseau peut lire ou modifier une consigne de température, l'ouverture d'une porte ou l'alarme d'un groupe froid. La série IEC 62443, consacrée aux systèmes industriels, fournit le cadre de leur segmentation en zones et conduits. Les réseaux techniques sont isolés du SIH, leurs supervisions accessibles depuis un poste dédié, et leurs prestataires passent par le même bastion que les autres.

La gouvernance est la vraie difficulté : le biomédical achète et maintient les dispositifs, les services techniques gèrent la GTB, la DSI exploite le réseau, le RSSI fixe les règles. Sans répartition écrite, chacun suppose que l'autre s'en charge. Un comité commun valide le raccordement de tout nouvel équipement, tient l'inventaire et arbitre les dérogations.

> **ATTENTION** — Ne lancez jamais de balayage actif (scanner de ports, de vulnérabilités) sur une zone biomédicale ou technique sans accord du biomédical et du fabricant : certains équipements anciens se bloquent ou redémarrent. Préférez la découverte passive, par analyse du trafic.

### Administrer hors bande

Un attaquant qui prend la main sur les commutateurs, les pare-feu ou les bornes contrôle tout le reste. L'administration des équipements réseau se fait donc par un chemin séparé, conformément aux recommandations de l'ANSSI relatives à l'administration sécurisée des systèmes d'information : interfaces d'administration placées dans un réseau ou un VRF dédié, joignables uniquement depuis la zone d'administration et le bastion ; protocoles chiffrés seulement (SSH, HTTPS, SNMPv3), Telnet, HTTP et les versions 1 et 2c de SNMP étant désactivés ; authentification des administrateurs par un serveur central (RADIUS ou TACACS+), qui trace chaque commande, avec un compte local de secours dont le mot de passe est conservé sous enveloppe ou dans un coffre. Les configurations sont sauvegardées automatiquement après chaque modification, versionnées et copiées hors ligne : après une attaque, elles permettent de reconstruire un équipement en minutes plutôt qu'en heures. Un accès console de dernier recours (serveur de consoles, parfois secouru par un lien cellulaire) permet d'intervenir quand le réseau de production est tombé ; puissant, il est lui-même authentifié, journalisé et testé. Les micrologiciels des équipements suivent un plan de mise à jour, priorisé selon les avis de sécurité des constructeurs.

### Relier sites et établissements

#### Liaisons inter-sites

Un établissement relie à son site principal des sites secondaires, des structures extrahospitalières et parfois des domiciles de patients pour l'hospitalisation à domicile. Trois techniques coexistent. Le réseau privé d'opérateur (MPLS) offre qualité de service et engagement de disponibilité, mais il est partagé avec d'autres clients de l'opérateur et ne chiffre pas : on y ajoute un chiffrement IPsec dès que des données de santé y circulent (voir {{ch:chiffrement}}). Le tunnel IPsec sur un accès Internet ordinaire coûte moins cher et suffit pour les petits sites. Le SD-WAN combine plusieurs liens, oriente chaque application sur le meilleur chemin et centralise la configuration ; sa console d'administration devient alors un actif critique. Dans tous les cas, chaque site distant constitue une zone filtrée à son arrivée sur le site principal, et non une extension transparente du réseau central.

Les centres médico-psychologiques et les centres d'accueil thérapeutique à temps partiel d'un établissement de santé mentale illustrent la difficulté : des dizaines de petits sites dispersés, des liens grand public, peu ou pas de local technique, aucun informaticien sur place. Le modèle type comporte un boîtier unique (routeur, pare-feu et tunnel), administré centralement, avec un secours cellulaire. En Martinique, le relief du nord de l'île et certaines communes mal desservies imposent de vérifier la couverture réelle de chaque site avant de choisir le lien de secours.

#### Le cas des GHT

La convergence des SI de GHT multiplie les interconnexions entre établissements : applications partagées hébergées chez l'établissement support, annuaire commun ou relations d'approbation entre annuaires, messagerie, PACS de territoire. Chaque lien est aussi un chemin de propagation : une attaque sur un membre peut atteindre les autres par les flux applicatifs ou par l'annuaire. Quelques règles limitent ce risque : chaque établissement est une zone filtrée à son entrée sur le réseau du GHT, avec une matrice de flux inter-établissements ; un plan d'adressage commun évite les recouvrements de plages privées qui obligent à des traductions d'adresses inextricables ; les relations d'approbation entre annuaires sont réduites au strict nécessaire en attendant un annuaire commun bien administré ; une procédure d'isolement permet de couper en quelques minutes les liens avec un membre compromis, et elle est testée lors des exercices. La convention de GHT précise qui exploite le cœur de réseau commun, qui décide des règles et qui ordonne l'isolement.

### Superviser le réseau

Un réseau segmenté mais non observé laisse passer en silence ce que la segmentation n'a pas bloqué. La supervision combine plusieurs sources. La disponibilité et la charge des équipements remontent par SNMPv3 ; leurs journaux et ceux du pare-feu interne partent vers le collecteur central, horodatés sur une source de temps commune. Les métadonnées de flux (NetFlow, IPFIX) décrivent qui a parlé à qui, sur quel port et avec quel volume : elles détectent un balayage interne, un poste qui se met à joindre des centaines d'autres ou un volume sortant anormal la nuit. Des sondes d'analyse du trafic, comme Suricata pour la détection d'intrusion par signatures ou Zeek pour l'analyse des protocoles, placées aux points de passage entre zones, complètent le dispositif ; leurs alertes alimentent le SOC décrit au {{ch:antivirale-detection}}. Le NAC signale enfin tout nouvel équipement raccordé.

Quelques indicateurs suffisent au pilotage : part des ports filaires authentifiés, nombre de flux observés absents de la matrice, nombre d'équipements biomédicaux hors zone dédiée, délai de détection d'un équipement inconnu, délai réel d'isolement d'une zone mesuré en exercice.

### Mise en œuvre : scénario, erreurs et contrôle

#### Segmenter un établissement de santé mentale

**Scénario fictif — Mangot-Vulcin.** Dans ce scénario, le réseau de l'établissement de santé mentale est plat : un seul VLAN de données pour le site principal, et 18 structures extrahospitalières raccordées par des tunnels qui aboutissent directement au cœur du réseau. Un exercice de crise mené avec le GHT révèle qu'un poste compromis dans un centre médico-psychologique atteindrait sans obstacle les serveurs du dossier patient et la sauvegarde. Le RSSI propose un projet de quatorze mois. Les deux premiers mois sont consacrés à l'observation : collecte NetFlow et journaux du pare-feu, entretiens avec les éditeurs. L'observation révèle des flux que personne n'avait documentés, dont un export nocturne de la pharmacie vers un poste de bureau qui servait de passerelle vers le logiciel du grossiste répartiteur ; il est remplacé par un flux serveur à serveur inscrit à la matrice. Huit zones sont ensuite créées, le filtrage entre zones activé en mode journalisation pendant un mois, puis en mode bloquant zone par zone, en commençant par la sauvegarde et le cœur d'infrastructure. Le pare-feu local des postes interdit les flux de poste à poste. Les structures extrahospitalières deviennent chacune une zone filtrée, avec un boîtier administré centralement. 802.1X est déployé en mode observation sur le site principal, puis en mode bloquant sur les postes du domaine, les autres équipements restant en authentification par adresse MAC avec profilage. Le Wi-Fi des patients, jusqu'alors un simple réseau à clé partagée affichée dans les unités, devient un réseau invités isolé, avec portail captif et restrictions par unité. Au bout de quatorze mois, l'exercice est rejoué : le poste compromis n'atteint plus que les serveurs applicatifs de sa zone, sur les seuls ports de la matrice, et l'isolement d'une structure extrahospitalière prend quatre minutes.

#### Erreurs fréquentes

- **Le VLAN pris pour une barrière** — Des VLAN routés librement entre eux n'arrêtent aucune attaque ; seule la règle de filtrage entre zones protège.
- **Le durcissement à l'aveugle** — Bloquer avant d'avoir observé les flux coupe un jour une remontée de moniteurs ou une interface de laboratoire, et discrédite le projet.
- **Les postes qui se parlent** — Laisser SMB et RDP ouverts entre postes offre aux rançongiciels leur principal moyen de propagation.
- **La sauvegarde dans le réseau des serveurs** — Joignable depuis la production, elle est détruite avant le chiffrement.
- **L'administration dans la bande** — Des interfaces d'administration joignables depuis les postes livrent tout le réseau à qui en compromet un.
- **Le biomédical oublié** — Des équipements non corrigeables posés dans la zone des postes, ou balayés activement sans précaution.
- **Une matrice jamais mise à jour** — Au bout de deux ans, elle ne décrit plus le réseau réel et les dérogations deviennent la règle.

#### Liste de contrôle

- [ ] Zones définies, documentées et approuvées, sauvegarde et cœur d'infrastructure isolés.
- [ ] Matrice de flux versionnée, chaque flux ayant un propriétaire et une date de revue.
- [ ] Filtrage entre zones en refus par défaut, flux observés rapprochés de la matrice chaque trimestre.
- [ ] Flux SMB et RDP de poste à poste bloqués par le pare-feu local.
- [ ] Ports inutilisés désactivés, 802.1X actif sur les postes, MAB avec profilage pour les autres équipements.
- [ ] Réseaux Wi-Fi séparés par population, invités totalement isolés du SIH.
- [ ] Dispositifs médicaux et automates techniques dans des zones dédiées, raccordement validé par un comité commun.
- [ ] Équipements réseau administrés hors bande, configurations sauvegardées hors ligne.
- [ ] Liaisons inter-sites et inter-établissements chiffrées, filtrées et isolables en quelques minutes.
- [ ] Métadonnées de flux et alertes des sondes collectées et exploitées par le SOC.

### En résumé

- Un réseau plat transforme la compromission d'un poste en compromission de tout l'établissement ; la segmentation est la première défense contre la propagation.
- Les zones regroupent des équipements de même sensibilité ; le filtrage entre zones, en refus par défaut, est décrit par une matrice de flux versionnée.
- Le pare-feu local qui bloque les flux de poste à poste est la mesure la plus rentable contre les rançongiciels.
- 802.1X avec certificats authentifie les postes ; les équipements qui ne le supportent pas sont profilés et confinés.
- Chaque population Wi-Fi a son réseau : soignants en WPA3-Entreprise, dispositifs médicaux à clés dédiées, invités isolés.
- Dispositifs médicaux et automates techniques, souvent impossibles à corriger, sont protégés par leur zone et par une gouvernance partagée avec le biomédical et les services techniques.
- Les équipements réseau s'administrent hors bande, et leurs configurations se sauvegardent hors ligne.
- Sites distants et établissements du GHT sont des zones filtrées, chiffrées et isolables, et la supervision des flux révèle ce que le filtrage n'a pas arrêté.
