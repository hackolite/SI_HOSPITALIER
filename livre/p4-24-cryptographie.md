## Fondements cryptographiques

Chaque fois qu'un médecin insère sa carte CPS, qu'un résultat de biologie traverse le moteur d'intégration ou qu'une sauvegarde est contrôlée avant restauration, des mécanismes cryptographiques travaillent sans bruit. Ceux qui les achètent ou les paramètrent les comprennent rarement, et c'est là que naissent les incidents : certificat expiré un dimanche soir, clé de recouvrement perdue, base « anonymisée » par simple hachage du NIR. Ce chapitre donne les bases pour dialoguer avec un éditeur, rédiger une exigence ou lire un rapport d'audit, de l'histoire du chiffre à la transition post-quantique. Le chiffrement opérationnel des postes, bases et sauvegardes relève du {{ch:chiffrement}}, l'authentification des personnes du {{ch:authentification-mots-de-passe}}.

### Ce que la cryptographie protège, et ce qu'elle ne protège pas

La cryptographie rend quatre services, qui recoupent les critères DICP du {{ch:dicp-risque}} : la confidentialité (une donnée interceptée reste inintelligible), l'intégrité (toute modification est détectée), l'authenticité de l'origine (on sait qui a produit le message) et la non-répudiation (une preuve opposable à un tiers, à condition que le signataire ait eu le contrôle exclusif de sa clé). Elle n'apporte jamais la disponibilité ; elle la menace même lorsqu'une clé est perdue, qu'un certificat expire ou qu'un rançongiciel retourne les algorithmes contre l'établissement.

| Service | Mécanisme | Exemple hospitalier |
|---|---|---|
| Confidentialité au repos | Chiffrement symétrique (AES) | Portable de l'équipe mobile |
| Confidentialité en transit | TLS | Flux HL7 laboratoire vers DPI |
| Intégrité | Empreinte (SHA-256) | Sauvegarde contrôlée avant restauration |
| Intégrité et origine | HMAC (clé partagée) | Message entre applications du GHT |
| Preuve | Signature et certificat | Compte rendu signé, contrat |
| Date certaine | Horodatage | Antériorité d'un consentement |
| Authentification | Carte à puce, FIDO2 | Connexion au DPI par carte CPS |

Un principe éclaire tout le reste : la cryptographie ne supprime pas le secret, elle le concentre. Protéger un téraoctet de comptes rendus revient à protéger une clé de 32 octets ; l'effort se déplace vers la génération, le stockage, la rotation et la destruction des clés. Elle ne protège ni contre un poste compromis, qui voit les données en clair, ni contre un utilisateur qui abuse de ses droits, et les failles réelles tiennent presque toujours à une implémentation défaillante, une vérification désactivée ou une clé mal gardée.

### Des scytales à la cryptographie publique

#### Transposer, substituer, compter

La scytale spartiate, bande de cuir enroulée autour d'un bâton, réalise une transposition : les lettres changent de place. Le chiffre de César, qui décale chaque lettre de trois rangs, réalise une substitution : les lettres changent de valeur. Les algorithmes modernes répètent encore ces deux opérations sous le contrôle d'une clé. Au IXᵉ siècle, Al-Kindi décrit l'analyse fréquentielle : la statistique d'une langue survit à une substitution simple, et le symbole le plus fréquent d'un texte chiffré en français correspond presque toujours au E. Le chiffre de Vigenère (XVIᵉ siècle) déjoue cette attaque en décalant chaque lettre selon un mot-clé répété ; il passe pour indéchiffrable pendant trois siècles, jusqu'à ce que Babbage puis Kasiski montrent au XIXᵉ siècle que la répétition de la clé trahit sa longueur. Le code suivant, purement pédagogique, implémente les deux chiffres et l'attaque fréquentielle.

```python
from collections import Counter
from string import ascii_uppercase as ALPHABET


def shift(letter: str, key: int) -> str:
    if letter not in ALPHABET:
        return letter
    return ALPHABET[(ALPHABET.index(letter) + key) % 26]


def caesar(text: str, key: int) -> str:
    return "".join(shift(c, key) for c in text.upper())


def vigenere(text: str, key: str, direction: int = 1) -> str:
    shifts = [ALPHABET.index(k) * direction for k in key.upper()]
    letters = [c for c in text.upper() if c in ALPHABET]
    return "".join(shift(c, shifts[i % len(shifts)]) for i, c in enumerate(letters))


def break_caesar(ciphertext: str) -> int:
    counts = Counter(c for c in ciphertext if c in ALPHABET)
    most_frequent = counts.most_common(1)[0][0]
    return (ALPHABET.index(most_frequent) - ALPHABET.index("E")) % 26


message = "LE PATIENT DE LA CHAMBRE DOUZE EST TRANSFERE EN REANIMATION CE SOIR"
secret = caesar(message, 3)
print(secret, "-> clé retrouvée :", break_caesar(secret))
print(vigenere(message, "MANGOT"))
print(vigenere(vigenere(message, "MANGOT"), "MANGOT", direction=-1))
```

La clé 3 est retrouvée sans effort, parce que le message porte la statistique du français. Un chiffre se juge à l'information qu'il laisse fuir, non à l'impression de désordre qu'il produit. À l'extrême, une clé aléatoire aussi longue que le message et jamais réutilisée (masque jetable de Vernam, 1917) offre une sécurité parfaite, démontrée par Shannon en 1949, mais impraticable.

#### Enigma, Kerckhoffs et la cryptographie ouverte

Les cryptologues polonais, Marian Rejewski en tête, percent la machine Enigma dès 1932 ; à Bletchley Park, l'équipe d'Alan Turing industrialise l'attaque, aidée par les erreurs de procédure des opérateurs allemands (messages stéréotypés, bulletins météorologiques répétés). Les systèmes tombent par leurs usages et leurs clés, rarement par leurs mathématiques. Dès 1883, Auguste Kerckhoffs avait posé que la sécurité doit reposer sur le seul secret de la clé, l'algorithme étant supposé connu de l'adversaire. Les années 1970 ouvrent la cryptographie au public : échange de clés de Diffie et Hellman (1976), DES normalisé et RSA (1977). En France, la loi n° 2004-575 du 21 juin 2004 pour la confiance dans l'économie numérique a rendu libre l'utilisation des moyens de cryptologie, leur fourniture et leur exportation restant soumises à déclaration ou autorisation auprès de l'ANSSI.

> **NOTE** — Le principe de Kerckhoffs est un critère d'achat. Un éditeur qui protège des données de santé par un « algorithme propriétaire », ou refuse de dire lesquels il emploie, doit être jugé non conforme : exigez des algorithmes normalisés, des bibliothèques maintenues (OpenSSL ou celles du système) et la documentation des paramètres.

### Chiffrement symétrique

#### Flots, blocs et AES

Le chiffrement symétrique emploie la même clé pour chiffrer et déchiffrer ; rapide, il protège l'essentiel des volumes. Un chiffrement par flot produit une suite pseudo-aléatoire combinée au message par OU exclusif : RC4, biaisé, a été banni de TLS en 2015 au profit de ChaCha20. Un chiffrement par blocs transforme des blocs de taille fixe sous le contrôle de la clé. Le DES et sa clé de 56 bits sont tombés en 1998 face à une machine dédiée ; le NIST a alors organisé un concours public, remporté par Rijndael des Belges Daemen et Rijmen, devenu AES (FIPS 197, 2001) : blocs de 128 bits, clés de 128, 192 ou 256 bits. Accéléré par les processeurs actuels à plusieurs gigaoctets par seconde et par cœur, il rend caduc l'argument de performance opposé au chiffrement d'une base ; le triple DES, encore présent dans des équipements anciens, est retiré par le NIST.

#### Modes opératoires et chiffrement authentifié

Un chiffrement par blocs s'utilise toujours dans un mode opératoire. ECB laisse transparaître les motifs ; CBC n'assure aucune intégrité et a nourri les attaques par « oracle de remplissage ». La pratique actuelle est le chiffrement authentifié (AEAD), qui garantit en une opération confidentialité et intégrité, et authentifie au passage des données associées laissées en clair, comme un en-tête de routage.

| Mode | Confidentialité | Intégrité | Verdict |
|---|---|---|---|
| ECB | Faible (motifs visibles) | Non | À proscrire |
| CBC | Oui | Non | Héritage à encadrer |
| CTR | Oui | Non | Brique, jamais seul |
| GCM | Oui | Oui | Recommandé |
| ChaCha20-Poly1305 | Oui | Oui | Recommandé |
| XTS | Oui (disques) | Non | Chiffrement de volumes |

> **ATTENTION** — Avec AES-GCM, réutiliser un nonce sous la même clé est catastrophique : l'attaquant obtient le OU exclusif des deux messages et peut forger des messages authentiques. Employez des nonces de 96 bits issus d'un compteur ou d'un générateur cryptographique, et renouvelez la clé bien avant les limites d'usage fixées par les normes.

#### Gérer les clés

Une clé se génère avec un générateur cryptographique (en Python, `secrets.token_bytes(32)` pour une clé AES-256, jamais le module `random`, prévisible) et se stocke hors des données qu'elle protège : module matériel (HSM), service de gestion de clés (KMS), puce TPM, à défaut coffre logiciel. Le chiffrement en enveloppe sépare une clé de données, qui chiffre les données, et une clé maîtresse conservée dans le HSM, qui chiffre les clés de données ; détruire une clé de données rend les données définitivement illisibles, technique d'effacement précieuse pour des supports difficiles à purger. Le séquestre est un sujet de continuité : des clés de recouvrement conservées dans le seul annuaire disparaissent avec lui en cas de rançongiciel ; une copie hors ligne, sous double contrôle et testée en exercice, s'impose (voir {{ch:sauvegarde-restauration}}).

### Chiffrement asymétrique

#### Paires de clés et chiffrement hybride

Avec le seul chiffrement symétrique, $n$ correspondants doivent partager $n(n-1)/2$ clés secrètes, plus de trois millions pour 2 500 agents. La cryptographie asymétrique attribue à chacun une paire : une clé publique diffusable, une clé privée jamais partagée. Ce que l'une chiffre, seule l'autre déchiffre ; ce que la clé privée signe, la clé publique le vérifie. Plus lente de deux à trois ordres de grandeur, elle sert à établir une clé de session qu'AES utilise ensuite : c'est le schéma hybride de TLS.

#### RSA et courbes elliptiques

RSA repose sur la difficulté de factoriser le produit de deux grands nombres premiers ; le record public atteint 829 bits (2020). Un module de 2 048 bits est le minimum actuel, et les guides de l'ANSSI et du NIST orientent vers 3 072 bits pour les usages dépassant 2030 (seuils à vérifier dans leur version en vigueur) ; on préfère les remplissages OAEP pour chiffrer et PSS pour signer. Les courbes elliptiques (Koblitz et Miller, 1985) offrent la même sécurité avec des clés bien plus courtes, atout décisif pour les cartes à puce et les mobiles ; P-256, Curve25519 et Ed25519 dominent. Leur mise en œuvre exige un aléa irréprochable : deux signatures ECDSA produites avec le même nombre aléatoire révèlent la clé privée.

| Sécurité visée | Symétrique | RSA ou DH | Courbe elliptique | Hachage |
|---|---|---|---|---|
| 80 bits | Obsolète | 1 024 | 160 | SHA-1 (cassé) |
| 112 bits | 3DES (retiré) | 2 048 | 224 | SHA-224 |
| 128 bits | AES-128 | 3 072 | 256 | SHA-256 |
| 192 bits | AES-192 | 7 680 | 384 | SHA-384 |
| 256 bits | AES-256 | 15 360 | 512 | SHA-512 |

Ces équivalences, établies d'après le NIST, rappellent qu'une chaîne vaut son maillon le plus faible : une clé AES-256 transportée par un RSA de 2 048 bits plafonne l'ensemble à 112 bits.

#### Diffie-Hellman et signature

L'échange de Diffie-Hellman permet à deux parties sans secret commun de convenir d'une clé en n'échangeant que des valeurs publiques. Sa version éphémère sur courbes (ECDHE), recréée à chaque session, apporte la confidentialité persistante (*forward secrecy*) : le vol ultérieur de la clé privée du serveur ne permet pas de déchiffrer le trafic enregistré, contrairement à l'ancien transport de clé RSA que TLS 1.3 a supprimé. Seul, Diffie-Hellman n'authentifie personne ; il s'associe donc à une signature. Signer consiste à transformer l'empreinte d'un document avec la clé privée ; la clé publique permet à chacun de vérifier l'origine et l'intégrité. La non-répudiation suppose que la clé privée soit restée sous le contrôle exclusif du signataire, d'où l'intérêt d'une carte à puce qui ne la laisse jamais sortir. Reste à établir à qui appartient une clé publique : c'est le rôle des IGC.

### Fonctions de hachage et HMAC

#### Empreintes

Une fonction de hachage transforme un message quelconque en empreinte de taille fixe. Elle doit résister à la recherche de préimage, de seconde préimage et de collision ; le paradoxe des anniversaires fixe le coût d'une collision à environ $2^{n/2}$ essais pour $n$ bits, soit 128 bits de sécurité pour SHA-256. MD5 (2004) et SHA-1 (collision publique en 2017) sont cassés et ne doivent plus servir à prouver ni à signer ; SHA-2 est la référence, SHA-3 (FIPS 202, 2015) l'alternative fondée sur un autre principe. À l'hôpital, elles contrôlent sauvegardes, archives et exécutables, chaînent des journaux et sous-tendent toute signature.

#### HMAC

Une empreinte transmise avec le message ne prouve rien : l'attaquant qui modifie le message la recalcule. Le HMAC (RFC 2104) mêle une clé secrète au calcul, de sorte que seul un détenteur de la clé peut produire ou vérifier l'étiquette ; sa construction évite l'attaque par extension de longueur qui frappe la concaténation naïve d'une clé et d'un message. La comparaison se fait en temps constant avec `hmac.compare_digest`, pour ne rien laisser fuir par le temps de réponse. L'exemple porte sur un résultat de biologie au format HL7 v2.

```python
import hashlib
import hmac
import secrets

MESSAGE = (
    b"MSH|^~\\&|LABO|CHA|DPI|CHA|20261213230500||ORU^R01|M0042|P|2.5\r"
    b"PID|1||900123^^^CHA^PI||PATIENT^FICTIF\r"
    b"OBX|1|NM|2823-3^Potassium^LN||6.8|mmol/L|3.5-5.0|HH|||F\r"
)


def fingerprint(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def compute_tag(key: bytes, data: bytes) -> str:
    return hmac.new(key, data, hashlib.sha256).hexdigest()


def verify_tag(key: bytes, data: bytes, tag: str) -> bool:
    return hmac.compare_digest(compute_tag(key, data), tag)


altered = MESSAGE.replace(b"|6.8|", b"|4.8|")
print(fingerprint(MESSAGE))
print(fingerprint(altered))

key = secrets.token_bytes(32)  # en production : coffre ou HSM, jamais dans le code
tag = compute_tag(key, MESSAGE)
print(verify_tag(key, MESSAGE, tag), verify_tag(key, altered, tag))
```

Les deux empreintes n'ont rien en commun alors qu'un seul caractère diffère : une kaliémie critique devenue normale, l'altération la plus dangereuse qui soit. Le HMAC accepte l'original et rejette la copie modifiée. Il convient entre deux applications qui partagent une clé ; dès qu'il faut convaincre un tiers, la signature s'impose, car émetteur et destinataire détiennent la même clé.

#### Hacher n'est pas anonymiser

Remplacer un identifiant par son empreinte n'anonymise rien lorsque l'espace des valeurs est structuré : un NIR suit un format public (sexe, année et mois de naissance, lieu, rang), et l'empreinte de toutes les valeurs plausibles se calcule en quelques heures. Un HMAC dont la clé est détenue par le DIM, hors de l'entrepôt, résiste à cette énumération ; le résultat reste une donnée pseudonymisée, donc personnelle au sens du RGPD.

> **ATTENTION** — Un NIR, un IPP ou une adresse électronique hachés sans clé se retrouvent par énumération : utilisez un HMAC et désignez le détenteur de la clé. Les mots de passe exigent, eux, des fonctions volontairement lentes, présentées au chapitre suivant.

### Infrastructures de gestion de clés

#### Certificats, autorités et révocation

Un certificat X.509 (version 3, profilée par la RFC 5280) est le document par lequel une autorité de certification (AC) atteste qu'une clé publique appartient à une personne, un serveur ou une organisation. Il porte notamment le titulaire, sa clé publique, une période de validité et la signature de l'AC. La confiance se propage d'une AC racine, installée dans le magasin de confiance des postes, vers des AC intermédiaires puis vers les certificats finaux. Vérifier un certificat, c'est contrôler chaque signature de la chaîne, la validité, l'usage, le nom du serveur et l'absence de révocation. Une IGC est aussi une organisation : enregistrement des identités, politique de certification, révocation par liste (CRL) ou interrogation en ligne (OCSP). Quand le service de révocation est injoignable, chaque logiciel choisit implicitement entre sécurité et disponibilité ; dans un territoire relié par câbles sous-marins, ce choix doit être explicite, avec un cache local des listes.

Les durées raccourcissent : le CA/Browser Forum a adopté en 2025 une réduction progressive de la validité des certificats TLS publics, jusqu'à 47 jours vers 2029 (calendrier à vérifier), ce qui rend l'automatisation par le protocole ACME (RFC 8555) inévitable. L'IGC interne, souvent adossée à l'annuaire, mérite la même rigueur : des travaux publiés en 2021 ont montré que des modèles de certificats mal configurés permettent à un simple utilisateur de devenir administrateur du domaine.

| Usage | Émetteur typique | Effet d'une expiration |
|---|---|---|
| Portail patients | AC publique | Alerte du navigateur |
| Flux entre applications | IGC interne | Interruption silencieuse |
| DMP, MSSanté | IGC Santé | Rupture des échanges nationaux |
| Carte CPx | IGC Santé | Connexion impossible |
| Postes, Wi-Fi 802.1X | IGC interne | Postes hors réseau |

#### L'IGC Santé et les cartes CPx

L'Agence du numérique en santé (ANS) opère l'IGC Santé, qui a pris la suite de l'infrastructure historique des cartes CPS. Elle certifie des personnes, au travers des cartes CPx, et des structures : certificats de serveurs pour l'authentification mutuelle avec les services nationaux, certificats d'organisation pour signer ou cacheter, certificats des opérateurs MSSanté ; les politiques de certification publiées par l'ANS font foi sur la nomenclature des gammes. La CPS équipe les professionnels de santé enregistrés dans les répertoires nationaux, la CPE les personnels d'établissement non professionnels de santé qui accèdent à des données de santé (secrétariats médicaux, admissions), la CPF les professionnels en formation. La puce conserve des clés privées d'authentification et de signature qui ne la quittent jamais, protégées par un code porteur bloqué après quelques essais erronés : deux facteurs, conformément à l'esprit du décret de 2007 analysé au {{ch:cadre-juridique}}. La e-CPS et Pro Santé Connect, fournisseur d'identité national fondé sur OpenID Connect, prolongent ce modèle vers le web ; la gestion du parc de cartes est traitée au {{ch:iam}}.

### Signature électronique et horodatage

Le règlement (UE) n° 910/2014, dit eIDAS, révisé en 2024 par le règlement (UE) 2024/1183, encadre signature, cachet (pour une personne morale), horodatage et services de confiance. La signature simple est toute donnée électronique utilisée pour signer ; l'avancée est liée au signataire de façon univoque, sous son contrôle exclusif, et révèle toute modification ; la qualifiée, créée avec un dispositif et un certificat qualifiés, équivaut à une signature manuscrite dans toute l'Union. En droit interne, les articles 1366 et 1367 du Code civil reconnaissent l'écrit et la signature électroniques, et le décret n° 2017-1416 du 28 septembre 2017 présume fiable la signature qualifiée ; un niveau inférieur oblige seulement à prouver la fiabilité du procédé en cas de litige.

| Niveau | Exigences | Usage hospitalier type |
|---|---|---|
| Simple | Authentification et trace | Validation d'un compte rendu au DPI |
| Avancée | Lien univoque, contrôle exclusif | Document signé par carte CPx |
| Qualifiée | Certificat et dispositif qualifiés | Actes et contrats à fort enjeu |
| Cachet | Origine et intégrité, personne morale | Documents émis par l'établissement |

L'horodatage (RFC 3161) fait signer par une autorité l'empreinte d'un document et la date : il prouve l'existence du document à cet instant. Il conditionne la preuve à long terme, car un certificat expire en quelques années alors qu'un dossier se conserve vingt ans ou davantage ; les formats de l'ETSI (CAdES, XAdES, PAdES) embarquent chaîne de certificats, preuves de non-révocation et horodatages d'archivage renouvelés avant que les algorithmes ne vieillissent (voir {{ch:archivage}}). La plupart des « signatures » hospitalières restent simples, adossées à l'authentification et aux traces du DPI : c'est acceptable si les comptes ne sont pas partagés et si un document validé ne peut être modifié sans trace. Avant de choisir un niveau, demandez qui devra vérifier la signature, face à qui, et dans combien d'années.

### TLS, le chiffrement des échanges au quotidien

#### Poignée de main et versions

TLS protège le web, les API FHIR, la messagerie entre serveurs et, s'ils sont configurés pour cela, les flux HL7 et DICOM. En version 1.3 (RFC 8446, 2018), la poignée de main tient en un aller-retour : échange ECDHE, certificat du serveur qui signe la transcription, dérivation des clés de session, chiffrement authentifié. TLS 1.3 a supprimé le transport de clé RSA, CBC, RC4 et SHA-1 ; TLS 1.0 et 1.1 sont dépréciés depuis 2021, TLS 1.2 reste admis avec des suites ECDHE authentifiées. La faille Heartbleed d'OpenSSL (2014) rappelle que l'implémentation compte autant que le protocole.

#### Configurer sans désactiver la vérification

La faute la plus courante est la vérification de certificat coupée en recette puis oubliée en production : le flux reste chiffré, mais n'importe quel intermédiaire peut usurper le serveur. Le contexte client suivant garde la vérification active (comportement par défaut), impose une version minimale, peut restreindre la confiance à l'AC interne et présenter un certificat client pour l'authentification mutuelle.

```python
import ssl


def client_context(
    ca_file: str | None = None,
    client_cert: tuple[str, str] | None = None,
) -> ssl.SSLContext:
    context = ssl.create_default_context(cafile=ca_file)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    if client_cert is not None:
        certfile, keyfile = client_cert
        context.load_cert_chain(certfile, keyfile)
    return context


ctx = client_context()
print(ctx.minimum_version.name, ctx.verify_mode.name, ctx.check_hostname)
print([cipher["name"] for cipher in ctx.get_ciphers()][:3])
```

Entre applications, l'authentification mutuelle (mTLS) remplace avantageusement les mots de passe techniques des fichiers de configuration ; c'est le principe du profil IHE ATNA. Les flux HL7 v2 en MLLP circulent encore souvent en clair sur le réseau interne : les chiffrer ou les isoler fait partie des chantiers du {{ch:interoperabilite}}.

#### La nuit où les résultats ne passaient plus

**Scénario fictif.** Un dimanche à 23 h 40, l'interne des urgences du Centre hospitalier des Alizés constate qu'aucun résultat de biologie n'est arrivé dans le DPI depuis 22 h ; le moteur d'intégration accumule des erreurs de poignée de main. L'astreinte met trois heures à comprendre que le certificat du moteur, émis deux ans plus tôt par un technicien parti depuis, a expiré à 22 h. Les biologistes téléphonent les valeurs critiques ; le renouvellement prend encore une heure faute de procédure, puis il faut rejouer six cents messages et contrôler les doublons. Le retour d'expérience recense cent quarante certificats, dont onze expirant sous quatre-vingt-dix jours. L'établissement nomme un propriétaire par certificat, supervise les échéances, automatise l'émission et inscrit le scénario au prochain exercice de continuité.

### Post-quantique et crypto-agilité

#### Une menace différée mais déjà présente

L'algorithme de Shor (1994) casserait RSA, Diffie-Hellman et les courbes elliptiques sur un ordinateur quantique suffisamment puissant ; celui de Grover (1996) ne fait que réduire de moitié la sécurité symétrique, compensée par AES-256. Aucune machine de ce type n'existe et les estimations divergent, mais un adversaire peut enregistrer aujourd'hui pour déchiffrer demain (*harvest now, decrypt later*). Selon le raisonnement de Mosca, si la durée de confidentialité requise ($x$) plus le temps de migration ($y$) dépasse le délai d'apparition de la menace ($z$), soit $x + y > z$, il est déjà trop tard. Les données de santé, conservées vingt ans et sensibles toute une vie en génétique ou en psychiatrie, ont un $x$ très élevé.

#### Normes, hybridation et inventaire

| Norme (2024) | Algorithme | Fonction | Remplace |
|---|---|---|---|
| FIPS 203 | ML-KEM | Établissement de clé | ECDH, transport RSA |
| FIPS 204 | ML-DSA | Signature | RSA, ECDSA |
| FIPS 205 | SLH-DSA | Signature fondée sur le hachage | Racines, archives |

Le NIST a publié ces normes en août 2024 ; une signature plus compacte (FN-DSA, issue de Falcon) est en cours de normalisation et un second mécanisme d'établissement de clé, HQC, a été retenu en 2025. Une clé publique ML-KEM-768 pèse 1 184 octets et une signature ML-DSA-65 3 309 octets, contre quelques dizaines d'octets sur courbe elliptique : cartes à puce, dispositifs médicaux contraints et chaînes de certificats en ressentiront le poids. L'ANSSI recommande l'hybridation, qui combine un algorithme classique et un algorithme post-quantique pour rester sûr tant que l'un des deux résiste ; les navigateurs ont déployé dès 2024-2025 un échange hybride X25519 et ML-KEM. La crypto-agilité, capacité à changer d'algorithme sans réécrire les applications ni remplacer le matériel, se prépare par un inventaire cryptographique (le format CycloneDX propose depuis 2024 une nomenclature dédiée, la CBOM), par des clauses de marché exigeant des algorithmes paramétrables, et en traitant d'abord les flux traversant Internet ou les câbles sous-marins, les racines d'IGC et les signatures d'archives.

> **NOTE** — La transition post-quantique ne justifie aucune précipitation commerciale : méfiez-vous des offres « résistantes au quantique » propriétaires et privilégiez les produits qui implémentent les normes du NIST en mode hybride, conformément aux recommandations de l'ANSSI.

### Erreurs fréquentes et liste de contrôle

- **Chiffrement maison** — Algorithme propriétaire ou Base64 présenté comme chiffrement, contraire au principe de Kerckhoffs.
- **Vérification désactivée** — Contrôle de certificat coupé en recette et oublié en production.
- **Clé rangée avec les données** — Clé sur le même serveur ou dans la même sauvegarde que les données chiffrées.
- **Aléa prévisible** — Sels, jetons ou clés produits par un générateur non cryptographique.
- **Certificats orphelins** — Ni inventaire ni propriétaire : l'expiration est découverte par la panne.
- **Algorithmes figés** — SHA-1, 3DES ou RSA-1024 codés en dur dans une application ou un dispositif médical.

La liste suivante sert de base à une revue annuelle.

- [ ] Inventaire des certificats avec propriétaire et alertes à 60, 30 et 7 jours.
- [ ] TLS 1.2 au minimum, TLS 1.3 privilégié, vérification active sur tous les flux.
- [ ] Flux HL7, DICOM et API internes chiffrés ou isolés, authentification mutuelle si possible.
- [ ] Clés générées par un générateur cryptographique et stockées en HSM, KMS ou coffre.
- [ ] Séquestre hors ligne des clés de recouvrement, sous double contrôle, testé.
- [ ] Empreintes SHA-256 des sauvegardes et archives vérifiées avant restauration.
- [ ] Algorithmes obsolètes recensés et inscrits au plan de remplacement.
- [ ] Clauses de crypto-agilité et feuille de route post-quantique dans les marchés.

### En résumé

- La cryptographie apporte confidentialité, intégrité, authenticité et preuve, jamais la disponibilité ; elle concentre le secret dans des clés à gérer comme des actifs critiques.
- Seule la clé est secrète : refusez les algorithmes propriétaires, exigez normes ouvertes et bibliothèques maintenues.
- AES-GCM ou ChaCha20-Poly1305 sont les références symétriques ; nonces uniques et hiérarchie des clés conditionnent la sécurité.
- RSA, courbes elliptiques et ECDHE établissent les clés et signent ; la confidentialité persistante protège le trafic passé.
- SHA-256 et HMAC garantissent intégrité et origine ; un hachage sans clé n'anonymise pas un identifiant.
- Certificats X.509, IGC Santé et cartes CPx relient clés et identités ; inventorier et superviser les expirations évite des pannes majeures.
- La valeur d'une signature dépend de son niveau eIDAS et de sa vérifiabilité dans la durée, assurée par l'horodatage.
- La transition post-quantique se prépare dès maintenant : inventaire, crypto-agilité, hybridation.
