## Mutualiser la fonction sécurité et se tenir à jour

Un centre hospitalier de taille moyenne affronte les mêmes attaquants qu'un CHU, avec une fraction de ses moyens : il ne peut financer seul une équipe complète de sécurité, une surveillance permanente et des experts en investigation numérique, mais il peut les partager. La menace, elle, évolue chaque semaine : une vulnérabilité publiée le mardi est exploitée le jeudi, une recommandation nouvelle modifie les pratiques attendues, le retour d'expérience d'un établissement attaqué révèle une faiblesse commune. Ce chapitre traite de ces deux réponses à la rareté des moyens et à la vitesse du changement : mutualiser la fonction sécurité, à l'échelle du GHT, des groupements de coopération et des structures régionales, et organiser veille, formation et échanges entre pairs pour qu'ils produisent des décisions plutôt que des lectures. Il se termine par la question, aiguë en Martinique, des compétences et du recrutement en territoire insulaire. L'organisation interne de la fonction est décrite au {{ch:rssi-organisation}} ; la stratégie de sécurité à l'échelle du groupement, au {{ch:ght}}.

### Pourquoi la fonction sécurité se mutualise

Trois raisons poussent à mutualiser. La première est économique. Un établissement de 200 lits ne peut rémunérer à temps plein un RSSI, un ingénieur sécurité et un analyste ; il a pourtant besoin des trois compétences. Les outils suivent la même logique : une plateforme de collecte des journaux, un scanner de vulnérabilités ou une solution de détection sur les terminaux coûtent proportionnellement moins cher à grande échelle, et un centre de surveillance capable de tenir une veille permanente mobilise, selon une règle empirique, cinq à six équivalents temps plein par poste tenu jour et nuit, ce qui est hors de portée de la plupart des établissements pris isolément.

La deuxième raison est la cohérence. Les établissements d'un même territoire partagent des réseaux, des annuaires, des applications et des patients. Dans un GHT dont le dossier patient est convergent, la faiblesse du plus petit hôpital de proximité devient la porte d'entrée de tous ; une politique commune, des règles d'interconnexion communes et une surveillance commune sont la condition d'une confiance mutuelle. La troisième raison est réglementaire : la désignation des GHT comme opérateurs de services essentiels à partir de 2021 a placé la sécurité au niveau du groupement, et l'extension du périmètre prévue par NIS 2 renforce cette logique.

La mutualisation a pourtant ses limites, qu'il faut poser d'emblée. Elle partage des moyens, pas des responsabilités : chaque directeur d'établissement reste responsable de la sécurité de son établissement, et chaque établissement demeure responsable des traitements de données qu'il met en œuvre. Elle ne remplace pas la présence locale : la sensibilisation au poste de soins, la connaissance des modes dégradés d'un service et le premier recueil d'un incident se font sur place. Le bon principe est la subsidiarité : mutualiser ce qui est rare, coûteux et technique (expertise, surveillance, investigation, audits), garder au plus près du terrain ce qui relève des usages et de la continuité des soins.

### Organiser la fonction à l'échelle d'un GHT

La loi du 26 janvier 2016 a confié à l'établissement support du GHT la stratégie, l'optimisation et la gestion commune d'un système d'information hospitalier convergent pour le compte des établissements parties. La sécurité de ce SI convergent en découle naturellement, et la plupart des groupements ont désigné un RSSI de GHT, souvent rattaché à la direction du SI de territoire. Reste à organiser la fonction entre le groupement et les établissements.

#### Quatre modèles d'organisation

| Modèle | Principe | Forces | Faiblesses |
|---|---|---|---|
| Centralisé | Équipe unique à l'établissement support | Cohérence, expertise | Éloignement, saturation |
| En réseau | RSSI de GHT et correspondants locaux | Ancrage local, coût maîtrisé | Dépend des correspondants |
| Fédéré | Un RSSI par établissement, coordination | Autonomie, proximité | Hétérogénéité, coût |
| Externalisé | RSSI à temps partagé fourni par un tiers | Expertise immédiate | Faible ancrage, dépendance |

Le modèle en réseau est le plus répandu et le plus équilibré pour un groupement de cinq à dix établissements : une équipe de deux à cinq personnes au groupement porte la politique, les risques transverses, les projets d'infrastructure commune, le pilotage des prestataires et la relation avec les autorités ; un correspondant dans chaque établissement assure le relais. Le modèle fédéré se rencontre dans les groupements qui comptent plusieurs établissements de grande taille, chacun doté de son propre RSSI ; il exige alors une instance de coordination et une politique commune pour éviter que chaque établissement ne réinvente ses règles. Le modèle externalisé convient aux petits groupements ou à une phase de démarrage, à condition de prévoir le transfert progressif des compétences.

#### Le correspondant sécurité local

Le correspondant est la pièce dont dépend la réussite du modèle en réseau, et la plus souvent négligée. Son profil varie : technicien informatique de proximité, ingénieur biomédical, cadre administratif ou cadre de santé à l'aise avec le numérique. Il consacre à la fonction de 10 à 30 % de son temps, inscrit dans sa fiche de poste et reconnu par sa hiérarchie, faute de quoi la mission disparaît à la première surcharge. Ses missions sont concrètes : relayer les campagnes de sensibilisation, recueillir les premiers signalements et les transmettre, tenir à jour l'inventaire local des équipements et des applications spécifiques, participer aux exercices, connaître les procédures dégradées des services et servir d'interlocuteur aux cadres. Il reçoit une formation initiale de trois à cinq jours, une lettre de mission signée par le directeur de son établissement et une animation régulière : réunion mensuelle du réseau, canal d'échange, rencontre annuelle.

#### Ce que la mutualisation ne transfère pas

Le GHT n'a pas la personnalité morale. Chaque établissement partie reste responsable de ses traitements au sens du RGPD ; pour les traitements communs, comme un dossier patient partagé, les établissements peuvent se trouver en situation de responsables conjoints, ce qui appelle un accord fixant leurs obligations respectives (art. 26 du RGPD). La convention constitutive du groupement et ses annexes doivent dire qui décide de quoi en matière de sécurité : qui valide la politique commune, qui accepte un risque sur l'infrastructure partagée, qui déclare un incident touchant plusieurs établissements, qui assume la décision de déconnecter un établissement compromis. Un risque propre à un établissement reste accepté localement ; un risque qui pèse sur l'infrastructure commune relève de l'instance de sécurité du groupement.

> **ATTENTION** — Un RSSI de GHT sans correspondants désignés dans les établissements est un RSSI fantôme : il produit des politiques que personne ne relaie et apprend les incidents par les tutelles. La désignation des correspondants, avec du temps réservé, est la première décision à obtenir.

### GCS, GRADeS et ressources régionales

#### Le GCS, outil juridique de la mise en commun

Le groupement de coopération sanitaire de moyens est une personne morale qui peut employer du personnel, détenir des équipements et rendre des services à ses membres, qu'ils soient publics, privés ou médico-sociaux. C'est l'outil naturel lorsque la mutualisation dépasse le périmètre d'un GHT : un RSSI partagé entre un centre hospitalier, un établissement privé à but non lucratif et plusieurs structures médico-sociales, une salle informatique commune, un marché de surveillance porté pour plusieurs adhérents. Sa mise en place demande une instruction juridique sérieuse (règles de la commande publique, fiscalité, répartition des charges, responsabilités en cas d'incident) et une gouvernance qui ne soit pas plus lourde que le service rendu.

#### Les GRADeS

Les groupements régionaux d'appui au développement de la e-santé, structurés à partir de 2017 à la suite d'une instruction ministérielle et le plus souvent constitués sous forme de GCS, sont les opérateurs privilégiés des ARS pour la mise en œuvre de la stratégie régionale de santé numérique. Ils exploitent des services régionaux (télésanté, répertoires, plateformes d'échange) et ont développé, à des degrés très variables selon les régions, une offre d'appui à la sécurité : campagnes de sensibilisation, RSSI mutualisés pour les petites structures et le médico-social, audits d'exposition sur Internet, accompagnement des établissements dans les programmes nationaux, organisation d'exercices régionaux, parfois achats groupés de services de détection. Leur offre doit être vérifiée région par région ; elle est souvent la seule ressource de sécurité accessible aux EHPAD et aux petits établissements. Ils sont eux-mêmes des cibles : un GRADeS qui héberge des services régionaux concentre un risque systémique.

#### CSIRT régionaux, achats mutualisés et autres appuis

Depuis 2021-2022, plusieurs régions se sont dotées de CSIRT régionaux avec le soutien de l'ANSSI, dans le cadre du plan de relance. Leur public prioritaire est constitué des collectivités, des PME et des associations ; pour les établissements de santé, l'interlocuteur de référence en cas d'incident reste le CERT Santé, saisi lors du signalement des incidents graves, aux côtés de l'ARS. Les CSIRT régionaux peuvent néanmoins orienter un petit établissement médico-social ou aider à identifier un prestataire de réponse à incident. Les centrales d'achat publiques proposent par ailleurs des marchés couvrant des services de sécurité (détection, surveillance, audits) qui évitent à chaque établissement de conduire seul une procédure complexe ; leur contenu évolue et doit être vérifié au moment du besoin.

### Des structures de coopération en mouvement

Les structures de coopération ne se remplacent pas, elles s'empilent. Chaque époque a ajouté un étage, avec ses apports et ses angles morts.

| Structure | Période | Apport pour la sécurité | Limite |
|---|---|---|---|
| Syndicats interhospitaliers | Années 1970 à 2000 | Informatique mutualisée | Progressivement remplacés |
| GCS, dont GCS e-santé | Depuis les années 2000 | Cadre juridique de mise en commun | Gouvernance parfois lourde |
| GHT | Depuis 2016 | SI convergent, RSSI de groupement | Pas de personnalité morale |
| GRADeS | Depuis 2017 | Appui régional, services mutualisés | Offre variable selon les régions |
| GHT opérateurs de services essentiels | Depuis 2021 | Obligations, dialogue avec l'ANSSI | Charge de conformité |
| CSIRT régionaux | Depuis 2021-2022 | Premier niveau de réponse | Public prioritaire hors santé |
| Programme CaRE | 2023-2027 | Financement de la mutualisation | Durée limitée |

Le mouvement d'ensemble va de l'établissement vers le territoire, puis vers la région et la nation, avec deux effets pratiques. Le premier est un risque de mille-feuille : au milieu de la nuit, face à un comportement suspect, l'astreinte doit savoir qui appeler et dans quel ordre. Une carte des appuis, tenue par le RSSI et imprimée dans le classeur de crise, indique pour chaque besoin (alerte, incident, crise, audit, formation, achat) la structure compétente, son contact et ses heures de disponibilité. Le second est une dépendance aux financements nationaux : le programme CaRE, qui comporte un axe consacré aux ressources et à la mutualisation (découpage à vérifier), a permis de créer des postes et services partagés dont la pérennité après 2027 doit être anticipée (voir {{ch:aspects-financiers-securite}}). La transposition de NIS 2, en modifiant le périmètre des entités régulées, pourra aussi redistribuer les rôles ; son calendrier est à vérifier à la date de lecture.

### Les sources et les lieux de la veille

La veille couvre quatre domaines : technique (vulnérabilités, campagnes d'attaque, indicateurs de compromission), réglementaire (textes, recommandations, sanctions), méthodologique (normes, guides, référentiels) et sectorielle (retours d'expérience des établissements touchés). Les sources sont abondantes ; l'enjeu est d'en choisir peu et de les traiter toutes.

| Source | Nature | Usage principal |
|---|---|---|
| CERT-FR (ANSSI) | Avis, alertes, synthèses de menace | Correctifs prioritaires |
| CERT Santé (ANS) | Alertes et bulletins sectoriels | Menaces visant la santé |
| ANS | PGSSI-S, référentiels, doctrine | Conformité, raccordements |
| ANSSI | Guides et recommandations | Architecture, durcissement |
| CNIL | Recommandations, délibérations, sanctions | Protection des données |
| Éditeurs et constructeurs | Bulletins de sécurité | Correctifs des produits |
| Catalogues publics | CVE, catalogue KEV de la CISA, score EPSS | Priorisation par exploitation |
| Associations professionnelles | Études, retours d'expérience | Comparaison, réseau |
| ARS, GRADeS, GHT | Relais régionaux | Coordination territoriale |

Parmi les associations, l'APSSIS rassemble les professionnels de la sécurité des SI de santé, le CLUSIF et le CESIN réunissent des RSSI de tous secteurs, l'AFCDP les délégués à la protection des données. Leur valeur tient moins aux publications qu'aux réseaux qu'elles créent : la personne que l'on a rencontrée lors d'un congrès est celle que l'on appellera pendant une crise. Les échanges entre pairs portent souvent sur des informations sensibles ; le protocole TLP (*Traffic Light Protocol*), avec ses niveaux CLEAR, GREEN, AMBER, AMBER+STRICT et RED, indique jusqu'où une information peut être rediffusée et doit être respecté scrupuleusement.

### Se former et apprendre des pairs

#### Formations certifiantes et non certifiantes

La formation de la filière sécurité se raisonne par public. Le tableau suivant donne des repères indicatifs ; durées et contenus varient selon les organismes.

| Formation | Public | Format indicatif | Apport |
|---|---|---|---|
| SecNumacadémie (ANSSI) | Agents de la DSI, encadrement | En ligne, gratuit | Socle commun |
| Sensibilisation | Tous les professionnels | 30 à 60 minutes | Réflexes quotidiens |
| Administration sécurisée | Administrateurs | 2 à 5 jours | Durcissement, annuaire |
| ISO/IEC 27001, implémentation ou audit | RSSI, qualité | 5 jours et examen | SMSI, audit interne |
| ISO/IEC 27005, EBIOS Risk Manager | RSSI, chefs de projet | 2 à 5 jours | Appréciation des risques |
| CISSP, CISM | RSSI confirmés | Préparation longue, examen | Reconnaissance professionnelle |
| Gestion de crise cyber | Direction, RSSI, communication | 1 à 2 jours avec exercice | Décision en crise |
| Diplômes universitaires, mastères | Reconversion, évolution | 1 à 2 ans | Socle complet |

Les formations certifiantes ont un double intérêt : elles structurent l'apprentissage et elles signalent une compétence sur le marché, ce qui aide au recrutement mais aussi, il faut le savoir, au départ des personnes formées. Elles imposent souvent un maintien de la certification par des crédits de formation continue, à budgéter. Les formations non certifiantes, plus courtes, sont souvent plus directement utiles : une journée sur l'administration sécurisée de l'annuaire change davantage la sécurité d'un établissement qu'une certification généraliste. Dans la fonction publique hospitalière, le plan de formation et l'ANFH, qui finance la formation des agents, constituent les premiers leviers. Le label SecNumedu de l'ANSSI permet d'identifier des formations supérieures en sécurité reconnues.

#### Séminaires, congrès et clubs

Les congrès professionnels, les journées régionales organisées par les ARS et les GRADeS, les grands rendez-vous généralistes de la cybersécurité et le panorama annuel de la cybercriminalité du CLUSIF apportent une matière qu'aucun rapport ne contient : le récit, par ceux qui l'ont vécue, d'une crise réelle, de ses premières heures, de ce qui a fonctionné et de ce qui a manqué. Une règle simple en garantit l'utilité : chaque participation donne lieu à une note d'une page, diffusée en interne, qui retient trois actions applicables à l'établissement.

#### Les exercices comme formation

L'exercice est la forme de formation la plus efficace pour la crise. Il se décline en exercice sur table de deux à trois heures, en simulation mobilisant la cellule de crise, en exercice technique de restauration. Organisé entre établissements d'un GHT ou à l'échelle régionale, il teste aussi les circuits d'alerte et la coordination entre structures. Le programme CaRE a encouragé leur généralisation, et l'ANSSI a publié un guide consacré à l'organisation d'exercices de crise cyber. La conduite de la crise est détaillée au {{ch:incidents-crise}} et des trames d'exercices sont proposées au {{ch:trames-exercices}}.

### Organiser une veille utile

Une veille utile se juge à ses décisions, non au nombre d'alertes lues. Le processus tient en sept étapes.

1. Collecter un nombre limité de sources, choisies pour leur pertinence et leur fiabilité, dans une boîte ou un outil dédié plutôt que dans la messagerie de chacun.
2. Filtrer en croisant chaque avis avec l'inventaire des produits et versions présents dans l'établissement ; sans inventaire, la veille est aveugle.
3. Qualifier : la vulnérabilité est-elle exploitée, l'actif est-il exposé sur Internet, quelle est sa criticité pour les soins ?
4. Décider : corriger en urgence, corriger à la prochaine fenêtre, appliquer une mesure de contournement ou accepter formellement le risque.
5. Diffuser aux bonnes personnes, dans le respect du niveau TLP.
6. Tracer l'alerte, la décision, le responsable et la date de clôture dans un registre de veille.
7. Mesurer les délais entre publication et décision, puis entre décision et correction.

Les délais de décision et de correction dépendent de la situation. Les valeurs suivantes sont indicatives ; la politique de gestion des correctifs, décrite au {{ch:securisation-parc}}, les fixe pour l'établissement.

| Situation | Délai cible indicatif |
|---|---|
| Vulnérabilité exploitée, actif exposé sur Internet | 24 à 72 heures, ou mesure de contournement immédiate |
| Vulnérabilité exploitée, actif interne critique | Une semaine |
| Vulnérabilité critique non exploitée | Prochaine fenêtre mensuelle |
| Autres vulnérabilités | Cycle normal de maintenance |

L'étape de filtrage se prête à l'automatisation. Le script suivant, limité à la bibliothèque standard, lit un export local d'un flux RSS d'avis de sécurité, comme ceux que publie le CERT-FR, et ne retient que les avis qui citent un produit de l'inventaire.

```python
import re
import xml.etree.ElementTree as ET
from pathlib import Path

INVENTAIRE: dict[str, list[str]] = {
    "openssh": ["bastion d'administration", "serveurs Linux"],
    "tomcat": ["portail de rendez-vous", "moteur d'interfaces"],
    "postgresql": ["entrepôt de données"],
    "vpn": ["passerelle d'accès distant des équipes mobiles"],
}
Avis = tuple[str, str, list[str]]


def actifs_concernes(texte: str, inventaire: dict[str, list[str]]) -> list[str]:
    """Liste les actifs dont un mot-clé apparaît comme mot entier dans le texte."""
    trouves: set[str] = set()
    for mot, actifs in inventaire.items():
        if re.search(rf"\b{re.escape(mot)}\b", texte, flags=re.IGNORECASE):
            trouves.update(actifs)
    return sorted(trouves)


def avis_pertinents(flux: Path, inventaire: dict[str, list[str]]) -> list[Avis]:
    """Croise les éléments d'un flux RSS 2.0 avec l'inventaire des produits."""
    retenus: list[Avis] = []
    for item in ET.parse(flux).getroot().iter("item"):
        titre = item.findtext("title", default="")
        texte = f"{titre} {item.findtext('description', default='')}"
        if actifs := actifs_concernes(texte, inventaire):
            retenus.append((titre, item.findtext("link", default=""), actifs))
    return retenus


if __name__ == "__main__":
    for titre, lien, actifs in avis_pertinents(Path("avis-cert.xml"), INVENTAIRE):
        print(f"{titre}\n  actifs : {', '.join(actifs)}\n  {lien}")
```

La correspondance par mots entiers évite les faux positifs grossiers, mais un filtrage par mots-clés reste approximatif : il ne connaît pas les versions et rate les produits désignés autrement. Il sert à trier, pas à conclure ; la qualification reste humaine. Le module `xml.etree` n'est pas conçu pour des documents XML hostiles : il convient pour un flux institutionnel téléchargé depuis une source de confiance, et la documentation de Python recommande une bibliothèque durcie pour les autres cas.

> **NOTE** — Une veille de cinquante alertes par jour que personne ne lit est pire que pas de veille, car elle donne l'illusion d'être informé. Cinq sources traitées jusqu'à la décision valent mieux que trente sources archivées.

### Compétences et recrutement en territoire insulaire

En Martinique comme dans les autres territoires ultramarins, la rareté des compétences en sécurité prend une acuité particulière. Le vivier local de profils expérimentés est restreint ; les établissements publics sont en concurrence avec les entreprises locales, avec les employeurs de métropole qui recrutent en télétravail, et entre eux. Les grilles de la fonction publique hospitalière laissent peu de marge ; le recrutement contractuel en offre davantage dans les limites des textes, et les dispositifs propres aux outre-mer sont à vérifier selon le statut de chaque agent. L'éloignement renchérit chaque formation suivie en métropole et chaque intervention d'un expert extérieur.

| Contrainte | Conséquence | Réponse possible |
|---|---|---|
| Vivier local restreint | Postes vacants durablement | Formation interne, alternance |
| Concurrence et télétravail | Départs après formation | Parcours, projets, reconnaissance |
| Décalage de 5 à 6 heures | Support métropolitain fermé l'après-midi | Contrats couvrant les heures locales |
| Éloignement | Interventions sur site lentes et coûteuses | Compétences locales, procédures préparées |
| Saison cyclonique | Déplacements impossibles, équipes mobilisées | Binômes, documentation, télétravail préparé |
| Équipes de petite taille | Dépendance à une personne | Suppléance, mutualisation territoriale |

Plusieurs réponses se combinent. Faire grandir les compétences en interne est souvent plus réaliste que recruter un expert : un technicien motivé, accompagné par un parcours de formation financé et un tuteur, devient en deux ou trois ans un ingénieur sécurité qui connaît l'établissement ; les partenariats avec l'université et les formations techniques locales ouvrent la voie de l'alternance. La mutualisation territoriale permet de proposer des postes à temps plein, plus attractifs que des fractions de postes dispersées. Le décalage horaire doit être traité dans les contrats : un service de surveillance ou un support ouvert de 9 h à 18 h à Paris ne couvre que la matinée martiniquaise, et une alerte de l'après-midi local tombe dans un vide que seule une couverture permanente, ou une astreinte locale outillée, peut combler. Documentation des procédures et suppléance systématique réduisent enfin la dépendance à quelques personnes, première vulnérabilité d'une petite équipe isolée.

**Scénario fictif — Mangot-Vulcin.** Dans ce scénario, le site dispose d'un correspondant sécurité à 30 % et s'appuie sur un RSSI mutualisé à l'échelle d'un groupement fictif. Un jeudi de février, le CERT-FR publie à 16 h, heure de Paris, une alerte sur une vulnérabilité activement exploitée dans un type de passerelle d'accès distant ; il est 11 h en Martinique. À 11 h 20, le croisement avec l'inventaire signale que la passerelle des équipes mobiles de psychiatrie, utilisée lors des visites à domicile, est concernée. À 12 h, le RSSI qualifie : actif exposé, vulnérabilité exploitée, délai cible de 24 à 72 heures. Le support du constructeur ferme à 18 h heure de Paris, soit 13 h localement : la version corrigée et la procédure sont confirmées avant cette heure. À 14 h, l'administrateur, le directeur de garde et le cadre des équipes mobiles retiennent une intervention à 19 h, après le retour des équipes ; le correspondant fait préparer des fiches papier pour les visites du lendemain, au cas où. Le correctif est appliqué à 19 h 40, les journaux des quatorze derniers jours sont examinés sans anomalie, et l'alerte est close à 21 h dans le registre de veille. Le point de veille suivant retient deux leçons : l'inventaire à jour a fait gagner une demi-journée, et le contrat de support doit couvrir les heures ouvrées locales.

### Erreurs fréquentes et liste de contrôle

#### Erreurs fréquentes

- **Mutualiser la responsabilité** — Croire que le RSSI de GHT ou le GRADeS porte le risque d'un établissement ; chaque directeur reste responsable de son établissement.
- **Réseau sans correspondants** — Une fonction de groupement sans relais locaux désignés et dotés de temps ne voit ni les usages ni les incidents.
- **Mille-feuille sans carte** — Multiplier les structures d'appui sans indiquer qui appeler, pour quoi et à quelle heure.
- **Veille sans inventaire** — Lire des alertes sans savoir quels produits et quelles versions sont installés revient à ne rien filtrer.
- **Formation sans fidélisation** — Financer des certifications sans parcours ni perspectives prépare le départ des personnes formées.
- **Contrats à l'heure de Paris** — Souscrire une surveillance ou un support qui ne couvre pas les heures locales laisse l'établissement seul l'après-midi et la nuit.

#### Liste de contrôle

- [ ] Le modèle d'organisation de la sécurité dans le GHT est formalisé, et chaque établissement a un correspondant désigné avec du temps réservé.
- [ ] La convention du groupement précise qui valide la politique, qui accepte les risques communs et qui signale les incidents.
- [ ] Une carte des appuis (GHT, GRADeS, ARS, CERT Santé, prestataires) est à jour et imprimée dans le classeur de crise.
- [ ] La liste des sources de veille est courte, nominative et rattachée à un inventaire des produits et versions.
- [ ] Chaque alerte pertinente est tracée jusqu'à sa décision et à sa clôture, avec des délais mesurés.
- [ ] Un plan de formation pluriannuel couvre RSSI, administrateurs, correspondants et direction.
- [ ] Les contrats de surveillance et de support couvrent les heures locales et prévoient l'astreinte.
- [ ] Chaque compétence critique dispose d'un suppléant formé.

### En résumé

- La mutualisation répond à la rareté et au coût des compétences et des outils, mais elle partage des moyens, jamais des responsabilités.
- Le principe de subsidiarité guide le partage : expertise, surveillance et investigation au niveau mutualisé, sensibilisation et continuité au plus près des services.
- Dans un GHT, le modèle en réseau associe une équipe de groupement et des correspondants locaux dotés de temps, de formation et d'une lettre de mission.
- GCS, GRADeS, CSIRT régionaux et centrales d'achat complètent le GHT ; une carte des appuis indique qui appeler pour chaque besoin.
- Les structures de coopération s'empilent et dépendent en partie de financements temporaires dont la pérennité doit être anticipée.
- Une veille utile choisit peu de sources, les croise avec l'inventaire, décide, trace et mesure ses délais.
- Formations, congrès et exercices forment la filière ; chaque participation doit produire des actions concrètes pour l'établissement.
- En territoire insulaire, formation interne, mutualisation territoriale, contrats adaptés au décalage horaire et suppléance systématique compensent la rareté des profils.
