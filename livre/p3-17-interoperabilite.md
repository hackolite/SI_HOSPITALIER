## Interopérabilité, services numériques et coopération territoriale

L'interopérabilité permet à des organisations et à des systèmes différents d'échanger une information et de l'interpréter correctement pour une finalité autorisée. Un message techniquement transmis peut rester inutilisable si l'identité, le code, l'unité ou le contexte sont ambigus. Au Centre hospitalier des Alizés (CHA), qui compte de 150 à 300 interfaces actives (voir {{ch:sih-fondamentaux}}), une admission ou un résultat traverse plusieurs applications avant d'atteindre le professionnel qui en a besoin, puis franchit les murs de l'hôpital vers le médecin traitant, le patient ou les autres établissements du groupement hospitalier de territoire (GHT). Ce chapitre part de l'urbanisation et des standards, décrit le moteur d'intégration, le contrat et les tests qui rendent un flux fiable, puis l'ouverture vers les services nationaux et le territoire.

### Urbaniser avant de raccorder

L'urbanisation applique au système d'information la démarche d'un urbaniste : on ne relie pas chaque maison à toutes les autres, on découpe la ville en zones, quartiers et îlots, on trace des réseaux communs et on fixe des règles de construction. Dans le système d'information hospitalier (SIH), le découpage regroupe les fonctions en domaines stables, indépendants des logiciels : patient et venues, production de soins, plateaux techniques, pilotage et facturation, ressources, référentiels partagés, échanges. Placer chaque application dans les îlots qu'elle sert révèle recouvrements et trous fonctionnels.

Trois principes guident ensuite les raccordements. Le premier tient en une formule : une donnée, une source d'autorité. L'identité et les venues viennent de la gestion administrative du malade (GAM), la structure (pôles, unités, lits) du référentiel de structure, les professionnels de l'annuaire ; une application consommatrice ne corrige pas localement une donnée dont elle n'est pas la source, elle signale l'écart à la source. Le deuxième préfère des référentiels partagés à des copies qui divergent. Le troisième découple les applications par des échanges normalisés : l'émetteur publie un événement dans un format convenu sans connaître chaque destinataire, et une application peut être remplacée sans réécrire les autres. Le {{ch:cartographie-processus}} décrit la cartographie qui porte ce découpage, le {{ch:trajectoire-schema-directeur}} les principes d'architecture qui en découlent.

#### Du point à point au concentrateur

Relier directement les applications entre elles paraît rapide au début. Si chacune échange avec toutes les autres, n applications engendrent n(n−1)/2 liaisons bilatérales, soit n(n−1) flux orientés lorsque chaque sens constitue une interface distincte. Le tableau compare ce cas extrême à un modèle en étoile simplifié, avec un raccordement par application au moteur d'intégration (voir {{ch:sih-fondamentaux}}). Le nombre de flux métier, lui, ne diminue pas pour autant.

| Applications | Liaisons bilatérales | Flux orientés | Raccordements au concentrateur |
|---|---|---|---|
| 10 | 45 | 90 | 10 |
| 40 | 780 | 1 560 | 40 |
| 120 | 7 140 | 14 280 | 120 |

Aucun SIH n'atteint ce maximum, mais chaque interface point à point est un petit logiciel à maintenir, à superviser et à requalifier à chaque montée de version de l'une de ses extrémités : ce coût de possession justifie le concentrateur. Celui-ci ne supprime pas la complexité sémantique, qui se déplace dans ses règles de transformation, et devient un point unique de défaillance dont la redondance et la reprise se conçoivent avec le plan de continuité (voir {{ch:pca-pra}}).

### Quatre dimensions à réunir

L'interopérabilité technique établit la connexion et le transport ; l'interopérabilité syntaxique définit la structure du message ; l'interopérabilité sémantique donne le même sens aux champs et codes ; l'interopérabilité organisationnelle précise qui échange, pour quoi faire, selon quelle responsabilité et avec quel suivi. Une solution peut réussir sur trois dimensions et échouer sur la quatrième.

| Dimension | Exemple d'écart | Preuve recherchée |
|---|---|---|
| Technique | Connexion disponible, mais file bloquée | Test bout en bout, supervision |
| Syntaxique | Champ ou format interprété différemment | Message conforme au profil convenu |
| Sémantique | Même code utilisé avec des sens distincts | Terminologie et dictionnaire validés |
| Organisationnelle | Destinataire non habilité ou rejet sans propriétaire | Convention, procédure, responsabilités |

Les dimensions ne se règlent pas au même rythme : un accord technique s'obtient en quelques jours entre ingénieurs, alors qu'un accord sémantique exige que des métiers tranchent, par exemple le biologiste et le clinicien sur le code d'un examen, et qu'un accord organisationnel exige des signataires et un circuit de traitement des écarts. Le cadre européen d'interopérabilité (EIF, European Interoperability Framework) y ajoute une dimension juridique, rattachée ici à l'organisationnelle : un échange doit d'abord être permis.

### Les standards d'échange en santé

Selon l'usage, trois modèles coexistent : le message, émis lorsqu'un événement survient (une admission, un résultat validé) ; le document, objet clinique persistant dont un professionnel répond (un compte rendu) ; la ressource, interrogée à la demande par une interface de programmation (API, Application Programming Interface). L'organisation Health Level Seven (HL7), fondée en 1987 aux États-Unis, publie des standards pour les trois : la version 2 de ses messages, l'architecture de documents cliniques (CDA, Clinical Document Architecture) et les ressources d'interopérabilité rapide (FHIR, Fast Healthcare Interoperability Resources). L'imagerie a sa propre norme, Digital Imaging and Communications in Medicine (DICOM). Les profils d'Integrating the Healthcare Enterprise (IHE) combinent ces standards, et les terminologies leur donnent un sens partagé.

Un standard ne garantit ni qualité, ni sécurité, ni conformité : les systèmes en implémentent des versions, des extensions locales ou des champs obligatoires différents. Le profil retenu est donc nommé, versionné et illustré par des exemples de messages conformes et rejetés.

#### HL7 version 2 : le message événementiel

La version 2 de HL7, apparue à la fin des années 1980, reste la langue commune des flux internes de l'hôpital. Un message se compose de segments, un par ligne, identifiés par trois caractères ; les champs y sont séparés par « | », les composants par « ^ », les répétitions par « ~ », séparateurs que déclare l'en-tête. Le segment MSH (en-tête) indique l'émetteur, le destinataire, le type de message et sa version ; EVN décrit l'événement ; PID identifie le patient ; PV1 décrit la venue ; ORC et OBR portent la demande d'examen ; OBX contient chaque résultat élémentaire. Les messages de gestion administrative (ADT, Admission, Discharge, Transfer) diffusent l'admission (A01), le transfert (A02), la sortie (A03), la mise à jour des informations du patient (A08) ou la fusion de deux identités (A40), dont le {{ch:identite-admissions}} décrit les conséquences. Les demandes circulent en messages ORM ou OML, les résultats en messages ORU, dont le {{ch:plateaux-techniques-urgences}} donne un exemple.

Le message suivant, entièrement fictif, annonce l'admission d'une patiente en médecine.

```text
MSH|^~\&|GAM|CHA|EAI|CHA|20251103084512-0400||ADT^A01^ADT_A01|GAM0045812|P|2.5
EVN||20251103084500-0400
PID|1||400123^^^CHA^PI||FICTIF^ALICE||19800101|F||||||||||||||||||||||||PROV
PV1|1|I|MED2^204^1^CHA||||||||||||||||2025110300017
```

Le champ `MSH-9` donne le type de message, l'événement et la structure (`ADT^A01^ADT_A01`). L'accusé de réception reprend l'identifiant `MSH-10` ; associé à l'émetteur, il aide à repérer les doublons lors d'un rejeu. `PID-3` porte l'identifiant permanent du patient (IPP) 400123, de type PI, attribué par le CHA ; une répétition après le séparateur `~` permet d'ajouter le matricule de l'identité nationale de santé (INS) lorsque l'identité est qualifiée. Dans cet exemple, `PID-32` indique que l'identité est provisoire. Les codes `PROV`, `QUAL` et le type `INS` utilisés dans ce chapitre sont des conventions pédagogiques locales, pas une table de codes normative. `PV1-3` situe la patiente (unité MED2, chambre 204, lit 1) et `PV1-19` donne le numéro de venue. Le suffixe `-0400` des horodatages indique le décalage avec le temps universel.

La norme laisse de nombreux champs optionnels, d'où des variantes entre logiciels. Pour les identités et les mouvements, on consulte le profil IHE de gestion administrative des patients (PAM, Patient Administration Management, homonyme du sigle de la gestion des accès à privilèges) et la version de son extension française retenue au contrat. Les spécifications d'Interop'Santé précisent notamment les événements, les champs obligatoires et des segments propres, dits segments Z, comme ZBE qui décrit le mouvement. En biologie, le format HPRIM, d'origine française, coexiste encore avec HL7 v2 (voir {{ch:plateaux-techniques-urgences}}). Le protocole de transport MLLP (Minimal Lower Layer Protocol), courant pour HL7 v2, n'apporte pas à lui seul de chiffrement (voir {{ch:chiffrement}}).

#### HL7 CDA : le document clinique structuré

CDA, dont la version 2 (R2) date de 2005, décrit en XML (Extensible Markup Language) un document persistant, attesté par un professionnel et lisible par un humain. L'en-tête identifie notamment le patient, l'auteur, la date et le type de document, codé. Le corps peut être un fichier encapsulé, typiquement un PDF (niveau 1), être découpé en sections titrées et codées (niveau 2) ou porter, en plus du texte, des entrées codées exploitables par un logiciel (niveau 3), comme des résultats ou des traitements de sortie. Le texte lisible fait foi : si les entrées codées le contredisent, l'humain et le logiciel ne lisent plus le même document, défaut que la recette recherche.

Le Cadre d'interopérabilité des systèmes d'information de santé (CI-SIS), publié par l'Agence du numérique en santé (ANS), comprend des volets de contenu qui contraignent CDA pour chaque type de document : lettre de liaison à la sortie d'hospitalisation, compte rendu d'examens de biologie médicale, compte rendu d'imagerie, synthèse médicale ou compte rendu opératoire, entre autres (intitulés et versions à vérifier). Ces documents, déposés au dossier médical partagé (DMP) ou envoyés par messagerie sécurisée, ne sont réutilisables sans ressaisie qu'à la mesure de leur structuration.

#### HL7 FHIR : des ressources et des API

FHIR découpe l'information en ressources : `Patient`, `Encounter` (venue), `Observation` (résultat ou mesure), `DiagnosticReport` (compte rendu d'examens), `DocumentReference` (référence à un document), parmi plus d'une centaine. Avec une API REST (*Representational State Transfer*), on peut les lire, les rechercher, les créer ou les modifier, en JSON (*JavaScript Object Notation*) ou en XML. La connexion doit être protégée. Un profil précise les contraintes propres à un usage (éléments obligatoires, jeux de valeurs, extensions) ; les profils sont réunis dans des guides d'implémentation. En France, Interop'Santé publie des profils de base dits FR Core, et l'ANS des guides pour plusieurs services nationaux. L'exemple suivant transcrit en FHIR R4 le résultat corrigé de kaliémie du {{ch:plateaux-techniques-urgences}}.

```json
{
  "resourceType": "Observation",
  "status": "corrected",
  "code": {
    "coding": [
      {
        "system": "http://loinc.org",
        "code": "2823-3",
        "display": "Potassium [Moles/volume] in Serum or Plasma"
      }
    ]
  },
  "subject": {"reference": "Patient/900001"},
  "effectiveDateTime": "2025-03-12T07:40:00-04:00",
  "issued": "2025-03-12T11:40:00-04:00",
  "valueQuantity": {
    "value": 4.1,
    "unit": "mmol/L",
    "system": "http://unitsofmeasure.org",
    "code": "mmol/L"
  }
}
```

Le statut corrected correspond à la valeur C du champ OBX-11 en HL7 v2 ; le code 2823-3 provient de la terminologie LOINC (Logical Observation Identifiers Names and Codes) et l'unité suit UCUM (Unified Code for Units of Measure). FHIR complète HL7 v2 plutôt qu'il ne le remplace : les flux massifs et éprouvés, mouvements et résultats, restent souvent en v2, tandis que FHIR sert les nouveaux usages (applications mobiles, portails, plateformes nationales, requêtes ponctuelles). Exposer une API ouvre aussi une porte : l'autorisation des applications repose sur OAuth 2.0 et SMART on FHIR, l'authentification des professionnels sur Pro Santé Connect (voir {{ch:iam}}).

#### DICOM et l'imagerie

DICOM définit le format des objets d'imagerie et les services d'échange entre modalités, archives et consoles ; ses services web, dits DICOMweb, le rapprochent de FHIR. Le {{ch:plateaux-techniques-urgences}} en présente les flux, de la liste de travail des modalités au partage d'images.

#### IHE : des profils d'intégration

IHE, initiative lancée en 1998 par des associations nord-américaines de radiologie et d'informatique de santé, ne crée pas de standard : elle décrit, pour un cas d'usage, des acteurs et des transactions qui combinent des standards existants ; ces profils d'intégration sont regroupés par domaine dans des cadres techniques. Lors des connectathons, les industriels testent leurs logiciels les uns contre les autres ; leurs déclarations d'intégration listent les profils pris en charge. Un marché peut les exiger avec les preuves de tests (voir {{ch:achats-exploitation}}), mais une déclaration ne prouve pas l'intégration dans le système d'information local.

| Profil IHE | Objet et usage hospitalier |
|---|---|
| PAM | Diffuser identités et mouvements de la GAM vers les applications abonnées |
| PDQ, PDQm (Patient Demographics Query) | Rechercher un patient par ses traits dans le serveur d'identités |
| PIX, PIXm (Patient Identifier Cross-referencing) | Faire correspondre les IPP des établissements d'un GHT |
| XDS.b (Cross-Enterprise Document Sharing) | Partager des documents entre structures, modèle des transactions du DMP |
| XDS-I.b (XDS for Imaging) | Partager des examens d'imagerie entre sites |
| SWF.b (Scheduled Workflow) | Enchaîner l'imagerie, de la demande au compte rendu |
| LTW (Laboratory Testing Workflow) | Enchaîner la biologie, de la demande au résultat corrigé |
| ATNA (Audit Trail and Node Authentication) | Authentifier mutuellement les nœuds et tracer les accès |
| CT (Consistent Time) | Synchroniser les horloges pour des horodatages cohérents |
| DEC (Device Enterprise Communication) | Transmettre les paramètres des moniteurs au dossier de soins |

Les profils suffixés « m » reposent sur FHIR, tout comme MHD (Mobile access to Health Documents), pendant de XDS.b. Un partage régional de documents combine ainsi PIX ou PDQ pour l'identité, XDS.b ou MHD pour les documents, ATNA pour la sécurité (voir {{ch:cryptographie}} et {{ch:traces-journalisation}}) et CT pour l'heure.

#### Terminologies et nomenclatures

L'interopérabilité sémantique repose sur des terminologies partagées et sur des jeux de valeurs, c'est-à-dire des listes de codes autorisés pour un champ donné.

| Terminologie | Ce qu'elle code | Usage hospitalier |
|---|---|---|
| Classification internationale des maladies, 10e révision (CIM-10) | Diagnostics | Codage des séjours, statistiques |
| Classification commune des actes médicaux (CCAM) | Actes médicaux | Codage et facturation des actes |
| LOINC | Examens de biologie, observations, types de documents | Résultats, antériorités, documents partagés |
| SNOMED CT (Systematized Nomenclature of Medicine Clinical Terms) | Concepts cliniques fins | Problèmes, allergies, observations |
| Classification anatomique, thérapeutique et chimique (ATC) | Substances médicamenteuses | Analyse pharmaceutique, consommations |
| UCUM | Unités de mesure | Unités des résultats et des posologies |

Le codage des séjours utilise une version de la CIM-10 adaptée par l'Agence technique de l'information sur l'hospitalisation (ATIH) ; la onzième révision, en vigueur à l'Organisation mondiale de la santé depuis 2022, n'y est pas encore adoptée (calendrier à vérifier). L'ANS diffuse plusieurs terminologies, dont SNOMED CT et une version française de LOINC, publie les nomenclatures des objets de santé (NOS), jeux de valeurs du CI-SIS, et les rend consultables sur un serveur multi-terminologies (SMT), dont le périmètre est à vérifier.

Chaque établissement maintient des tables de correspondance entre ses codes locaux et ces référentiels : examens du laboratoire, unités fonctionnelles, livret des médicaments. Ces tables sont des actifs, avec un propriétaire métier, un historique des versions et une règle pour les codes inconnus qui produit un rejet ou une alerte, jamais un classement par défaut dans une rubrique « autres ». Un changement d'automate ou de technique de dosage peut justifier un nouveau code LOINC : la mise à jour de la table fait partie du projet de laboratoire.

### Le cadre national et européen

Le CI-SIS, élaboré par l'ANS avec industriels et professionnels, fixe les standards de l'échange et du partage de données de santé, en couches : transport (protocoles et sécurisation), services (partage de documents, gestion d'identité, annuaire, souvent sur des profils IHE dotés d'extensions françaises) et contenus (volets décrivant documents et données). L'article L1110-4-1 du Code de la santé publique prévoit la conformité des systèmes d'information traitant des données de santé à des référentiels d'interopérabilité et de sécurité élaborés par l'ANS (liste et opposabilité à vérifier) ; le contrat d'interface cite donc le volet et la version retenus. La doctrine du numérique en santé (édition en vigueur à vérifier) dessine l'architecture cible nationale, référentiels et services socles compris : c'est la meilleure carte des briques auxquelles un SIH se raccorde.

Le volet numérique du Ségur de la santé, engagé en 2021, a combiné deux mécanismes (voir {{ch:modeles-maturite}}). Les éditeurs font référencer leurs logiciels par l'ANS au regard de dossiers de spécifications publiés par catégorie et par vagues : dossier patient informatisé (DPI), plateforme d'intermédiation chargée des envois vers le DMP et la messagerie, biologie, imagerie, entre autres. Les établissements reçoivent des financements à l'usage, dits SUN-ES (Ségur usage numérique en établissements de santé), conditionnés à des indicateurs comme la part de documents envoyés avec une INS qualifiée (catégories, vagues et indicateurs à vérifier). Le référencement atteste qu'un logiciel sait produire et envoyer, non que le paramétrage, les identités et l'usage suivent : seuls les indicateurs de flux le révèlent.

À l'échelle européenne, le règlement (UE) 2025/327 relatif à l'espace européen des données de santé (EHDS, European Health Data Space) impose aux systèmes de dossiers médicaux électroniques des composants harmonisés d'interopérabilité et de journalisation pour des catégories prioritaires : résumé patient, prescription et dispensation électroniques, résultats de biologie, imagerie, comptes rendus de sortie. Son application s'échelonne de 2027 au début de la décennie suivante (calendrier à vérifier ; voir {{ch:cadre-juridique}}). L'établissement demande donc aux éditeurs leur feuille de route de conformité.

### Le moteur d'intégration et la gestion des flux

L'intégration d'applications d'entreprise (EAI, Enterprise Application Integration) fait communiquer les applications par un moteur central plutôt que par des liaisons directes. Le moteur reçoit les messages par des connecteurs adaptés à chaque application (MLLP, fichiers, services web, API FHIR) ; il les transforme et transcode les codes locaux ; il les route vers les destinataires abonnés ; il orchestre des enchaînements, par exemple rechercher l'identité avant de transmettre un document ; il conserve les messages dans des files persistantes qui absorbent l'indisponibilité d'un destinataire et préservent l'ordre des événements d'un même patient ; il gère acquittements et rejeu, et alimente supervision, alertes et journaux. Le catalogue des flux recense pour chacun l'émetteur, les destinataires, les événements, le format, la criticité, le propriétaire et le contrat : sans lui, aucune montée de version ne peut être évaluée.

Le concentrateur, ou modèle en étoile (hub and spoke), qui centralise transformations et routage, domine à l'hôpital. Le bus de services d'entreprise (ESB, Enterprise Service Bus) répartit ces fonctions et expose des services réutilisables. La passerelle d'API expose des interfaces web, notamment FHIR, avec authentification, quotas, versions et journalisation : elle complète le moteur sans le remplacer. Les intergiciels entre automates et système de gestion de laboratoire (SGL) ou entre modalités et archive d'images relèvent du plateau technique, mais leurs flux figurent aussi au catalogue.

#### Transmis, accepté, intégré

Trois niveaux de preuve se superposent. L'accusé de transport, au niveau de la connexion ou du protocole web, signifie seulement que les octets sont arrivés. L'accusé applicatif HL7 est un message dont le segment MSA reprend l'identifiant du message reçu : en mode original, il vaut AA (accepté), AE (erreur) ou AR (rejeté) ; en mode amélioré, un accusé d'acceptation (CA, CE, CR) confirme la prise en charge, puis un accusé d'application (AA, AE, AR) le traitement. L'intégration métier, enfin, signifie que l'information est visible dans le bon dossier et déclenche ce qu'elle doit déclencher. Or beaucoup d'implémentations renvoient AA dès la réception : le contrat précise ce que signifie chaque accusé, et la recette le vérifie.

Lorsqu'un message est rejeté, deux politiques s'opposent. Arrêter la file préserve l'ordre des événements mais bloque tous les messages suivants ; dériver le message en file d'erreurs laisse passer le flux, au risque qu'une sortie arrive avant l'admission qu'elle clôt. Le choix est une décision métier propre à chaque flux : pour les mouvements, l'ordre prime souvent ; pour les résultats, la continuité. Le rejeu doit être idempotent : grâce à l'identifiant du message, un message rejoué deux fois ne crée pas deux résultats.

#### Organiser et superviser

Un moteur d'intégration est un service, pas un équipement que l'on installe puis oublie. Une équipe d'intégration conçoit, paramètre et supervise les flux ; chaque flux a un propriétaire métier qui décide des règles et arbitre les rejets, le laboratoire pour les résultats, le bureau des entrées pour les mouvements ; une astreinte couvre nuits et week-ends, car un flux de résultats bloqué à 2 h du matin est un risque clinique. La supervision porte sur les flux et non sur le seul serveur : un moteur « vert » peut transporter des messages intégrés nulle part.

| Indicateur | Ce qu'il révèle | Seuil d'alerte indicatif |
|---|---|---|
| Messages en attente par file | Destinataire lent ou arrêté | Croissance continue pendant 10 min |
| Âge du plus ancien message en attente | Blocage, même à faible volume | Plus de 5 min pour mouvements et résultats |
| Taux de rejet par flux | Défaut de qualité, changement chez l'émetteur | Écart net à la moyenne du flux |
| Rejets non traités | Données absentes des dossiers | Rejet sans responsable après 24 h |
| Délai de bout en bout (médiane, 95e centile) | Attente réelle des utilisateurs | Dépassement du délai contractuel |
| Messages reçus par heure | Émetteur devenu silencieux | Aucun message sur une plage active |

Ces seuils se recalent sur chaque flux. Le dernier indicateur est souvent oublié : un émetteur arrêté ne produit aucune erreur, seulement un silence.

Le moteur voit passer toutes les données et ses journaux en contiennent : comptes d'administration nominatifs via un bastion, segmentation réseau (voir {{ch:securite-reseau}}), accès restreint aux journaux, authentification mutuelle des nœuds selon ATNA (voir {{ch:cryptographie}}). Les flux HL7 v2 encore en clair suivent une feuille de route de chiffrement ou de confinement, en commençant par ceux qui quittent le site (voir {{ch:chiffrement}}).

Au CHA, un flux particulier exige un IPP et une identité qualifiée avec son matricule INS. L'extrait suivant vérifie la présence de ces éléments dans un message fictif à un seul patient, avec les séparateurs usuels. Dans chaque répétition de `PID-3`, le premier composant contient la valeur et le cinquième son type. Un type sans valeur ne suffit pas.

```python
def anomalies_identite(message: str) -> list[str]:
    """Contrôle de présence pour le flux fictif du CHA."""
    patients = [s.split("|") for s in message.split("\r") if s.startswith("PID|")]
    if len(patients) != 1:
        return ["un seul segment PID attendu"]
    pid = patients[0]
    identifiants = pid[3] if len(pid) > 3 else ""
    statut = pid[32] if len(pid) > 32 else ""
    types = set()
    for identifiant in identifiants.split("~"):
        composants = identifiant.split("^")
        if len(composants) >= 5 and composants[0].strip():
            types.add(composants[4])

    motifs = [] if "PI" in types else ["IPP absent de PID-3"]
    if statut != "QUAL":
        motifs.append(f"identité non qualifiée ({statut or 'statut absent'})")
    elif "INS" not in types:
        motifs.append("identité qualifiée sans matricule INS")
    return motifs


msh = "MSH|^~\\&|EAI|CHA|DPI|CHA|20251103084512-0400||ADT^A08|M0045812|P|2.5"
for pid3, statut in [
    ("400123^^^CHA^PI", "PROV"),
    ("400124^^^CHA^PI~000000000000000^^^INS-NIR^INS^^20250101", "QUAL"),
    ("400125^^^CHA^PI~^^^INS-NIR^INS", "QUAL"),
    ("", ""),
]:
    pid = "|".join(["PID", "1", "", pid3] + [""] * 28 + [statut])
    motifs = anomalies_identite(msh + "\r" + pid)
    print(pid3[:6] or "(vide)", "->", " ; ".join(motifs) or "champs présents")
```

L'exécution produit le résultat suivant.

```text
400123 -> identité non qualifiée (PROV)
400124 -> champs présents
400125 -> identité qualifiée sans matricule INS
(vide) -> IPP absent de PID-3 ; identité non qualifiée (statut absent)
```

« Champs présents » ne valide ni le matricule fictif, ni l'identité, ni le droit d'envoyer. En production, une bibliothèque HL7 interprète le profil convenu ; l'application vérifie notamment les autorités d'attribution et la cohérence avec le référentiel d'identité. Les rejets sont tracés sans recopier le message dans les journaux courants. Le matricule INS ne peut servir à référencer des données que si l'identité est qualifiée (voir {{ch:identite-admissions}}).

### Définir un contrat d'interface

Le contrat décrit l'événement, les systèmes émetteur et destinataire, les identifiants, les données minimales, le format et sa version, le transport, l'authentification, le chiffrement, les contrôles, les accusés, les rejets, les délais, la journalisation, la conservation et le traitement des incidents. Il précise aussi les responsabilités de chaque organisation, les destinataires autorisés, les règles de changement et la fin de service.

La protection des données et le secret s'examinent avec les responsables compétents avant la mise en œuvre : qu'un standard permette un champ ne signifie pas qu'il faille le transmettre ; minimisation, finalité, habilitations et base juridique se jugent selon le contexte.

```text
Événement métier
  -> contrôle de l'identité et du contexte
  -> construction et validation du message
  -> transport authentifié et journalisé
  -> accusé de réception ou rejet explicite
  -> rapprochement par le destinataire
  -> suivi de l'écart et réconciliation après reprise
```

Le contrat devient vérifiable lorsqu'il est quantifié. Pour le flux des résultats de biologie vers le DPI du CHA, il fixe par exemple les engagements suivants (valeurs fictives).

| Rubrique | Exemple au CHA |
|---|---|
| Profil et version | HL7 v2.5, message ORU^R01, profil LTW, écarts locaux listés en annexe |
| Exemples | Messages conformes et messages à rejeter, joints au contrat |
| Volumétrie | 6 000 résultats par jour, pointe de 900 par heure entre 7 h et 10 h |
| Délai | 95 % des résultats visibles dans le dossier en moins de 2 min |
| Plages horaires | Service continu, maintenance annoncée sept jours avant, hors pointe |
| Changements | Préavis de 60 jours pour tout code ou version, rejeu des messages de référence |
| Fin de service | Arrêt daté, archivage des traces, révocation des comptes et certificats |

Versionné, le contrat est référencé dans le catalogue des flux ; toute évolution d'un émetteur passe par une demande de changement qui identifie les flux touchés et les tests à rejouer, clauses reprises dans les marchés (voir {{ch:achats-exploitation}}). La fin de service compte autant que l'ouverture : un flux abandonné mais resté actif envoie encore des données à un destinataire qui n'en a plus l'usage.

### Tester et qualifier les interfaces

La recette couvre les cas nominaux et les défauts : identité provisoire ou corrigée, homonymie, champ absent, code inconnu, doublon de message, retard, indisponibilité, rejet du destinataire, reprise après coupure et modification de version. On vérifie à la fois le contenu, le sens métier, les droits et la preuve de réception. Un message rejeté doit être visible, attribué et traité ; une file d'attente silencieuse est une rupture de service.

La qualification suppose des environnements distincts de la production : une recette où chaque interface est testée isolément, puis une préproduction qui reproduit l'enchaînement complet. Les tests utilisent des données fictives ou un environnement de recette conforme aux règles de sécurité ; les services nationaux proposent leurs propres environnements de test (modalités à vérifier). Les essais de charge sont proportionnés, autorisés et coordonnés avec les équipes d'exploitation ; ils ne sont pas effectués sur un système clinique en production sans procédure approuvée.

Des outils publics contrôlent la conformité : la plateforme Gazelle, issue de la communauté IHE, valide messages HL7 v2, documents CDA et ressources FHIR ; le validateur de HL7 vérifie une ressource FHIR au regard de ses profils ; l'ANS propose des outils de test pour certains volets du CI-SIS (à vérifier). Ces outils jugent la syntaxe et une partie de la sémantique, pas le rapprochement dans le dossier.

La non-régression repose sur une bibliothèque de messages de référence, cas nominaux et limites (correction, annulation, fusion, caractères accentués, valeurs extrêmes), associés au résultat attendu et rejoués à chaque montée de version de l'émetteur, du destinataire ou du moteur, comme après toute modification d'une table de correspondance. La campagne de qualification se juge sur des critères de sortie fixés à l'avance : cas critiques passés, aucune anomalie bloquante ouverte, anomalies mineures acceptées par écrit par le propriétaire du flux, alertes testées jusqu'au téléphone d'astreinte, retour arrière répété, pointe de volumétrie absorbée.

> **ASTUCE** — Une dizaine de messages de référence fictifs par flux, rejoués avant chaque montée de version, révèlent en quelques minutes les régressions que les utilisateurs découvriraient en plusieurs semaines.

**Scénario fictif — résultat transmis mais non intégré.** Un résultat de laboratoire apparaît dans les journaux de transport comme délivré, mais n'est pas visible dans le dossier. L'analyse distingue l'accusé du serveur de l'intégration métier : l'identifiant local n'est pas rapproché, le message reste en attente et aucune alerte n'est adressée à l'équipe. Le contrat de flux est complété par un accusé applicatif et une file de rejets surveillée.

### S'ouvrir vers la ville et les services nationaux

Au-delà de ses murs, l'établissement se raccorde à des services dont les prérequis diffèrent. Interroger un annuaire, envoyer un message à un confrère et déposer un document dans le DMP sont trois opérations distinctes. Pour chacune, le contrat précise qui s'authentifie, comment le patient est identifié s'il y a lieu et sur quelle base les données peuvent être partagées.

Mon espace santé, généralisé en 2022 sauf opposition, réunit le DMP, une messagerie avec les professionnels, un agenda et un catalogue de services référencés. Pour alimenter le DMP, l'établissement vérifie la qualification de l'INS et la liste des documents à déposer : lettre de liaison à la sortie, comptes rendus, résultats de biologie, par exemple. Le patient peut masquer un document, bloquer l'accès d'un professionnel et consulter l'historique des accès. La consultation par un professionnel dépend de sa participation aux soins, de ses habilitations et des règles d'information et de consentement applicables. Le DMP est un dossier de partage : il ne remplace ni le DPI de l'établissement ni sa conservation (voir {{ch:dossier-patient-medicament}}).

La messagerie sécurisée de santé (MSSanté) forme un espace de confiance entre opérateurs engagés à respecter son référentiel. Les boîtes des professionnels sont personnelles, organisationnelles (un secrétariat) ou applicatives (un logiciel qui envoie ou intègre des documents). L'établissement tient à jour ses adresses dans l'annuaire santé, envoie la lettre de liaison au médecin traitant, intègre les messages reçus dans le bon dossier et traite les retours en erreur. La messagerie de Mon espace santé relie aussi le patient aux professionnels. Les règles d'identification dépendent du destinataire et du contenu : un échange entre professionnels sans donnée de patient n'exige pas d'INS ; pour adresser un document au patient dans Mon espace santé, il faut disposer de son INS qualifiée.

Le téléservice INSi récupère et vérifie l'INS (voir {{ch:identite-admissions}}) et Pro Santé Connect fédère l'authentification des professionnels (voir {{ch:iam}}). Le tableau suivant les situe parmi les autres services, dont le répertoire opérationnel des ressources (ROR), l'annuaire santé, fondé notamment sur le répertoire partagé des professionnels intervenant dans le système de santé (RPPS), et les services des groupements régionaux d'appui au développement de la e-santé (GRADeS), comme le partage d'images (voir {{ch:plateaux-techniques-urgences}}).

| Service | À quoi il sert | Ce que l'établissement doit faire | Prérequis |
|---|---|---|---|
| INSi | Récupérer et vérifier l'INS | Interroger à l'admission, traiter les échecs | Logiciel compatible, carte ou certificat |
| DMP | Partager des documents avec le patient et la ville | Déposer les documents attendus, suivre les rejets | INS qualifiée, certificat, information du patient |
| MSSanté | Échanger entre professionnels et avec le patient | Publier les boîtes, intégrer les messages, traiter les erreurs | Opérateur de confiance, annuaire à jour |
| Pro Santé Connect | Authentifier les professionnels | Raccorder les applications concernées | CPS ou e-CPS, identifiant RPPS |
| Ordonnance numérique | Transmettre la prescription au pharmacien | Équiper la prescription de sortie | Logiciel compatible, calendrier à vérifier |
| ROR | Décrire l'offre et les capacités | Tenir à jour unités, activités, lits | Référentiel de structure fiable |
| Annuaire santé | Identifier professionnels et structures | Synchroniser l'annuaire interne | Identifiants nationaux contrôlés |
| Services régionaux | Coordination, télésanté, images | Contractualiser, intégrer au SIH | Convention, habilitations |

L'interconnexion ne remplace pas l'information des personnes, l'identitovigilance, le contrôle du destinataire ou les règles d'accès. Une donnée accessible via un service ne doit pas être consultée ou rediffusée sans motif autorisé.

> **ATTENTION** — Un document refusé faute d'INS qualifiée ne prévient pas le médecin qui a signé la lettre de liaison : sans indicateur de rejets suivi, l'établissement croit partager des documents jamais arrivés.

### Coopérer à l'échelle du territoire

La coopération territoriale ajoute les différences d'organisation, de calendrier, de référentiels et de gouvernance entre établissements. Un GHT peut mutualiser certaines fonctions sans imposer une application identique pour tous les métiers. Les frontières et responsabilités se documentent dans les conventions, les contrats et les fiches de flux.

Dans le GHT fictif des Alizés, la convergence suit l'ordre des dépendances : l'identité d'abord, le dossier ensuite. Un DPI commun réduit le nombre d'interfaces mais impose un paramétrage partagé ; des DPI distincts et interfacés préservent des spécificités, comme celles de la santé mentale, au prix d'un catalogue de flux plus riche. Dans les deux cas, il faut rapprocher les identités sous le contrôle de l'identitovigilance de territoire, par exemple avec un serveur de rapprochement (MPI, Master Patient Index) qui maintient les correspondances entre IPP. Il faut aussi des annuaires et des référentiels de structure communs. Le {{ch:ght}} détaille la convergence et ses jalons.

Les flux partagés exigent une gouvernance commune : un propriétaire par flux, une supervision qui dépasse les murs de l'établissement support, une astreinte qui sait qui appeler la nuit chez le voisin, une convention qui désigne qui corrige une identité erronée propagée au territoire. Avec le médico-social et la ville, médecins traitants, communautés professionnelles territoriales de santé (CPTS) et dispositifs d'appui à la coordination (DAC), les services socles priment sur des interfaces spécifiques à chaque partenaire.

L'insularité pèse sur chacun de ces flux. Les services nationaux et une partie des hébergeurs sont en métropole : une coupure des câbles sous-marins rend indisponibles l'INSi, le DMP, la messagerie et Pro Santé Connect, alors que les flux internes continuent. Les files doivent absorber plusieurs jours d'envois sans perte, et le mode dégradé prévoir l'admission sans INS puis la reprise ordonnée des rejets, à éprouver lors de l'exercice de perte des liaisons proposé au {{ch:ght}}. Le décalage horaire de cinq à six heures déplace enfin les fenêtres de maintenance : une intervention annoncée à 22 h, heure de Paris, tombe à 16 h ou 17 h en Martinique, en pleine activité ; les contrats fixent donc le fuseau de référence.

### Deux incidents de flux au CHA

**Scénario fictif — lettres de liaison absentes du DMP.** Six mois après l'ouverture de l'envoi automatique des lettres de liaison au DMP, l'indicateur mensuel des envois rejetés, examiné en comité d'identitovigilance, passe de 4 % à 15 % en cardiologie. Les admissions programmées ont été déplacées vers une pré-admission à distance : l'INS y est récupérée par le téléservice, mais aucun justificatif n'est contrôlé et les identités restent « récupérées ». La plateforme d'intermédiation refuse les lettres, le rejet n'atteint qu'une file technique et les patients ne trouvent pas leurs documents dans Mon espace santé. Le CHA rétablit le contrôle du justificatif à la première venue, donne au bureau des entrées la liste des documents en attente, automatise le renvoi après qualification et publie l'indicateur par service.

**Scénario fictif — un code changé sans préavis.** Un dimanche, le SGL passe à une nouvelle version qui accompagne un changement d'automate : le code local du potassium change, comme le code LOINC associé. Le DPI renvoie des accusés positifs, mais ni la table de correspondance du moteur ni le DPI ne connaissent le nouveau code : les résultats tombent dans la rubrique « autres examens », hors des antériorités, et la règle d'alerte sur la kaliémie, fondée sur le code, ne voit plus rien. Le mercredi, une interne s'étonne qu'une kaliémie à 6,4 mmol/L n'ait déclenché aucune alerte. Le CHA impose le rejeu des messages de référence avant toute montée de version du SGL, remplace le classement par défaut par un rejet avec alerte, exige contractuellement un préavis pour tout changement de code et suit chaque jour les codes non reconnus.

### Erreurs fréquentes

- **Confondre transmis et intégré** — Un accusé de transport ou un accusé HL7 positif ne prouve pas que l'information est visible dans le bon dossier.
- **Choisir le format avant le besoin** — Débattre de FHIR ou de HL7 v2 avant de définir l'événement, le destinataire, la finalité et la responsabilité produit des interfaces conformes et inutiles.
- **Laisser les tables de correspondance sans propriétaire** — Un code ajouté chez l'émetteur sans mise à jour de la table casse silencieusement antériorités et alertes.
- **Tolérer le point à point « provisoire »** — Une liaison directe ouverte dans l'urgence échappe au catalogue et à la supervision, et finit par durer.
- **Superviser le serveur plutôt que les flux** — Un moteur disponible peut transporter des messages bloqués ou rejetés ; l'âge des messages en attente et le silence d'un émetteur sont les vrais signaux.
- **Confondre INS récupérée et INS qualifiée** — Le contrôle avant dépôt au DMP évite les rejets et les erreurs de rattachement.
- **Oublier la non-régression** — Une montée de version sans rejeu des messages de référence reporte les tests sur les patients.
- **Ignorer le fuseau horaire** — Des horodatages sans décalage et des horloges non synchronisées faussent l'ordre des événements et la preuve des traces.

### Liste de contrôle

- [ ] Chaque donnée partagée a une source d'autorité désignée.
- [ ] Tout flux, même direct, figure au catalogue avec un propriétaire métier.
- [ ] Chaque flux a un contrat versionné : profil, exemples, volumétrie, délais, changements, fin de service.
- [ ] Le sens des accusés est défini et l'intégration métier vérifiée de bout en bout.
- [ ] Les tables de correspondance ont un propriétaire, un historique et une règle pour les codes inconnus.
- [ ] La supervision suit files, âge des messages, rejets et silences, et alerte l'astreinte.
- [ ] Des messages de référence sont rejoués à chaque montée de version.
- [ ] Les flux HL7 v2 en clair ont un plan de chiffrement ou de confinement.
- [ ] L'INS est qualifiée avant dépôt au DMP ; l'adressage MSSanté est vérifié selon le destinataire et les rejets des deux circuits sont suivis.
- [ ] Les contrats fixent le fuseau de référence et le mode dégradé en cas de coupure avec la métropole.

### En résumé

Un flux interopérable transporte une information compréhensible, attendue et autorisée ; sa qualité se vérifie de bout en bout, du déclencheur métier au traitement par le destinataire. L'urbanisation désigne la source de chaque donnée et fait passer les échanges par un moteur d'intégration ; restent à réunir les dimensions technique, syntaxique, sémantique et organisationnelle. Les standards (HL7 v2 pour les événements, CDA pour les documents, FHIR pour les API, DICOM pour l'imagerie), combinés par IHE et précisés par le CI-SIS, ne valent que par des profils nommés et versionnés, des terminologies maintenues et des tables de correspondance qui ont un propriétaire.

Le moteur d'intégration est un service, avec une équipe, une astreinte, des propriétaires de flux et une supervision des files, des rejets et des silences. Le contrat d'interface et la qualification, avec des messages de référence rejoués à chaque version, font d'un raccordement un engagement vérifiable. L'ouverture vers Mon espace santé, le DMP, la messagerie sécurisée et le territoire repose sur les règles d'identification propres à chaque flux, l'authentification des professionnels et le respect des droits des patients. En Martinique, elle doit aussi résister aux coupures des liaisons et au décalage horaire.
