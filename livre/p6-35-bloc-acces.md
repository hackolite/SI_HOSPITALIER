## Le bloc d'accès et les accès extérieurs

Le bloc d'accès regroupe tout ce qui sépare le système d'information de l'établissement du reste du monde : liens opérateurs, pare-feu, zones démilitarisées, proxys, relais de messagerie, services publiés, passerelles d'accès distant et bastions. Par lui passent les téléservices nationaux, les courriels, la téléradiologie, les connexions des médecins d'astreinte et les interventions des éditeurs ; par lui entrent aussi la plupart des attaquants. Ce chapitre traite le bloc d'accès comme un projet : enjeux, cadrage, préparation, composants, cadre juridique, opérateurs en contexte insulaire, accès extérieurs, coûts, externalisation et GHT. Le cloisonnement interne relève du {{ch:securite-reseau}}, les comptes à privilèges du {{ch:iam}}.

### Contexte et enjeux

Au début des années 2000, la frontière d'un hôpital tenait en un lien Internet de quelques mégabits, un pare-feu et un relais de messagerie. Elle porte aujourd'hui des dizaines de flux vitaux : le dossier patient interroge le téléservice INSi, les documents partent vers le DMP, les comptes rendus circulent par MSSanté, les professionnels s'authentifient par Pro Santé Connect, la téléradiologie de nuit interprète les examens à distance, la téléphonie passe par des liaisons SIP et une part croissante des applications de gestion est consommée en SaaS. La frontière ne s'est pas dissoute : elle s'est démultipliée, et chaque point de passage est à la fois une dépendance et une porte d'entrée.

Les retours d'expérience publiés sur les attaques contre des établissements de santé convergent sur quelques vecteurs initiaux : vulnérabilité d'un équipement exposé (passerelle VPN, pare-feu, messagerie), identifiants volés réutilisés sur un accès distant sans second facteur, rebond depuis un prestataire disposant d'un accès permanent, hameçonnage. Entre la publication d'une vulnérabilité critique sur un équipement de bordure et son exploitation de masse, il s'écoule désormais quelques jours, parfois quelques heures, ce qui impose un circuit de correction d'urgence distinct du cycle mensuel. L'enjeu est triple : disponibilité, car une coupure arrête messagerie sécurisée, téléservices et applications hébergées ; confidentialité et intégrité, car c'est là qu'on empêche encore une exfiltration ou une prise de contrôle ; preuve, car les journaux de la frontière permettent de reconstituer une intrusion s'ils ont été conservés et horodatés.

| Flux | Exemples hospitaliers | Risque dominant |
|---|---|---|
| Sortant, navigation | Postes de soins, bureautique | Téléchargement piégé, exfiltration |
| Sortant, applicatif | DMP, INSi, SaaS, mises à jour | Rupture de service, rebond |
| Entrant, service publié | Portail patient, webmail, visio | Exploitation de vulnérabilité |
| Entrant, accès distant | Télétravail, astreintes | Vol d'identifiants |
| Entrant, tiers | Télémaintenance, téléradiologie | Compromission du prestataire |
| Messagerie | Courriel, MSSanté | Hameçonnage, usurpation |

### Cadrer : périmètre, acteurs et gouvernance

Le premier piège consiste à réduire le bloc d'accès au pare-feu Internet. Le périmètre comprend toutes les interconnexions avec un réseau non maîtrisé : liens principal et de secours, réseau du GHT, liaisons avec le laboratoire ou la téléradiologie, connexions sortantes des dispositifs médicaux vers leurs fabricants, routeurs cellulaires posés par un prestataire « pour dépanner », accès distants, services publiés et messagerie. Une interconnexion non inventoriée est une interconnexion non protégée.

Les parties prenantes dépassent la DSI : le RSSI fixe les règles et instruit les dérogations, l'équipe réseau conçoit et exploite, le DPO éclaire journalisation et inspection des flux, la direction des ressources humaines porte la charte et le télétravail, le biomédical et les services techniques détiennent les contrats de maintenance de leurs équipements, les métiers possèdent les services publiés, la direction arbitre les risques résiduels. La gouvernance tient en une règle : aucune ouverture de flux sans demande tracée, propriétaire, justification, avis du RSSI et date de revue (R : réalise, A : approuve, C : consulté, I : informé).

| Activité | DSI réseau | RSSI | Métier ou biomédical | Direction |
|---|---|---|---|---|
| Politique de filtrage | R | A | C | I |
| Demande d'ouverture de flux | R | C | A | — |
| Dérogation à la politique | C | R | C | A |
| Comptes de télémaintenance | R | C | A | — |
| Revue annuelle des règles | R | A | C | I |

### Préparer : inventaires, politique et cible

Pour un établissement de la taille du CHA, la phase préparatoire mobilise couramment deux à trois mois d'un ingénieur réseau et sécurité. Elle doit produire des inventaires vérifiés, pas des déclarations.

#### Inventorier et analyser l'existant

Partir des contrats, du catalogue des services numériques, des dossiers de mise en production et du registre des décisions d'ouverture. Pour chaque service, rapprocher le responsable métier, le propriétaire technique, l'opérateur et l'échéance de la prochaine revue. Le périmètre comprend les prestations gérées en dehors de la DSI : par exemple, une plateforme de rendez-vous achetée par une direction de pôle. Un service sans responsable identifié doit être attribué à un arbitre avant toute décision de maintien ou de retrait.

> **ASTUCE** — Rapprocher le calendrier de renouvellement des contrats de celui des certificats et des revues d'accès. Une migration ne clôt le dossier d'un fournisseur que lorsque les responsabilités de l'ancien et du nouveau titulaire sont explicitement transférées.

#### Écrire la politique et la trajectoire

La politique de filtrage énonce des principes vérifiables : tout flux non autorisé est interdit, en entrée comme en sortie ; aucun flux direct d'Internet vers l'interne ; les serveurs ne sortent que par un proxy, vers des destinations nommées ; l'administration des équipements de sécurité se fait depuis une zone dédiée ; chaque règle porte un identifiant de demande, un propriétaire et une date de revue ; les dérogations sont temporaires et compensées. La trajectoire distingue les mesures immédiates (second facteur sur les accès distants, fermeture des services obsolètes, désactivation des comptes dormants), les chantiers de quelques mois (bastion, refonte de la DMZ, filtrage sortant) et les évolutions structurantes (redondance des liens, inspection TLS, convergence GHT). Livrables : inventaire des interconnexions, matrice des flux de frontière, politique approuvée, architecture cible, plan de migration, registre des dérogations.

### Les composants de base

Cinq composants forment le socle. Leur efficacité tient à la rigueur de leur exploitation bien plus qu'au choix d'un produit.

- **Pare-feu périmétrique** — À états, souvent de nouvelle génération (identification des applications et des utilisateurs, prévention d'intrusion), déployé en paire haute disponibilité dont la bascule est testée. Trois points font la différence : un filtrage sortant aussi travaillé que l'entrant, une interface d'administration jamais joignable depuis Internet, des correctifs appliqués dans les jours qui suivent un avis critique.
- **Zone démilitarisée** — Elle héberge relais, reverse proxy et passerelles. Sa règle d'or est l'asymétrie : un serveur de DMZ n'initie vers l'interne que des flux précis, jamais avec un compte à privilèges de l'annuaire principal. Distinguer DMZ publique, DMZ partenaires et DMZ d'accès distants est un bon compromis ; la double barrière de deux technologies différentes renforce la défense mais double l'administration.
- **Proxy et filtrage web** — Il applique catégories, réputation et blocage des exécutables, associe chaque requête à un utilisateur s'il est authentifiant, et reste le seul chemin des serveurs vers leurs sites de mises à jour. Sa catégorisation s'ajuste au métier : forums de patients ou réseaux sociaux peuvent servir une équipe de psychiatrie qui accompagne la réinsertion.
- **Relais de messagerie et antispam** — Il filtre spam, codes malveillants, pièces jointes et liens. SPF, DKIM et DMARC luttent contre l'usurpation : un domaine hospitalier en DMARC d'observation permet à quiconque d'écrire en son nom à des fournisseurs, scénario classique de fraude au changement de coordonnées bancaires.
- **Reverse proxy** — Il publie portail patient, webmail ou accès des médecins correspondants sans exposer les serveurs, termine TLS, peut exiger une authentification forte avant que la requête n'atteigne l'application et centralise les journaux d'accès.

| Composant | Fonction | Vigilance d'exploitation |
|---|---|---|
| Pare-feu périmétrique | Filtrer entrées et sorties | Filtrage sortant, correctifs |
| Zone démilitarisée | Isoler les services exposés | Asymétrie des flux |
| Proxy web | Contrôler la navigation | Liste blanche des serveurs |
| Relais de messagerie | Filtrer le courriel | DMARC, pièces jointes |
| Reverse proxy | Publier sans exposer | Préauthentification forte |

### Les éléments additionnels

Quatre dispositifs renforcent le socle sans le remplacer ; aucun ne se justifie tant que celui-ci n'est pas correctement exploité.

Le pare-feu applicatif web (WAF) inspecte le contenu des requêtes vers les applications publiées et bloque injections, inclusions de fichiers et scripts intersites ; ModSecurity associé au jeu de règles OWASP CRS en est la référence ouverte. Il protège surtout les applications que l'établissement ne peut pas corriger lui-même, comme un portail de rendez-vous d'éditeur, et se déploie d'abord en mode détection pour éliminer les faux positifs. Le bac à sable exécute pièces jointes et téléchargements dans un environnement instrumenté avant de les délivrer ; il détecte des codes inconnus des signatures au prix de quelques minutes de délai. À l'hôpital, la question décisive est le lieu d'analyse : un bac à sable en ligne reçoit comptes rendus et ordonnances, ce qui s'instruit avec le DPO (contrat, localisation, conservation des échantillons). Le DNS filtrant refuse de résoudre les domaines malveillants connus, à partir de listes de réputation chargées en zones de politique (RPZ) ; il coupe à faible coût une grande partie des communications malveillantes, à condition que le pare-feu interdise le DNS sortant direct et les résolveurs publics de DNS sur HTTPS.

L'inspection TLS, enfin, fait terminer les connexions chiffrées par le proxy, qui présente au poste un certificat émis à la volée par une autorité interne. Ses limites sont de quatre ordres. Techniques : les applications qui épinglent leur certificat ou exigent un certificat client cessent de fonctionner, ce qui concerne notamment les authentifications par carte CPS, à exclure explicitement. Sécuritaires : le proxy concentre tout le trafic en clair et, s'il valide mal les certificats des sites, dégrade la sécurité. Juridiques : l'interception touche aux correspondances et aux données personnelles des agents, d'où information, proportionnalité et exclusions (banque, santé personnelle, services publics). Économiques : la capacité des équipements chute dans une proportion à vérifier auprès du constructeur.

> **ATTENTION** — Une inspection TLS déployée sans exclusions validées par le DPO, sans information des agents et sans contrôle de la validation des certificats par le proxy crée plus de risques qu'elle n'en traite. Partez des recommandations de l'ANSSI sur l'analyse des flux HTTPS, pas de la configuration par défaut de l'équipement.

| Élément | Apport | Limite principale |
|---|---|---|
| WAF | Bloque les attaques web connues | Faux positifs |
| Bac à sable | Détecte des codes inconnus | Délai, analyse externalisée |
| DNS filtrant | Coupe les communications malveillantes | Contournement à interdire |
| Inspection TLS | Rend le contenu analysable | Droit, charge, ruptures |

### Le cadre juridique de la frontière

L'établissement fournit à la frontière un accès à des tiers, y observe les usages de ses agents et y conserve des traces. Le cadre général est exposé au {{ch:cadre-juridique}} ; les conséquences pratiques suivantes se valident avec le juriste et le DPO.

#### Accès Internet des patients et des visiteurs

L'accès Internet des usagers est devenu une attente forte ; en psychiatrie, où les séjours durent parfois des semaines, il conditionne le maintien des liens familiaux, sociaux et administratifs. Ce réseau est totalement séparé du SIH : aucun routage vers l'interne, adresse publique distincte, isolation entre clients. L'établissement qui offre une connexion au public, même gratuitement, peut se voir appliquer certaines obligations que le Code des postes et des communications électroniques (CPCE) impose aux opérateurs ; le Code de la propriété intellectuelle l'oblige aussi à veiller à ce que son accès ne serve pas à la contrefaçon. Restreindre l'accès d'un patient relève d'une décision médicale individuelle, motivée et tracée, jamais d'un réglage appliqué à toute une unité ; un filtrage adapté se justifie en revanche dans les unités accueillant des mineurs.

#### Conservation des données de connexion

Ce régime a été profondément remanié après plusieurs décisions de la Cour de justice de l'Union européenne et du Conseil d'État en 2020 et 2021, puis par des textes ultérieurs. Le principe pratique : conserver les données d'identification des connexions (attribution d'adresse, horodatage, identifiant de session) pour les durées prévues, jamais le contenu des communications, et organiser la réponse aux réquisitions judiciaires (réception, extraction, validation). Catégories et durées sont à vérifier dans la version en vigueur avant tout paramétrage.

#### Filtrage, contrôle de l'usage et information

L'employeur peut filtrer et journaliser la navigation de ses agents pour des finalités de sécurité, si le dispositif est proportionné, prévu par une charte opposable, présenté aux instances représentatives (le comité social d'établissement dans la fonction publique hospitalière) et connu de chacun. La CNIL recommande en principe de conserver ces journaux de six mois à un an. Le contrôle individuel intervient sur un soupçon étayé ou un incident, selon une procédure écrite associant RSSI, ressources humaines et DPO ; la jurisprudence protège les correspondances identifiées comme privées (arrêt Nikon de 2001), et le statut des agents publics ajoute ses propres obligations. L'information conditionne la licéité de l'ensemble : conditions d'utilisation et mention prévue par l'article 13 du RGPD sur le portail captif du Wi-Fi public, note aux agents sur la journalisation et l'éventuelle inspection TLS, inscription au registre des traitements (proxy, Wi-Fi public, bastion), clause informant les prestataires de l'enregistrement de leurs sessions.

### La DSI et ses fournisseurs d'accès

L'établissement dépend de ses liens pour l'identité nationale de santé, la messagerie sécurisée, les applications hébergées, la téléradiologie et souvent la téléphonie : le lien Internet est un composant critique. Une redondance sérieuse combine deux opérateurs, deux adductions physiques entrant par des chemins séparés et deux équipements de terminaison. La bascule active-passive est simple mais change l'adresse publique ; le routage dynamique (BGP) avec des adresses propres à l'établissement ou au GHT est plus robuste mais plus exigeant. Le contrat fixe garantie de temps de rétablissement, horaires de support et pénalités ; la supervision mesure la disponibilité réelle, indépendamment des rapports de l'opérateur.

En Martinique, la connectivité extérieure repose sur un nombre limité de câbles sous-marins et de points d'atterrissement : deux opérateurs peuvent emprunter le même câble, et la redondance contractuelle n'est alors pas physique. Exigez la description des chemins jusqu'au câble et inscrivez-la au contrat. Un secours satellitaire, géostationnaire (latence de l'ordre de 600 ms aller-retour) ou en orbite basse, maintient les flux vitaux avec une capacité qui impose de prioriser téléservices, MSSanté, téléradiologie et astreintes. Un cyclone ou un séisme peuvent dégrader en même temps l'énergie, les infrastructures des opérateurs et l'accès aux locaux techniques. La latence vers la métropole, de l'ordre de la centaine de millisecondes, pénalise les applications hébergées loin, et un support qui ferme à 18 heures à Paris ferme à 12 ou 13 heures à Fort-de-France. D'où un principe de survie locale : authentification, résolution de noms, horloge et applications de soins indispensables fonctionnent sans liaison extérieure, scénario à intégrer au {{ch:pca-pra}}.

| Option | Couvre | Ne couvre pas | Coût relatif |
|---|---|---|---|
| Deux liens, un opérateur | Panne d'équipement | Panne de l'opérateur | Faible |
| Deux opérateurs, même chemin | Défaillance logique | Coupure physique commune | Moyen |
| Deux opérateurs, chemins séparés | Pannes terrestres | Câbles sous-marins coupés | Élevé |
| Secours satellitaire | Isolement de l'île | Débit, latence | Modéré |

### Les accès extérieurs

Les accès extérieurs sont les points d'entrée les plus convoités, car ils délivrent directement une identité valide dans le SI.

#### Télétravail et nomadisme

Le télétravail des fonctions administratives, encadré dans la fonction publique par un décret de 2016 modifié depuis, s'est généralisé après 2020 ; s'y ajoutent les médecins d'astreinte qui consultent le PACS ou le dossier depuis leur domicile et les équipes mobiles. Le socle est constant : terminal fourni et géré par l'établissement (ou, pour un terminal personnel, simple bureau virtuel sans transfert de fichiers), passerelle exigeant un second facteur, contrôle de conformité du poste avant ouverture du tunnel, droits limités aux besoins de la fonction. Le tunnel complet simplifie le contrôle mais charge les liens ; le tunnel partiel les soulage mais expose le poste directement à Internet. Les approches dites ZTNA, qui ouvrent l'accès application par application plutôt qu'au réseau entier, réduisent la surface exposée. Dans tous les cas, la passerelle est l'équipement le plus exposé de l'établissement : elle se corrige sans délai et se surveille en permanence.

#### Télémaintenance des éditeurs et des fabricants

Un établissement de taille moyenne travaille avec plusieurs dizaines d'éditeurs et de fabricants qui interviennent à distance : dossier patient, laboratoire, PACS, automates, monitorage, gestion technique du bâtiment, ascenseurs. L'héritage est souvent préoccupant : comptes VPN permanents partagés par une équipe de support, outils de prise en main joignables en permanence, modems cellulaires, mots de passe identiques chez tous les clients d'un fabricant. La cible tient en six règles : un compte nominatif par intervenant, jamais par société ; un second facteur ; un passage obligé par le bastion ; une ouverture à la demande, liée à un ticket et limitée dans le temps ; l'enregistrement des sessions ; une revue trimestrielle. Les guides pratiques de la PGSSI-S consacrés aux interventions à distance fournissent une base (titre et version à vérifier). Le contrat reprend ces exigences, les obligations de sous-traitant de l'article 28 du RGPD, le signalement sans délai d'un incident chez le prestataire et l'interdiction de toute connexion hors du canal convenu. Certains dispositifs médicaux initient eux-mêmes des connexions sortantes vers la plateforme de leur fabricant : ces flux s'autorisent au cas par cas, vers des destinations documentées, et leur coupure se décide avec le biomédical.

Les interconnexions avec les partenaires (laboratoire sous-traitant, téléradiologie, établissement voisin) passent par un tunnel chiffré entre deux pare-feu, filtré des deux côtés, aboutissant en DMZ partenaires. Chacune fait l'objet d'une convention : flux autorisés, contacts d'astreinte, notification des incidents et surtout clause de suspension, qui permet de couper le lien sans négociation si le partenaire est compromis.

#### Le bastion, point de passage obligé

Le bastion est un proxy d'administration : l'intervenant s'y authentifie, choisit une cible autorisée, et le bastion ouvre la session (RDP, SSH, interface web) en injectant un secret que l'intervenant ne voit jamais. Il apporte authentification forte centralisée, autorisation fine (qui, vers quoi, quand), coffre de secrets avec rotation, enregistrement des sessions, alerte et coupure en temps réel. Il sert aux prestataires comme aux administrateurs internes, conformément aux recommandations de l'ANSSI sur l'administration sécurisée, et devient lui-même un actif critique : zone dédiée, administration distincte, sauvegarde du coffre, procédure d'accès d'urgence. Des briques ouvertes existent, comme Apache Guacamole, mais un bastion complet suppose généralement un produit spécialisé. La revue des comptes d'accès distant se prête à l'automatisation : le script suivant lit un export CSV du bastion et signale les anomalies à traiter lors de la revue trimestrielle.

```python
import csv
import io
from datetime import date

EXPORT = """compte,nominatif,mfa,bastion,expiration,dernier_acces
ext-pacs-jdupont,oui,oui,oui,2027-03-31,2026-12-01
ext-sgl-support,non,non,non,,2025-06-14
ext-pse-mmartin,oui,oui,oui,2026-12-14,2026-12-10
"""


def anomalies(ligne: dict[str, str], jour: date, inactivite_max: int) -> list[str]:
    motifs: list[str] = []
    if ligne["nominatif"] != "oui":
        motifs.append("compte partagé")
    if ligne["mfa"] != "oui":
        motifs.append("pas de second facteur")
    if ligne["bastion"] != "oui":
        motifs.append("accès hors bastion")
    if not ligne["expiration"]:
        motifs.append("aucune date d'expiration")
    elif date.fromisoformat(ligne["expiration"]) < jour:
        motifs.append("autorisation expirée, compte actif")
    inactif = (jour - date.fromisoformat(ligne["dernier_acces"])).days
    if inactif > inactivite_max:
        motifs.append(f"inactif depuis {inactif} jours")
    return motifs


def auditer(export: str, jour: date, inactivite_max: int = 90) -> dict[str, list[str]]:
    resultat: dict[str, list[str]] = {}
    for ligne in csv.DictReader(io.StringIO(export)):
        motifs = anomalies(ligne, jour, inactivite_max)
        if motifs:
            resultat[ligne["compte"]] = motifs
    return resultat


if __name__ == "__main__":
    for compte, motifs in auditer(EXPORT, date(2026, 12, 15)).items():
        print(f"{compte} : {', '.join(motifs)}")
```

Sur l'export d'exemple, le script signale le compte de support de l'éditeur de laboratoire (partagé, sans second facteur, hors bastion, sans expiration, inactif depuis 549 jours) et le compte du fabricant dont l'autorisation a expiré la veille.

> **ASTUCE** — Désactivez par défaut les comptes de télémaintenance et ouvrez-les pour quelques heures sur demande tracée, validée par le référent interne. Ce seul changement supprime l'essentiel de l'exposition liée aux prestataires.

### Coûts, externalisation et dimension GHT

#### Ordres de grandeur financiers

Les montants suivants concernent un établissement MCO fictif de 650 lits et environ 2 500 postes. Ils sont indicatifs et à recaler sur devis : les prix varient selon les volumes, les centrales d'achat et le surcoût insulaire.

| Poste | Investissement | Fonctionnement annuel |
|---|---|---|
| Paire de pare-feu de nouvelle génération | 40 à 100 k€ | 15 à 35 k€ |
| Proxy, messagerie, bac à sable | 5 à 60 k€ | 30 à 80 k€ |
| Reverse proxy et WAF | 10 à 40 k€ | 5 à 15 k€ |
| Bastion d'administration | 30 à 90 k€ | 8 à 25 k€ |
| Liens redondants et secours satellitaire | 5 à 20 k€ | 15 à 40 k€ |
| Exploitation | — | 0,5 à 1,5 ETP |

Sur cinq ans, personnel compris, l'enveloppe se situe entre 0,6 et 1,8 M€ environ selon l'ambition et le degré d'externalisation, à comparer au coût d'une crise majeure, qui se chiffre couramment en millions d'euros et en mois de fonctionnement dégradé (voir {{ch:aspects-financiers-securite}}).

#### Externaliser sans perdre la main

Exploitation des pare-feu par un infogérant, filtrage web et accès distant en service en ligne (offres dites SSE ou SASE), sécurité de la messagerie, surveillance par un SOC : l'externalisation apporte compétences rares et exploitation continue, mais déplace la difficulté vers le contrat. Cinq questions structurent l'instruction. Qui peut modifier une règle à 3 heures du matin ? Quel délai pour un changement standard et pour une urgence ? Où sont stockés les journaux, combien de temps, et l'établissement peut-il les obtenir en crise ou sur réquisition ? Quels contenus en clair voit le prestataire, en particulier s'il inspecte le TLS, ce qui pose la question de l'hébergement des données de santé et des transferts hors de l'Union (voir {{ch:hebergement-hds-cloud}}) ? Comment sortir du service, configuration comprise ? L'externalisation ne transfère pas la responsabilité : l'établissement reste responsable de traitement et comptable de sa politique de filtrage (voir {{ch:domaines-connexes}}).

#### Le bloc d'accès à l'échelle du GHT

La convergence des SI de GHT pousse à mutualiser la frontière. La sortie unique à l'établissement support offre une politique homogène, des compétences concentrées et une vision unique pour la détection ; elle crée un point de défaillance unique, une latence accrue pour les sites éloignés et un risque de propagation si la frontière commune est compromise. Les sorties locales indépendantes préservent l'autonomie mais multiplient configurations hétérogènes et angles morts. Le modèle hybride, souvent le plus réaliste, associe politique et console communes, sorties locales garantissant la survie de chaque site et SOC partagé, sous une convention qui précise qui décide des règles, qui les applique et qui répond d'un incident. Pour un établissement de santé mentale membre, le Wi-Fi des patients en séjour long et la dispersion des structures extrahospitalières pèsent dans le choix.

Voir aussi le {{ch:ght}} pour l'arbitrage entre responsabilités locales et communes.

### Mise en œuvre : scénario, erreurs et contrôle

#### Un scénario au CHA

**Scénario fictif.** Au CHA, la revue préparatoire du bloc d'accès produit trois constats. Vu de l'extérieur, 31 services sont joignables, dont un ancien webmail non corrigé depuis deux ans et une interface d'administration de pare-feu. Vu de l'intérieur, la passerelle VPN compte 74 comptes de prestataires, dont 29 inutilisés depuis plus d'un an et 12 partagés ; aucun n'exige de second facteur. Sur le terrain, l'ingénieur biomédical et le RSSI découvrent un routeur 4G raccordé à un automate de biologie. Le comité de sécurité arbitre trois vagues. En trente jours : fermeture du webmail et de l'interface d'administration, désactivation des comptes dormants, second facteur sur la passerelle. En six mois : bastion, comptes nominatifs ouverts à la demande, retrait du routeur 4G avec l'accord du fournisseur, avenants aux contrats. En douze mois : filtrage sortant des serveurs, DMARC en mode rejet, second opérateur au chemin physique distinct, secours satellitaire testé lors de l'exercice cyclonique. Un an plus tard, 9 services restent exposés, les 38 comptes de prestataires restants sont nominatifs et ouverts en moyenne onze heures par mois, et le pare-feu est passé de 1 140 à 420 règles. Le principal point de friction n'a pas été technique : deux fournisseurs ont d'abord refusé le bastion, avant qu'un avenant appuyé sur la clause de sécurité du marché ne règle la question.

#### Erreurs fréquentes

- **Le filtrage sortant oublié** — Des serveurs qui joignent librement Internet offrent à un attaquant son canal de commande et d'exfiltration.
- **L'administration exposée** — Une interface d'administration joignable depuis Internet est l'une des premières cibles des campagnes automatisées.
- **Les comptes de prestataires permanents** — Partagés et jamais revus, ils alignent la sécurité de l'établissement sur celle du plus faible de ses fournisseurs.
- **La redondance de façade** — Deux opérateurs sur le même câble ne protègent pas d'une coupure physique.
- **L'inspection TLS sans cadre** — Elle casse des usages, expose des données personnelles et crée une cible de grande valeur.
- **La dépendance cachée à Internet** — Une authentification ou une application vitale hébergée à l'extérieur, sans mode déconnecté, transforme une coupure en arrêt des soins.

#### Liste de contrôle

- [ ] Inventaire des interconnexions vérifié sur le terrain, routeurs cellulaires compris.
- [ ] Balayage externe des adresses publiques réalisé depuis moins de trois mois.
- [ ] Politique de filtrage approuvée, en entrée et en sortie, avec circuit de dérogation.
- [ ] Aucune interface d'administration joignable depuis Internet.
- [ ] Second facteur sur la totalité des accès distants.
- [ ] Accès de prestataires nominatifs, ouverts à la demande, par le bastion, enregistrés.
- [ ] SPF, DKIM et DMARC en mode rejet sur les domaines de l'établissement.
- [ ] Deux opérateurs aux chemins physiques documentés et distincts, secours testé.
- [ ] Journaux de frontière centralisés, horodatés, conservés selon une durée validée par le DPO.

### En résumé

- Le bloc d'accès couvre toutes les interconnexions avec l'extérieur, pas seulement le pare-feu Internet ; son inventaire se vérifie sur le terrain.
- Toute ouverture de flux est une décision tracée, avec propriétaire, justification et date de revue ; le filtrage sortant compte autant que l'entrant.
- Pare-feu, DMZ, proxy, relais de messagerie et reverse proxy forment le socle ; WAF, bac à sable, DNS filtrant et inspection TLS le complètent, chacun avec ses limites.
- Wi-Fi public, journalisation des usages et inspection TLS exigent un cadre juridique explicite : charte, information, proportionnalité, durées de conservation.
- En territoire insulaire, la redondance des liens se vérifie jusqu'au câble sous-marin, et les services vitaux doivent survivre à l'isolement.
- Les accès distants exigent tous un second facteur ; ceux des prestataires sont nominatifs, temporaires, enregistrés et canalisés par un bastion.
- Externaliser ou mutualiser au niveau du GHT apporte compétences et cohérence, sans transférer la responsabilité de l'établissement.
