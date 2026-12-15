## Chiffrer en pratique

Les algorithmes ont été présentés au {{ch:cryptographie}} ; ce chapitre traite de leur mise en œuvre dans un établissement de santé. Chiffrer un disque, une base ou un flux est devenu techniquement simple : les systèmes d'exploitation, les bases de données, les baies de stockage et les protocoles réseau intègrent tous le chiffrement. La difficulté s'est déplacée vers trois questions : contre quoi chiffre-t-on, réellement, dans chaque cas ? Qui détient les clés et comment les retrouve-t-on le jour où l'on en a besoin ? Que se passe-t-il quand le chiffrement devient lui-même une cause d'indisponibilité ? Un hôpital qui chiffre tous ses postes sans séquestre fiable des clés de recouvrement a remplacé un risque de fuite par un risque de perte de données.

### Contexte et enjeux

Les cas qui justifient le chiffrement sont concrets. Un ordinateur portable d'une équipe mobile est volé dans un véhicule avec, dans son cache, les dossiers de plusieurs dizaines de patients. Une clé USB contenant un export de résultats est oubliée dans une salle de réunion. Un disque défectueux d'une baie de stockage part en échange standard chez le constructeur. Une bande de sauvegarde est perdue lors de son transfert vers le site distant. Un flux HL7 circule en clair sur une liaison opérateur partagée. Un compte rendu part par courriel ordinaire vers la boîte personnelle d'un médecin traitant. Dans chacun de ces cas, des données de santé, catégorie particulière au sens de l'article 9 du RGPD, quittent le périmètre de maîtrise de l'établissement.

Le RGPD cite expressément le chiffrement parmi les mesures de sécurité appropriées (article 32). Il en tire une conséquence pratique majeure : lorsqu'une violation porte sur des données rendues incompréhensibles par un chiffrement dont la clé n'a pas été compromise, la communication aux personnes concernées n'est pas exigée (article 34, paragraphe 3, point a). La notification à la CNIL prévue par l'article 33 peut également ne pas être due si la violation n'est pas susceptible d'engendrer un risque, mais l'incident doit dans tous les cas être documenté dans le registre interne des violations. Entre un portable chiffré et un portable en clair, la différence se mesure donc aussi en courriers aux patients, en exposition médiatique et en risque de sanction.

Le chiffrement a cependant des limites qu'il faut énoncer clairement aux décideurs. Il protège les données au repos contre la perte ou le vol du support, et les données en transit contre l'écoute ; il ne protège pas contre un utilisateur légitime ou un attaquant qui a usurpé son compte, puisque pour eux les données sont déchiffrées de manière transparente. Il ne protège pas non plus contre un rançongiciel : celui-ci agit depuis un système en fonctionnement, où les volumes sont déverrouillés, et chiffre à nouveau des données déjà chiffrées avec ses propres clés. Certains attaquants détournent même les outils de chiffrement natifs des systèmes d'exploitation pour verrouiller les disques des serveurs.

| Menace | Le chiffrement protège-t-il ? | Condition |
|---|---|---|
| Vol ou perte d'un portable ou d'un support | Oui | Machine éteinte ou en hibernation, clé non stockée avec |
| Disque remplacé ou recyclé | Oui | Clé conservée hors du disque |
| Écoute d'un flux réseau | Oui | Protocole et certificats correctement configurés |
| Compte utilisateur usurpé | Non | Les données sont déchiffrées pour l'usurpateur |
| Rançongiciel | Non | Les volumes sont ouverts sur un système actif |
| Administrateur malveillant du système | Rarement | Seulement si la clé lui échappe (chiffrement applicatif) |

> **NOTE** — Chiffrer n'est pas pseudonymiser. Une base chiffrée reste une base de données de santé directement identifiantes pour quiconque détient la clé ; la pseudonymisation, elle, transforme les données elles-mêmes et répond à d'autres usages, comme la recherche ou le pilotage.

### Objectifs

Le programme de chiffrement d'un établissement poursuit cinq objectifs, chacun mesuré par un indicateur. Premier objectif : aucun terminal mobile ni support amovible ne contient de données de santé en clair (part des portables et supports chiffrés, cible 100 %). Deuxième : les données au repos dans les centres de données et chez les hébergeurs sont protégées contre la perte ou la récupération des supports physiques (part des volumes et bases chiffrés). Troisième : aucun flux de données de santé ne circule en clair sur un réseau que l'établissement ne maîtrise pas, et les flux internes en clair sont recensés et confinés (part des flux de la matrice chiffrés, voir {{ch:securite-reseau}}). Quatrième : toute clé dont la perte rendrait des données inaccessibles est séquestrée, et sa restauration est testée (part des clés séquestrées, date du dernier test de recouvrement). Cinquième : les algorithmes et les certificats restent conformes à l'état de l'art et aucun certificat n'expire par surprise (nombre de certificats expirés en production sur l'année, cible zéro).

### Chiffrer les postes, les mobiles et les supports

Le chiffrement intégral du disque est la mesure la plus rentable. Les systèmes d'exploitation l'intègrent : BitLocker sous Windows, FileVault sous macOS, LUKS sous Linux. Sur les postes Windows, BitLocker s'appuie sur la puce TPM, qui ne libère la clé que si la chaîne de démarrage n'a pas été modifiée. En mode TPM seul, le poste démarre sans intervention de l'utilisateur : c'est confortable, mais un attaquant qui dispose physiquement de la machine peut, sur certains modèles, intercepter la clé lorsqu'elle transite entre une puce TPM discrète et le processeur. Le mode TPM et code PIN au démarrage ferme cette attaque ; il s'impose pour les portables et les postes qui quittent l'établissement.

Les postes partagés des unités de soins posent un cas particulier : ils doivent redémarrer seuls après une mise à jour nocturne et être utilisables immédiatement par n'importe quel soignant. Le mode TPM seul y est un compromis acceptable, puisque ces postes restent dans des locaux surveillés et que l'enjeu principal y est l'authentification de l'utilisateur. Pour les dispositifs médicaux et les postes d'acquisition livrés par un fabricant, le chiffrement du disque doit être prévu par le fabricant ; l'établissement l'exige dans le cahier des charges, mais ne l'active jamais de son propre chef sur un système dont la configuration est validée.

Les smartphones et tablettes récents chiffrent leur stockage par défaut dès qu'un code de verrouillage est défini ; la gestion de flotte (MDM) impose ce code, sépare les données professionnelles et permet l'effacement à distance. Les supports amovibles sont le maillon faible : la politique la plus sûre interdit leur usage par défaut et ne l'autorise que sur des clés chiffrées fournies par l'établissement. Les disques et clés à chiffrement matériel intégré sont pratiques, mais des failles ont été publiées sur certains modèles ; on privilégie ceux qui disposent d'une qualification ou d'une certification de sécurité reconnue.

> **ATTENTION** — Un portable en veille a ses clés en mémoire : le chiffrement du disque ne protège qu'une machine éteinte ou en hibernation. Configurez l'hibernation automatique après une courte période de veille sur les portables des équipes mobiles.

### Chiffrer les bases et le stockage

Dans les centres de données, le chiffrement peut s'appliquer à plusieurs niveaux, et chaque niveau protège contre des menaces différentes. Plus on chiffre haut dans la pile, plus la protection est fine, et plus la mise en œuvre est coûteuse.

| Niveau | Protège contre | Ne protège pas contre |
|---|---|---|
| Disque ou baie de stockage | Vol ou recyclage d'un disque | Accès par le système ou la base |
| Volume ou système de fichiers | Copie d'un volume ou d'une machine virtuelle | Administrateur du système |
| Base de données (TDE) | Vol des fichiers de la base et de ses sauvegardes | Requêtes d'un compte autorisé |
| Champ ou application | Administrateurs du système et de la base | Failles de l'application elle-même |

Le chiffrement des baies et des disques auto-chiffrants est presque gratuit et règle la question des disques qui sortent du centre de données en maintenance ou en fin de vie. Le chiffrement transparent des bases de données (TDE), proposé par les principaux moteurs, protège les fichiers de données et les sauvegardes de la base contre une copie : c'est utile quand les fichiers de sauvegarde transitent par des systèmes moins protégés. Le chiffrement au niveau du champ, réalisé par l'application, est le seul qui protège contre un administrateur de base ou de système trop curieux ; il complique les recherches et les index, et ne se justifie que pour des données particulièrement sensibles, comme certaines informations de psychiatrie, d'addictologie ou d'identité protégée. Il se décide avec l'éditeur, car il ne s'ajoute pas après coup.

Chez un hébergeur ou dans le cloud, la question centrale est la maîtrise des clés. Avec les clés gérées par le fournisseur, celui-ci peut techniquement déchiffrer ; avec le modèle BYOK (apporter sa clé), l'établissement fournit la clé mais elle est utilisée dans l'infrastructure du fournisseur ; avec le modèle HYOK (garder sa clé), la clé reste chez l'établissement, au prix d'une complexité et d'une dépendance accrues. Ces choix se font au regard de la certification HDS de l'hébergeur et des risques d'accès par des autorités étrangères, discutés au {{ch:hebergement-hds-cloud}}.

### Chiffrer les sauvegardes

Les sauvegardes concentrent l'intégralité des données de l'établissement et voyagent souvent : bandes transportées vers un site distant, copies externalisées chez un prestataire ou dans le cloud. Elles doivent être chiffrées dès que leur support sort de la salle informatique. Le piège est symétrique : la clé de chiffrement des sauvegardes est la plus critique de l'établissement, puisque c'est d'elle que dépend la reconstruction après une attaque. Elle ne doit jamais être stockée uniquement sur le serveur de sauvegarde, qui est précisément l'une des premières cibles des attaquants. Elle est séquestrée hors ligne, en deux exemplaires conservés dans deux lieux distincts, et le test de restauration annuel inclut la restauration à partir d'un serveur de sauvegarde reconstruit à neuf avec la clé séquestrée. Le chiffrement ne remplace pas l'immuabilité : une sauvegarde chiffrée mais effaçable sera effacée. La stratégie de sauvegarde est développée au {{ch:sauvegarde-restauration}} ; pour l'archivage à long terme, le chiffrement pose en outre la question de la relecture des données dans vingt ou trente ans, qui impose de conserver les clés aussi longtemps que les archives.

### Chiffrer les échanges

#### TLS dans le réseau et vers l'extérieur

TLS protège la plupart des échanges applicatifs. Les versions 1.0 et 1.1 ont été officiellement dépréciées par l'IETF en 2021 (RFC 8996) ; seules TLS 1.2, avec des suites de chiffrement modernes, et TLS 1.3 doivent être acceptées. Les guides de l'ANSSI sur TLS fournissent les configurations recommandées. À l'intérieur de l'hôpital, de nombreux flux circulent encore en clair : messages HL7 v2 sur MLLP, images DICOM, requêtes LDAP vers l'annuaire, impressions, certaines interfaces d'automates. Pour chacun, trois options existent, par ordre de préférence : activer le chiffrement natif quand l'application le permet (LDAPS, DICOM sur TLS, MLLP sur TLS) ; encapsuler le flux dans un tunnel entre les deux serveurs ; à défaut, le confiner dans une zone où seuls les deux interlocuteurs peuvent communiquer. Le choix s'inscrit dans la feuille de route d'interopérabilité (voir {{ch:interoperabilite}}).

La durée de vie maximale des certificats TLS publics diminue : le CA/Browser Forum a adopté en 2025 une réduction progressive qui doit l'amener à moins de cinquante jours vers 2029 (calendrier à vérifier). Le renouvellement manuel devient alors intenable ; l'automatisation par le protocole ACME et l'inventaire de tous les certificats, publics comme internes, sont indispensables. Un certificat expiré sur le serveur d'interfaces bloque des flux de soins aussi sûrement qu'une panne.

#### Messagerie, MSSanté et envoi de documents

Le courriel ordinaire n'offre au mieux qu'un chiffrement de serveur à serveur (STARTTLS), opportuniste et contournable ; les mécanismes MTA-STS et DANE permettent de l'exiger vers les domaines qui les publient. Il ne convient pas à l'envoi de données de santé. L'espace de confiance MSSanté est la réponse nationale pour les échanges entre professionnels : les opérateurs sont référencés, les échanges entre eux chiffrés et les utilisateurs authentifiés. Il ne s'agit pas d'un chiffrement de bout en bout : les messages sont lisibles sur les serveurs des opérateurs, ce qui en fait des systèmes sensibles à sécuriser comme tels. Les échanges avec les patients passent par la messagerie de Mon espace santé. Pour un envoi ponctuel hors de ces canaux, à un organisme ou à un avocat par exemple, la CNIL recommande de chiffrer le document joint et de transmettre le secret par un autre canal, typiquement un appel téléphonique. Le chiffrement de bout en bout par S/MIME reste rare dans le secteur, faute de déploiement généralisé des certificats chez les correspondants.

### Gérer les clés et les séquestres

La sécurité d'un système chiffré est celle de ses clés. Chaque clé a un cycle de vie (génération, distribution, stockage, usage, rotation, révocation, destruction), décrit en détail par la publication SP 800-57 du NIST et par les guides de l'ANSSI sur la sélection et la gestion des clés. Trois types de conteneurs se partagent les clés d'un établissement : la puce TPM des postes et des serveurs, les modules matériels de sécurité (HSM) qui protègent les clés les plus précieuses (autorités de certification, signature, clés maîtresses de bases), et les services de gestion des clés (KMS) des plateformes de virtualisation, de stockage et du cloud, qui dialoguent souvent par le protocole KMIP.

L'autorité de certification racine interne mérite un traitement à part : elle reste hors ligne, sur une machine non connectée, et n'est sortie de son coffre que pour signer les autorités intermédiaires, lors d'une cérémonie documentée et témoignée. Les autorités intermédiaires, en ligne, délivrent les certificats des machines et des serveurs ; leur compromission oblige à révoquer et réémettre tous les certificats qu'elles ont signés. La gestion de ces autorités et des comptes qui les administrent relève des principes exposés au {{ch:iam}}.

Le séquestre, c'est-à-dire la conservation contrôlée des clés de recouvrement, est le volet le plus souvent négligé. Les clés de recouvrement BitLocker se séquestrent automatiquement dans l'annuaire, ce qui est commode mais insuffisant : si l'annuaire est chiffré par un rançongiciel, les clés des postes le sont aussi. Un export régulier vers un support hors ligne, chiffré et conservé en coffre, s'impose. Pour les clés les plus critiques (sauvegardes, autorité racine, HSM), le partage de secret selon le schéma de Shamir permet d'exiger la réunion de plusieurs détenteurs, par exemple trois sur cinq, pour reconstituer la clé : aucune personne seule ne peut l'utiliser, et l'absence de deux détenteurs n'empêche pas la reconstruction. L'accès au séquestre est tracé : une demande de recouvrement émane d'un utilisateur identifié, est validée et laisse une trace.

L'efficacité du séquestre se vérifie par rapprochement entre l'inventaire des postes et le contenu du séquestre. Le script suivant illustre ce contrôle sur deux exports CSV simplifiés.

```python
import csv
import io

INVENTAIRE = """poste,type,chiffre,protecteur
PC-URG-014,fixe,oui,TPM
PORT-EMP-003,portable,oui,TPM+PIN
PORT-EMP-007,portable,non,
PORT-EMP-011,portable,oui,TPM
PC-ADM-221,fixe,oui,TPM
"""
SEQUESTRE = """poste,id_cle,date_sequestre
PC-URG-014,7F3A-19C2,2026-03-02
PORT-EMP-003,0B44-8E1D,2026-09-17
PORT-EMP-011,C2D9-5A70,2026-10-05
PC-ADM-219,91EE-0F3B,2024-01-11
"""


def indexer(texte: str) -> dict[str, dict[str, str]]:
    return {ligne["poste"]: ligne for ligne in csv.DictReader(io.StringIO(texte))}


def rapprocher(inventaire: str, sequestre: str) -> list[str]:
    postes, cles = indexer(inventaire), indexer(sequestre)
    constats: list[str] = []
    for nom, poste in sorted(postes.items()):
        if poste["chiffre"] != "oui":
            constats.append(f"{nom} : disque non chiffré")
            continue
        if nom not in cles:
            constats.append(f"{nom} : clé de recouvrement non séquestrée")
        if poste["type"] == "portable" and "PIN" not in poste["protecteur"]:
            constats.append(f"{nom} : portable sans authentification au démarrage")
    for nom in sorted(cles.keys() - postes.keys()):
        constats.append(f"{nom} : clé séquestrée, poste absent de l'inventaire")
    return constats


if __name__ == "__main__":
    print("\n".join(rapprocher(INVENTAIRE, SEQUESTRE)))
```

Sur ces données fictives, il signale un poste fixe chiffré dont la clé n'est pas séquestrée (un disque défaillant le rendrait illisible), un portable non chiffré, un portable sans code PIN au démarrage, et une clé séquestrée pour un poste disparu de l'inventaire, signe soit d'un poste perdu non déclaré, soit d'un inventaire incomplet.

> **ASTUCE** — Chaque trimestre, tirez au sort un poste et une clé de sauvegarde et réalisez un recouvrement complet à partir du séquestre hors ligne, sans utiliser l'annuaire. C'est le seul moyen de savoir que les clés seront disponibles le jour d'une crise.

### Risques et performances

Le chiffrement introduit ses propres risques. La perte de clé est le premier : un poste dont la clé n'est pas séquestrée, une sauvegarde dont la clé était stockée sur le serveur détruit, une base dont la clé maîtresse a disparu avec un HSM non sauvegardé sont des données perdues, sans recours. L'expiration de certificat est le deuxième, et le plus fréquent en pratique : elle interrompt des interfaces, des accès Wi-Fi par 802.1X ou des authentifications. L'obsolescence des algorithmes est le troisième : des données chiffrées aujourd'hui avec un algorithme jugé faible demain doivent pouvoir être rechiffrées, d'où la crypto-agilité, c'est-à-dire la capacité à changer d'algorithme sans refondre les applications. Le chiffrement réduit enfin la visibilité des défenseurs : un flux chiffré échappe aux sondes de détection, qui doivent s'appuyer sur les métadonnées, les journaux des extrémités et l'EDR des postes. Les rançongiciels eux-mêmes chiffrent souvent leurs communications et leurs exfiltrations.

Sur les performances, les craintes sont en général excessives. Les processeurs récents disposent d'instructions dédiées à AES, et le chiffrement intégral du disque d'un poste a un coût de quelques pour cent, imperceptible pour l'utilisateur. Le chiffrement transparent d'une base de données a un surcoût variable selon la charge, souvent modéré, qui doit être mesuré sur une copie de production avant la mise en service. Sur les liaisons, le chiffrement IPsec ou TLS consomme surtout de la capacité de traitement sur les équipements d'extrémité, à dimensionner. Une règle pratique : compresser avant de chiffrer, car des données chiffrées ne se compressent plus, ce qui compte pour la déduplication et la compression des sauvegardes.

### Aspects techniques et réglementaires

Les choix d'algorithmes suivent les recommandations de l'ANSSI, publiées notamment dans son guide des mécanismes cryptographiques. Pour le chiffrement symétrique, AES avec des clés de 128 bits au minimum, 256 bits pour les données à protéger à long terme, en mode authentifié comme GCM ; pour RSA, des modules d'au moins 2 048 bits, 3 072 bits pour les usages au-delà de 2030 (horizon à vérifier dans la version en vigueur du guide) ; pour le hachage, les familles SHA-2 et SHA-3, MD5 et SHA-1 étant proscrits pour tout usage de sécurité. Les produits de chiffrement se choisissent de préférence parmi ceux qui ont obtenu une qualification ou une certification de sécurité de premier niveau (CSPN) de l'ANSSI. L'arrivée possible d'ordinateurs quantiques capables de casser RSA et les courbes elliptiques a conduit le NIST à publier en août 2024 les premières normes post-quantiques (FIPS 203, 204 et 205) ; l'ANSSI recommande une transition par hybridation, combinant algorithme classique et algorithme post-quantique. Pour l'hôpital, le risque concret est celui de la collecte aujourd'hui de flux chiffrés pour un déchiffrement futur : il concerne surtout les données dont la confidentialité doit durer des décennies, ce qui est le cas des données de santé.

En droit français, l'utilisation des moyens de cryptologie est libre depuis la loi pour la confiance dans l'économie numérique de 2004 ; leur fourniture, leur importation et leur exportation restent encadrées par déclaration ou autorisation, ce qui concerne les fournisseurs plus que les établissements. Le décret n° 2007-960 du 15 mai 2007 relatif à la confidentialité des informations médicales impose l'usage de la carte de professionnel de santé ou d'un dispositif équivalent agréé pour l'accès aux données et leur transmission électronique, et le référentiel HDS ainsi que la PGSSI-S précisent les attentes en matière de chiffrement. Les réquisitions judiciaires peuvent enfin porter sur des données chiffrées : l'établissement doit être en mesure d'y répondre dans les formes prévues par les textes, ce qui suppose là encore un séquestre maîtrisé (voir {{ch:cadre-juridique}}). La destruction de la clé, appelée effacement cryptographique, est inversement un moyen efficace de rendre illisibles des données en fin de conservation, à condition que la clé n'existe dans aucune autre copie.

### Décider et déployer

#### Un tableau de décision

Le tableau suivant résume, pour les situations les plus courantes, la mesure recommandée et son point de vigilance principal. Il sert de base à la politique de chiffrement de l'établissement, à adapter à son analyse de risques.

| Situation | Mesure recommandée | Point de vigilance |
|---|---|---|
| Portable, tablette, poste nomade | Disque chiffré, TPM et code PIN | Séquestre hors ligne, hibernation |
| Poste fixe partagé en unité de soins | Disque chiffré, TPM seul | Séquestre, redémarrage autonome |
| Smartphone professionnel | Chiffrement natif, MDM, code imposé | Effacement à distance |
| Clé USB, disque externe | Interdits sauf supports chiffrés fournis | Contrôle des ports USB |
| Baie de stockage, serveurs | Chiffrement des disques ou volumes | Clés hors de la baie |
| Base de données sensible | TDE, champ chiffré si besoin | Performance, clé maîtresse |
| Sauvegardes externalisées | Chiffrement à la source, immuabilité | Clé séquestrée en deux lieux |
| Flux sur réseau non maîtrisé | IPsec ou TLS 1.2 et 1.3 | Certificats, supervision |
| Flux interne en clair (HL7, DICOM) | TLS natif, tunnel ou confinement | Compatibilité des éditeurs |
| Échange avec un professionnel | MSSanté | Annuaire, adresses à jour |
| Échange avec un patient | Messagerie de Mon espace santé | Identité du patient |
| Envoi ponctuel hors canal sécurisé | Pièce jointe chiffrée, secret par autre canal | Robustesse du secret |

#### Coûts et dimension GHT

Le chiffrement des postes et des mobiles repose sur des fonctions déjà incluses dans les systèmes et les outils de gestion ; son coût est surtout humain (déploiement, support, séquestre) et matériel lorsqu'il faut remplacer des postes dépourvus de TPM. Les autres postes de dépense, indicatifs et à recaler sur devis, sont les suivants : une paire de HSM, de l'ordre de 30 à 80 k€ ; la mise en place ou la refonte d'une PKI interne, de 10 à 50 k€ hors temps interne ; les clés USB chiffrées, de quelques dizaines à plus de cent euros pièce selon le niveau de sécurité. Le chiffrement TDE peut nécessiter une édition supérieure du moteur de base de données, poste à examiner dans les contrats de licences. À l'échelle d'un GHT, la mutualisation s'impose naturellement pour la PKI, les HSM et la politique de chiffrement, à condition de définir qui détient les clés de chaque établissement et comment un membre accède à ses séquestres si l'établissement support est lui-même sinistré.

#### Un scénario de vol

**Scénario fictif — Mangot-Vulcin.** Un vendredi soir, le portable d'une infirmière de l'équipe mobile de psychiatrie est volé dans un véhicule de service. Il contient, dans un dossier de travail, un export tableur de la file active de l'équipe : 46 patients, avec diagnostics et coordonnées. Le lundi, le RSSI vérifie dans la console de gestion que le poste est chiffré en mode TPM et code PIN, que la clé de recouvrement est séquestrée et que l'hibernation était configurée ; le dernier rapport de conformité du poste date de la veille du vol. Avec le DPO, il conclut que les données sont inintelligibles pour le voleur et documente la violation dans le registre interne ; après analyse, la notification à la CNIL n'est pas jugée nécessaire, et les patients n'ont pas à être informés. La revue d'incident ne s'arrête pas là : elle constate que l'export n'avait aucune raison d'exister, l'application de l'équipe mobile étant accessible en situation de mobilité. La pratique est supprimée et les exports depuis cette application sont désormais tracés. Le rapprochement entre l'inventaire et le séquestre, lancé dans la foulée, découvre deux autres portables non chiffrés, remis en conformité dans la semaine. Les étapes de gestion d'un tel incident sont détaillées au {{ch:incidents-crise}}.

#### Erreurs fréquentes

- **Chiffrer sans séquestre** — Le premier disque défaillant ou le premier code PIN oublié transforme la protection en perte de données.
- **Séquestrer uniquement dans l'annuaire** — Un rançongiciel qui chiffre l'annuaire emporte avec lui toutes les clés de recouvrement.
- **Garder la clé des sauvegardes sur le serveur de sauvegarde** — La reconstruction devient impossible au moment où elle est vitale.
- **Croire que le chiffrement arrête les rançongiciels** — Ils opèrent sur des volumes ouverts ; la défense est ailleurs.
- **Oublier les certificats** — Des certificats expirés coupent des interfaces de soins ou le Wi-Fi des soignants.
- **Laisser des flux internes en clair sans les recenser** — Ils deviennent invisibles dans la feuille de route.
- **Activer un chiffrement sur un dispositif médical** — Sans accord du fabricant, on sort l'équipement de sa configuration validée.

#### Liste de contrôle

- [ ] Politique de chiffrement approuvée, alignée sur le tableau de décision.
- [ ] Tous les portables chiffrés en mode TPM et code PIN, hibernation configurée.
- [ ] Supports amovibles bloqués, sauf supports chiffrés fournis par l'établissement.
- [ ] Clés de recouvrement séquestrées dans l'annuaire et exportées hors ligne.
- [ ] Clé des sauvegardes séquestrée hors ligne en deux lieux, restauration testée.
- [ ] Inventaire des certificats tenu à jour, renouvellement automatisé quand c'est possible.
- [ ] Flux en clair recensés dans la matrice, avec une mesure de chiffrement ou de confinement.
- [ ] TLS 1.0 et 1.1 désactivés, algorithmes conformes au guide de l'ANSSI.
- [ ] Test trimestriel de recouvrement à partir du séquestre hors ligne.

### En résumé

- Le chiffrement protège contre la perte, le vol et l'écoute, pas contre un compte usurpé ni contre un rançongiciel.
- Des données de santé chiffrées avec une clé non compromise peuvent dispenser d'informer les personnes en cas de violation, mais l'incident se documente toujours.
- Le chiffrement intégral des postes, en mode TPM et code PIN pour les portables, est la mesure la plus rentable.
- Chaque niveau de chiffrement du stockage protège contre une menace précise ; seul le chiffrement applicatif protège des administrateurs.
- Les flux internes en clair (HL7, DICOM, LDAP) sont recensés puis chiffrés, tunnelisés ou confinés ; les échanges externes passent par MSSanté ou Mon espace santé.
- Toute clé dont la perte rendrait des données inaccessibles est séquestrée hors ligne, et son recouvrement est testé régulièrement.
- Algorithmes, longueurs de clés et durées de vie des certificats évoluent : la crypto-agilité et l'automatisation sont désormais des exigences d'exploitation.
