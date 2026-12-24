## Le cadre juridique de la sécurité du SI de santé

La sécurité d'un SI hospitalier ne se décide pas seulement en salle serveurs : un empilement de textes européens et nationaux fixe des obligations, désigne des responsables et organise des contrôles. Ce chapitre parcourt ce cadre, de la protection des données aux règlements européens qui le redessinent d'ici 2030, en passant par le secret, l'hébergement, les certifications, les référentiels publics, les incidents, le droit pénal, les archives, le droit du travail, la responsabilité médicale face aux outils numériques et les logiciels dispositifs médicaux. Il ne s'agit pas de faire du RSSI un juriste, mais de lui permettre de savoir quel texte fonde quelle exigence, qui en répond et quelle preuve produire. Les références sont arrêtées en décembre 2026 : tout point signalé « à vérifier » doit être confronté à la version en vigueur avec le juriste ou le DPO.

Trois étages coexistent. Les règlements européens (RGPD, règlement sur l'IA, *Cyber Resilience Act*, espace européen des données de santé) s'appliquent directement ; les directives, comme NIS 2, agissent par leur transposition. Le droit national les décline en lois, décrets, arrêtés et circulaires, complétés par des référentiels rendus opposables par arrêté (HDS, volets de la PGSSI-S, INS) et par une doctrine non contraignante (guides de l'ANSSI, recommandations de la CNIL) qui sert d'étalon de « l'état de l'art » lorsqu'un juge ou un contrôleur apprécie les mesures prises. La responsabilité pèse sur l'établissement, représenté par son directeur : il est responsable de traitement, signe les contrats et accepte les risques résiduels. Le RSSI et le DPO conseillent, alertent et contrôlent ; ils ne portent pas la responsabilité juridique à la place de la direction.

### Protéger les données personnelles : CNIL, loi de 1978 et RGPD

#### De la loi Informatique et Libertés au RGPD

La loi n° 78-17 du 6 janvier 1978, née de l'inquiétude suscitée en 1974 par le projet d'interconnexion de fichiers SAFARI, a créé la CNIL, autorité administrative indépendante, et reposait sur des formalités préalables : déclarations, avis, autorisations. Le règlement (UE) 2016/679, applicable depuis le 25 mai 2018, a renversé la logique au profit de la responsabilisation (*accountability*) : le responsable de traitement doit pouvoir démontrer à tout moment sa conformité. La loi de 1978, réécrite en 2018, exerce les marges laissées aux États, notamment pour la recherche en santé, soumise à des méthodologies de référence ou à autorisation. La CNIL conseille, publie des référentiels, contrôle sur place, en ligne ou sur pièces, et sanctionne : mise en demeure, injonction sous astreinte, amende pouvant atteindre 20 M€ ou 4 % du chiffre d'affaires mondial. Pour un établissement public sans chiffre d'affaires au sens commercial, c'est le plafond en valeur absolue qui sert de repère ; une mise en demeure publique coûte souvent davantage en confiance.

#### Bases légales et régime des données de santé

Les données de santé sont une catégorie particulière (article 9), dont le traitement est interdit sauf exception ; pour le soin, l'exception est celle de la prise en charge sanitaire sous la responsabilité d'un professionnel soumis au secret. S'y ajoute une base légale de l'article 6 : pour un établissement public, la mission d'intérêt public ou l'obligation légale (PMSI, déclarations obligatoires, archives) couvrent l'essentiel. Confondre consentement aux soins, consentement au partage prévu par le CSP et consentement au sens du RGPD est une erreur fréquente des registres. Les entrepôts de données de santé relèvent d'un référentiel de la CNIL publié en 2021.

L'article 32 est le pont entre RGPD et sécurité du SI : il impose des mesures appropriées au risque, « compte tenu de l'état des connaissances », et cite le chiffrement, la pseudonymisation, la capacité à rétablir la disponibilité et la vérification régulière de l'efficacité des mesures. Une sauvegarde jamais restaurée, un compte d'éditeur ouvert en permanence ou l'absence de journalisation des accès au dossier ne sont donc pas de simples faiblesses techniques : ce sont des manquements potentiels à une obligation légale.

#### Droits des personnes : deux régimes à articuler

Le patient tient ses droits de deux sources qui se superposent : le Code de la santé publique (CSP) pour l'accès au dossier médical, le RGPD pour les droits sur les données. Délais, limites et interlocuteurs diffèrent.

| Demande | Fondement | Délai | Point d'attention |
|---|---|---|---|
| Accès au dossier médical | CSP, L1111-7 | 8 jours ; 2 mois si plus de 5 ans | Réflexion de 48 h ; soins sans consentement |
| Accès aux données | RGPD, art. 15 | 1 mois, prorogeable de 2 | Dates et finalités des consultations |
| Rectification | RGPD, art. 16 | 1 mois | Correction tracée, historique clinique conservé |
| Effacement | RGPD, art. 17 | 1 mois | Écarté pendant la durée légale de conservation |
| Opposition | RGPD, art. 21 ; CSP | 1 mois | Limitée pour le soin ; partage hors équipe |
| Portabilité | RGPD, art. 20 | Sans objet | Inapplicable aux missions d'intérêt public |

La Cour de justice de l'Union européenne a jugé, le 22 juin 2023 (C-579/21), que le droit d'accès permet de connaître les dates et finalités des consultations de ses données, sans emporter nécessairement l'identité des agents : les traces d'accès au dossier deviennent un sujet juridique autant que technique (voir {{ch:traces-journalisation}}). Répondre dans les délais suppose en outre un inventaire à jour des sources : DPI, PACS, laboratoire, dossiers papier anciens.

#### DPO, registre et analyse d'impact

Le délégué à la protection des données est obligatoire pour les organismes publics (article 37) et peut être commun à plusieurs établissements, ce qui permet une mutualisation au niveau du GHT s'il reste joignable et doté de moyens. Il ne reçoit pas d'instruction pour ses missions, ne peut être sanctionné pour les avoir exercées et rend compte au plus haut niveau. Le cumul avec la fonction de DSI est généralement vu comme un conflit d'intérêts ; le cumul avec celle de RSSI, fréquent dans les petites structures, reste discuté.

Le registre (article 30) décrit pour chaque traitement finalités, personnes, données, destinataires, transferts, durées et mesures de sécurité ; un centre hospitalier en compte de quelques dizaines à plus d'une centaine selon la granularité. L'AIPD (article 35) s'impose en cas de risque élevé : la liste de la CNIL vise notamment les traitements de données de santé des établissements pour la prise en charge, et en psychiatrie les critères (données sensibles, personnes vulnérables, grande échelle) sont presque toujours réunis. Si le risque résiduel reste élevé, la CNIL est consultée avant la mise en œuvre (article 36) ; l'articulation avec l'analyse de risques SSI est traitée au {{ch:appreciation-risques}}. L'article 28 impose enfin un contrat avec chaque sous-traitant (éditeur SaaS, hébergeur, mainteneur, société de transcription) : instructions, sécurité, sous-traitance ultérieure, audit, sort des données.

#### Violations de données personnelles

Une violation est une atteinte à la sécurité entraînant destruction, perte, altération, divulgation ou accès non autorisé à des données personnelles. Un rançongiciel qui rend le DPI indisponible en est un exemple, même sans exfiltration. Toutes les violations, notifiées ou non, sont documentées avec leurs effets et les mesures prises. Sauf si un risque pour les droits et libertés des personnes est improbable, le responsable du traitement notifie l'autorité compétente, en France la CNIL, dans les meilleurs délais et, si possible, dans les 72 heures suivant la prise de connaissance (article 33). Il motive tout dépassement et peut compléter la notification par étapes.

En cas de risque élevé, le responsable informe aussi les personnes concernées dans les meilleurs délais (article 34). Trois exceptions sont à distinguer : des protections déjà en place rendent les données incompréhensibles aux personnes non autorisées ; des mesures ultérieures écartent la probabilité de matérialisation du risque élevé ; ou la communication individuelle demanderait des efforts disproportionnés. Dans ce dernier cas, une communication publique ou équivalente s'y substitue. Le chiffrement d'un support perdu peut protéger la confidentialité ; il ne résout pas le problème d'un dossier devenu indisponible pendant les soins.

> **ATTENTION** — Le délai de 72 heures court dès que l'établissement a une certitude raisonnable qu'une violation a eu lieu, pas à la fin de l'enquête. Une astreinte de week-end qui « attend lundi pour prévenir le DPO » a consommé les deux tiers du délai.

### Droits des patients, secret professionnel et confidentialité

#### La loi du 4 mars 2002

La loi n° 2002-303 du 4 mars 2002 relative aux droits des malades a consacré l'information, le consentement, la personne de confiance et le droit d'accès direct au dossier médical (L1111-7) : communication dans les huit jours après un délai de réflexion de 48 heures, ou dans les deux mois si les informations datent de plus de cinq ans, directement ou par un médecin désigné. Pour les soins psychiatriques sans consentement, le CSP prévoit un dispositif particulier pouvant faire intervenir un médecin et la commission départementale des soins psychiatriques, dont les modalités sont à vérifier dans la rédaction en vigueur. Les ayants droit d'un patient décédé ont un accès limité à ce qui sert à connaître les causes de la mort, défendre sa mémoire ou faire valoir leurs droits, sauf opposition exprimée de son vivant. La loi a aussi réécrit le secret (L1110-4) et posé le principe d'un hébergement encadré (L1111-8). Pour la DSI, le dossier doit être localisable, complet et exportable lisiblement, et chaque communication tracée : demandeur vérifié, pièces, canal.

#### Secret professionnel, équipe de soins et partage

L'article L1110-4 garantit le secret de toutes les informations venues à la connaissance des professionnels, des personnels et de toute personne en relation avec l'établissement de par ses activités : informaticiens, biomédicaux, éditeurs en télémaintenance y sont soumis comme les soignants. Sa violation est réprimée par l'article 226-13 du Code pénal (un an d'emprisonnement et 15 000 € d'amende).

La loi n° 2016-41 du 26 janvier 2016 a refondu le partage autour de l'équipe de soins : au sein d'une même équipe, les informations sont réputées confiées à l'ensemble de l'équipe ; entre professionnels d'équipes différentes participant à la prise en charge, l'échange est limité au strict nécessaire et le partage requiert le consentement préalable de la personne, qui est informée et peut s'opposer. Le décret n° 2016-994 du 20 juillet 2016 précise ces conditions, y compris avec certains professionnels du social et du médico-social. En architecture, cela donne des habilitations calées sur l'équipe réelle (unité, mouvements, astreintes), un bris de glace justifié et tracé pour les accès hors équipe, et des contrôles a posteriori annoncés aux agents. En psychiatrie, où l'équipe s'étend du service au CMP, à l'hôpital de jour et aux équipes mobiles, la stricte nécessité s'apprécie échange par échange (voir {{ch:iam}}).

#### Le décret confidentialité et l'identification électronique

Le décret n° 2007-960 du 15 mai 2007 relatif à la confidentialité des informations médicales conservées sur support informatique ou transmises par voie électronique impose aux professionnels de santé, pour y accéder, la carte de professionnel de santé ou un dispositif équivalent agréé. Longtemps appliqué inégalement à l'hôpital, où l'authentification reposait sur l'annuaire et un mot de passe, il a été relayé par le référentiel d'identification électronique de la PGSSI-S, rendu opposable par arrêté. Celui-ci fixe des niveaux de garantie selon le contexte et exige une authentification forte pour les accès aux données de santé depuis l'extérieur d'un réseau maîtrisé, avec des échéances échelonnées à vérifier. Cartes CPx de l'IGC Santé, e-CPS et Pro Santé Connect ne sont pas les seuls moyens admis : badge et code, clé FIDO2 ou application d'authentification conviennent s'ils atteignent le niveau requis (voir {{ch:authentification-mots-de-passe}}).

### Héberger des données de santé : de l'agrément à la certification

Depuis 2002, l'article L1111-8 du CSP soumet à des exigences particulières toute personne qui héberge, pour le compte d'un tiers, des données de santé recueillies lors d'activités de prévention, de diagnostic, de soins ou de suivi social et médico-social. Le décret n° 2006-6 du 4 janvier 2006 organisait un agrément ministériel, après avis de la CNIL et d'un comité d'agrément, pour une durée limitée : un dispositif lourd, à l'instruction longue et au contrôle surtout documentaire.

L'ordonnance n° 2017-27 du 12 janvier 2017 et le décret n° 2018-137 du 26 février 2018 lui ont substitué, au 1er avril 2018, une certification délivrée par des organismes accrédités. Le référentiel s'appuie sur l'ISO/IEC 27001, complétée d'exigences issues de l'ISO/IEC 20000-1, de l'ISO/IEC 27018 et propres à la santé. Deux certificats, hébergeur d'infrastructure physique et hébergeur infogéreur, couvrent six activités, des locaux à la sauvegarde externalisée. Le contrat doit comporter des clauses minimales fixées par le CSP : prestations, localisation, sous-traitants, indicateurs, réversibilité, information en cas d'incident. Un nouveau référentiel publié en 2024 s'aligne sur l'ISO/IEC 27001:2022, impose la localisation des données dans l'Espace économique européen et la transparence sur les transferts et risques d'accès par des autorités de pays tiers ; la période de transition des hébergeurs déjà certifiés est à vérifier.

Un établissement qui héberge ses propres données dans sa propre salle n'est pas hébergeur au sens du CSP ; un éditeur en mode SaaS, si. Le cas de l'établissement support de GHT hébergeant les données des établissements parties a donné lieu à des lectures divergentes : vérifier la position de l'ANS avant de conclure à une dispense. Un certificat HDS prouve l'existence d'un système de management sur un périmètre ; il ne démontre ni la pertinence des habilitations ni la réversibilité effective (voir {{ch:hebergement-hds-cloud}}).

> **ASTUCE** — Exigez le certificat et son annexe de périmètre : activités, sites, sous-traitants. Un hébergeur « certifié HDS » peut ne l'être que pour l'infrastructure physique, alors que l'offre achetée inclut infogérance et sauvegarde.

### Certifications externes et référentiels de la sphère publique

#### La certification HAS

Tous les établissements de santé sont soumis à la certification de la Haute Autorité de santé, héritière de l'accréditation de 1996. La V2010 a fait de la sécurité du SI un critère à part entière, la V2014 a introduit le compte qualité et le patient traceur, la « certification pour la qualité des soins » de 2021 a recentré l'évaluation sur le résultat pour le patient, et un nouveau cycle s'est ouvert en 2025. Plusieurs thèmes touchent le SI : identitovigilance, tenue et accessibilité du dossier, maîtrise des risques numériques et préparation à une crise cyber, situations sanitaires exceptionnelles. Les numéros de critères changent d'une version à l'autre et ne doivent pas structurer la démarche. Les experts-visiteurs n'auditent pas le pare-feu : ils vérifient que la démarche existe et que les équipes la connaissent. Un soignant qui ignore la procédure dégradée en cas de panne du DPI pèse plus lourd qu'une PSSI bien rédigée.

#### La certification des comptes et les contrôles généraux informatiques

La loi n° 2009-879 du 21 juillet 2009 (HPST) a soumis les comptes de certains établissements publics de santé à certification, mise en œuvre progressivement à partir des comptes 2014. Le certificateur s'appuie sur les contrôles généraux informatiques (CGI) des applications qui alimentent les comptes : facturation, gestion économique et financière, paie, pharmacie et stocks, flux vers la DGFiP.

| Domaine des CGI | Question de l'auditeur | Constat fréquent |
|---|---|---|
| Accès | Droits justifiés et revus ? | Comptes génériques, départs non révoqués |
| Changements | Mises en production autorisées ? | Correctifs d'éditeur sans trace |
| Exploitation | Traitements et sauvegardes suivis ? | Échecs de nuit non analysés |
| Paramétrage | Paramètres sensibles validés ? | Tarifs modifiés sans double contrôle |
| Interfaces | Flux complets et rapprochés ? | Écarts entre activité et recettes |

Ces constats, émis par un tiers indépendant et adressés à la direction, peuvent conduire à des réserves : ils donnent au RSSI un levier pour financer la revue des habilitations ou la traçabilité des changements, et une alliance naturelle avec la direction financière.

#### Le référentiel général de sécurité

L'ordonnance n° 2005-1516 du 8 décembre 2005 relative aux échanges électroniques entre usagers et autorités administratives a prévu le référentiel général de sécurité (RGS), précisé par le décret n° 2010-112 du 2 février 2010 ; sa version 2.0 date de 2014. Il encadre les fonctions de sécurité (authentification, signature, confidentialité, horodatage), les certificats et le recours aux produits et prestataires qualifiés. Il impose surtout l'homologation des téléservices : avant ouverture, l'autorité prend une décision formelle d'acceptation des risques résiduels, fondée sur une analyse de risques, pour une durée déterminée. Les établissements publics de santé sont généralement regardés comme des autorités administratives au sens de l'ordonnance : un portail de rendez-vous ou de paiement en ligne est un téléservice à homologuer. Pour les services de confiance, le règlement eIDAS de 2014, révisé en 2024, s'est substitué à une partie du RGS.

#### PSSIE et PSSI des ministères sociaux

La politique de sécurité des SI de l'État (PSSIE), fixée par la circulaire du Premier ministre n° 5725/SG du 17 juillet 2014, s'impose aux administrations de l'État : principes et règles, homologation, produits qualifiés, chaîne des fonctionnaires de sécurité. Les ministères sociaux l'ont déclinée dans la PSSI MCAS, adoptée vers 2015 (date à vérifier), qui vise leurs administrations et organismes sous tutelle, dont les ARS. Son applicabilité directe aux établissements de santé est discutée ; en pratique, ces documents servent de modèle de PSSI et éclairent les attentes des tutelles.

#### La PGSSI-S

La politique générale de sécurité des SI de santé (PGSSI-S), publiée par l'ANS (ex-ASIP Santé), est le corpus propre au secteur : principes fondateurs, référentiels (identification électronique, imputabilité, force probante) et guides pratiques (sauvegarde, continuité, habilitations, accès des tiers, destruction, terminaux mobiles). Le CSP permet de rendre opposables par arrêté certains référentiels de l'ANS, ce qui a été fait notamment pour l'identification électronique ; le reste vaut recommandation et état de l'art (voir {{ch:corpus-normatif}}).

### Signaler les incidents et protéger les services essentiels

#### Le signalement des incidents graves

L'article L1111-8-2 du CSP organise le signalement sans délai des incidents graves de sécurité des systèmes d'information. Le décret n° 2016-1214 du 12 septembre 2016 constitue un jalon historique, non un annuaire à utiliser aujourd'hui. Consulter les articles D1111-16-2 et suivants dans leur version applicable et la procédure nationale : le portail de signalement des événements sanitaires indésirables assure l'orientation vers le CERT Santé de l'ANS et l'ARS concernée. Prévoir aussi le canal de secours officiel en cas d'indisponibilité du portail. Toute atteinte grave à la continuité de la prise en charge doit être portée immédiatement à la connaissance des responsables de la coordination sanitaire. Le signalement ne dispense d'aucune autre notification.

#### NIS 1, OSE et OIV

La directive (UE) 2016/1148, transposée par la loi n° 2018-133 du 26 février 2018 et le décret n° 2018-384 du 23 mai 2018, a créé les opérateurs de services essentiels (OSE) : déclaration des SI essentiels à l'ANSSI, une vingtaine de règles de sécurité regroupées en quatre domaines (gouvernance, protection, défense, résilience), notification des incidents, contrôles. La désignation, d'abord limitée à quelques grands établissements, a été étendue progressivement aux GHT à partir de 2021, avec le plan annoncé en février 2021 après les attaques contre les centres hospitaliers de Dax et de Villefranche-sur-Saône ; l'établissement support porte alors l'obligation. Plus exigeant, le régime des opérateurs d'importance vitale (OIV), issu de la loi de programmation militaire de 2013, ne concerne que quelques acteurs dont la liste est confidentielle ; pour la plupart des hôpitaux, il n'est qu'une référence.

#### NIS 2 : un changement d'échelle

La directive (UE) 2022/2555, à transposer au 17 octobre 2024, remplace la désignation au cas par cas par des critères de secteur et de taille : les prestataires de soins figurent parmi les secteurs hautement critiques et deviennent entités essentielles ou importantes. L'article 20 rend les organes de direction responsables de l'approbation et de la supervision des mesures, et leur impose une formation. L'article 21 fixe un socle : analyse des risques, gestion des incidents, continuité et sauvegardes, chaîne d'approvisionnement, sécurité des acquisitions, évaluation de l'efficacité, hygiène et formation, cryptographie, contrôle d'accès, authentification multifacteur. L'article 23 organise une notification en trois temps : alerte précoce sous 24 heures, notification sous 72 heures, rapport final dans le mois. Les sanctions peuvent atteindre 10 M€ ou 2 % du chiffre d'affaires mondial pour les entités essentielles. En France, la transposition passe par le projet de loi relatif à la résilience des infrastructures critiques et au renforcement de la cybersécurité : adoption, décrets et échéances sont à vérifier à la date de lecture.

#### Tenir les délais

Un même incident déclenche plusieurs obligations aux destinataires et délais distincts. Ce tableau sert de pense-bête à la cellule de crise ; la procédure interne désigne qui notifie quoi (voir {{ch:incidents-crise}}).

| Situation | Destinataire | Délai | Fondement |
|---|---|---|---|
| Incident grave de sécurité du SI | ARS, CERT Santé | Sans délai | CSP L1111-8-2 ; décret 2016-1214 |
| Violation de données, sauf risque improbable | CNIL | Sans tarder, si possible sous 72 h | RGPD, art. 33 |
| Violation à risque élevé | Personnes concernées | Meilleurs délais | RGPD, art. 34 |
| Incident sur un SI essentiel (OSE) | ANSSI | Sans délai | Loi 2018-133 ; décret 2018-384 |
| Incident important (NIS 2, si applicable) | Autorité ou CSIRT désigné | 24 h, 72 h, puis un mois à compter de la notification | Directive 2022/2555, art. 23 |
| Intrusion, extorsion | Police, gendarmerie, parquet | Plainte rapide | Code pénal |

En outre-mer, un incident découvert un samedi soir en Martinique peut survenir en pleine nuit à Paris. L'exemple suppose que les trois obligations ont été qualifiées et que leurs points de départ coïncident. Ce n'est pas systématique : si l'établissement apprend plus tard l'existence d'une violation de données, il trace cette heure séparément. Le signalement sanitaire est immédiat, sans délai forfaitaire de préparation. Les échéances chiffrées sont des limites, jamais des temps d'attente. Le rapport final prévu par la directive NIS 2 se raisonne en mois calendaire à partir de la notification effective, avec un rapport d'avancement si l'incident se poursuit : on ne le déduit pas de la date de découverte.

```python
from dataclasses import dataclass
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

MARTINIQUE = ZoneInfo("America/Martinique")
PARIS = ZoneInfo("Europe/Paris")
HEURE = timedelta(hours=1)


@dataclass(frozen=True)
class Echeance:
    destinataire: str
    objet: str
    delai: timedelta


def echeances(notifier_cnil: bool, grave_si: bool, nis2: bool) -> list[Echeance]:
    """Délais indicatifs, comptés depuis la prise de connaissance."""
    regles: list[Echeance] = []
    if grave_si:
        regles.append(Echeance("ARS / CERT Santé", "signalement", timedelta(0)))
    if nis2:  # délais de la directive ; transposition française à vérifier
        regles.append(Echeance("ANSSI", "alerte précoce", 24 * HEURE))
        regles.append(Echeance("ANSSI", "notification", 72 * HEURE))
    if notifier_cnil:
        regles.append(Echeance("CNIL", "notification", 72 * HEURE))
    return sorted(regles, key=lambda e: e.delai)


def calendrier(connaissance: datetime, **criteres: bool) -> None:
    for e in echeances(**criteres):
        local = connaissance + e.delai
        paris = local.astimezone(PARIS)
        cible = f"{e.destinataire} - {e.objet}"
        print(f"{cible:<34} {local:%d/%m %H:%M} (Paris {paris:%d/%m %H:%M})")


debut = datetime(2026, 11, 14, 22, 30, tzinfo=MARTINIQUE)
calendrier(debut, notifier_cnil=True, grave_si=True, nis2=True)
```

```text
ARS / CERT Santé - signalement     14/11 22:30 (Paris 15/11 03:30)
ANSSI - alerte précoce             15/11 22:30 (Paris 16/11 03:30)
ANSSI - notification               17/11 22:30 (Paris 18/11 03:30)
CNIL - notification                17/11 22:30 (Paris 18/11 03:30)
```

**Scénario fictif.** Un samedi de novembre à 22 h 30, l'astreinte du Centre hospitalier des Alizés découvre une note de rançon sur les serveurs de comptes rendus d'imagerie ; l'EDR signale des transferts sortants volumineux la nuit précédente. À 23 h 15, la cellule restreinte qualifie trois régimes : incident grave signalé à l'ARS avec appel au CERT Santé ; violation de données avec suspicion d'exfiltration, pour laquelle le DPO prépare une notification initiale à la CNIL ; incident important au titre du dispositif NIS applicable au GHT fictif des Alizés. La plainte est déposée le dimanche, après conservation des journaux et des images disque. La notification CNIL, déposée le lundi, est complétée neuf jours plus tard quand l'analyse établit l'exfiltration de comptes rendus de 4 300 patients, informés individuellement. Le retour d'expérience note que la qualification a pris quarante minutes faute de savoir si le GHT relevait de NIS : l'information figure désormais en tête de la fiche réflexe.

> **NOTE** — La loi d'orientation et de programmation du ministère de l'Intérieur de janvier 2023 subordonne l'indemnisation des pertes liées à une cyberattaque au dépôt d'une plainte dans les 72 heures suivant la connaissance de l'atteinte. Vérifiez la rédaction en vigueur et votre contrat d'assurance cyber.

### Droit pénal, archives et communications électroniques

#### Le Code pénal

La loi n° 88-19 du 5 janvier 1988, dite loi Godfrain, a créé les atteintes aux systèmes de traitement automatisé de données (articles 323-1 à 323-8 du Code pénal) : accès ou maintien frauduleux (323-1), entrave au fonctionnement (323-2), introduction, extraction ou modification frauduleuse de données (323-3), détention d'outils sans motif légitime, association en vue de commettre ces atteintes. Pour l'hôpital victime, ils fondent la plainte, à condition de conserver les preuves avec une chaîne de traçabilité. Pour l'hôpital qui fait tester sa sécurité, ils imposent un mandat écrit : un test d'intrusion non autorisé reste un accès frauduleux. Les articles 226-16 et suivants sanctionnent par ailleurs certains manquements à la loi Informatique et Libertés, dont le défaut de sécurité. La consultation injustifiée d'un dossier par un agent relève d'abord du disciplinaire, sa qualification pénale dépendant des circonstances ; la révélation à un tiers tombe sous l'article 226-13. Enfin, l'agent public qui acquiert la connaissance d'un délit dans ses fonctions doit en aviser le procureur (article 40 du Code de procédure pénale).

#### Les archives

Le dossier médical est conservé vingt ans à compter du dernier séjour ou de la dernière consultation externe, au moins jusqu'au vingt-huitième anniversaire pour un patient mineur, et dix ans à compter du décès si celui-ci survient moins de dix ans après le dernier passage (article R1112-7 du CSP). Dans un établissement public, il s'agit d'archives publiques au sens du Code du patrimoine : l'élimination exige le visa du service d'archives compétent, et l'externalisation de la conservation obéit à des règles propres, à vérifier. La norme NF Z42-013 décrit les exigences d'un système d'archivage électronique ; le décret n° 2016-1673 du 5 décembre 2016 définit la copie fiable, condition de la valeur probante des documents numérisés. Décommissionner une application ne dispense pas de conserver ses données (voir {{ch:archivage}}).

#### Communications électroniques et données de connexion

L'établissement qui offre un accès à Internet aux patients et visiteurs peut être regardé comme offrant au public une connexion en ligne au sens du Code des postes et des communications électroniques, avec des obligations de conservation de certaines données de connexion. Leur périmètre et leur durée ont été remaniés après la jurisprudence européenne et la décision du Conseil d'État de 2021 : à vérifier avec le juriste avant de dimensionner la journalisation. Deux principes demeurent : ne conserver que l'exigé, et séparer strictement réseau des usagers et réseau de soins.

### Droit du travail, statut hospitalier et contrôle des usages

#### Statuts et règles applicables

L'hôpital public réunit des régimes différents : fonctionnaires relevant du statut de la fonction publique hospitalière, codifié depuis 2022 dans le Code général de la fonction publique ; contractuels de droit public ; praticiens hospitaliers sous statut fixé par le CSP ; internes et étudiants ; intérimaires salariés de leur agence ; prestataires sous contrat. Dans la fonction publique hospitalière, le statut s'ajoute ou se substitue au Code du travail : les principes de proportionnalité et de transparence du contrôle inspirent le juge administratif, mais instances consultées, échelle des sanctions et conseil de discipline sont ceux du statut. Dans un établissement privé, le Code du travail s'applique pleinement.

#### La charte informatique et le contrôle des usages

La charte fixe les règles d'usage, la tolérance d'usage personnel, les contrôles possibles, les traces conservées et leur durée, les sanctions et les droits des agents. Dans le privé, elle n'est opposable qu'annexée au règlement intérieur selon la procédure du Code du travail. Dans un établissement public, le directeur l'adopte après consultation des instances, notamment le comité social d'établissement, l'intègre au règlement intérieur et la porte individuellement à la connaissance des agents ; une charte spécifique, plus exigeante, encadre les administrateurs. Le contrôle est légitime s'il poursuit une finalité définie, reste proportionné et a été annoncé : la CNIL juge disproportionnée la surveillance permanente, comme l'enregistrement des frappes au clavier. Le contrôle des accès au dossier patient découle du secret et de l'article 32 du RGPD ; inscrit au registre, il s'appuie sur des critères objectifs (accès hors équipe, dossiers de collègues, volumes anormaux), et ses journaux, données personnelles des agents, se conservent en principe de six mois à un an selon la recommandation de la CNIL de 2021.

#### La vie privée résiduelle : la jurisprudence Nikon

Par l'arrêt Nikon (Cass. soc., 2 octobre 2001, n° 99-42.942), la Cour de cassation a jugé que le salarié a droit, même au temps et au lieu de travail, au respect de sa vie privée et du secret de ses correspondances : l'employeur ne peut lire ses messages personnels, même s'il a interdit l'usage non professionnel de l'outil. La jurisprudence ultérieure a précisé que fichiers et messages non identifiés comme personnels sont présumés professionnels, et le juge administratif raisonne de façon comparable pour les agents publics. La charte invite donc à classer les éléments personnels dans un espace nommé comme tel, et les procédures d'investigation prévoient la présence de l'agent ou d'un représentant.

**Scénario fictif — Mangot-Vulcin.** Une infirmière est hospitalisée dans une unité du site. Le contrôle mensuel des accès, qui cible les dossiers d'agents hospitalisés, révèle que onze professionnels sans lien avec sa prise en charge ont ouvert son dossier en trois jours, dont deux par bris de glace avec un motif « urgence » non circonstancié. Le DPO et le médecin responsable de l'information médicale écartent d'abord les faux positifs : un pharmacien validant une prescription relève de l'équipe de soins. Pour les autres, la procédure disciplinaire est engagée ; la charte, notifiée et rappelée à chaque connexion, annonçait les contrôles, ce qui rend les traces utilisables. Aucune révélation à un tiers n'étant établie, aucune suite pénale n'est engagée. Mesure structurelle : un marquage « dossier sensible » impose une confirmation explicite et alerte le cadre de l'unité.

### Responsabilité médicale, outils numériques et intelligence artificielle

Le dossier informatisé, l'aide à la prescription, les alertes, la télémédecine et désormais l'intelligence artificielle participent à la décision médicale. Ils ne changent pas les fondements de la responsabilité, mais ils déplacent les questions que posera un juge : qu'indiquait l'outil, le professionnel pouvait-il le savoir, qui l'avait paramétré, et qu'est-ce qui a été tracé ? Cette section donne les principes utiles à la direction, au DSI et à la CME ; elle ne remplace pas l'avis d'un juriste sur un cas donné.

#### Les principes : la faute, l'aléa et le produit défectueux

L'article L1142-1 du Code de la santé publique pose le principe de la responsabilité pour faute des professionnels et des établissements pour les actes de prévention, de diagnostic ou de soins, sous réserve de régimes particuliers, notamment pour les produits de santé défectueux et les infections nosocomiales. En l'absence de responsabilité engagée, un accident médical peut ouvrir droit à réparation au titre de la solidarité nationale par l'Office national d'indemnisation des accidents médicaux (ONIAM). La gravité ne suffit pas : il faut notamment que les dommages soient directement imputables aux actes en cause et que leurs conséquences soient anormales au regard de l'état de santé du patient et de son évolution prévisible.

Dans un hôpital public, la demande d'indemnisation pour une faute de service est en principe dirigée contre l'établissement devant le juge administratif. La faute personnelle détachable du service et l'éventuelle responsabilité pénale de l'agent sont des questions distinctes. Le juge apprécie la conduite du professionnel au regard des données acquises de la science et des moyens dont il disposait, y compris les informations effectivement accessibles dans le dossier.

Deux régimes concernent directement les outils. Le Conseil d'État juge, depuis un arrêt du 9 juillet 2003 (Assistance publique-Hôpitaux de Paris c/ Mme Marzouk), que le service public hospitalier est responsable, même sans faute, des conséquences dommageables de la défaillance des produits et appareils de santé qu'il utilise, sans préjudice de ses recours contre le fabricant. La Cour de justice de l'Union européenne a admis la compatibilité de ce régime avec le droit européen en 2011 (affaire C-495/10, CHU de Besançon). Son application à une défaillance logicielle s'apprécie au cas par cas.

La responsabilité du producteur du fait des produits défectueux, issue d'une directive de 1985 transposée dans le Code civil, suppose un dommage, un défaut et un lien de causalité. La directive (UE) 2024/2853 vise explicitement les logiciels, y compris les systèmes d'IA, et prévoit sous conditions des présomptions facilitant la preuve. Elle concerne les produits mis sur le marché ou mis en service après le 9 décembre 2026 ; la transposition et le régime applicable à la date des faits sont à vérifier.

#### Le professionnel face à l'outil

Suivre la suggestion d'un logiciel ne met pas le médecin à l'abri d'une mise en cause ; s'en écarter ne constitue pas en soi une faute. Il faut reconstituer la situation au moment de la décision. Une alerte était-elle pertinente pour ce patient, lisible et disponible à temps ? Le professionnel disposait-il d'éléments qui la contredisaient ? Le dossier doit permettre de retrouver l'outil utilisé, le résultat qui a pesé dans la décision et, le cas échéant, la raison pour laquelle une alerte importante a été écartée.

L'article L4001-3 du Code de la santé publique, issu de la loi n° 2021-1017 du 2 août 2021 relative à la bioéthique, vise certains dispositifs médicaux comportant un traitement algorithmique dont l'apprentissage a été réalisé à partir de données massives. Le professionnel qui décide d'y recourir pour un acte de prévention, de diagnostic ou de soin s'assure que la personne en a été informée et, le cas échéant, avertie de l'interprétation qui en résulte. Les professionnels concernés sont informés du recours au traitement et les concepteurs doivent en assurer l'explicabilité pour les utilisateurs.

Pour les systèmes à haut risque, l'article 26 du règlement européen sur l'IA prévoit notamment un contrôle humain par des personnes compétentes. Le déployeur conserve les journaux générés automatiquement qui sont sous son contrôle pendant une durée adaptée à la destination du système, en principe au moins six mois, sauf disposition contraire du droit applicable. Il faut vérifier le calendrier d'application (voir {{ch:ia-innovation}}). Les traces techniques ne remplacent pas la justification clinique dans le dossier.

Deux situations appellent une vigilance particulière. Le recours à un outil généraliste, par exemple un modèle de langage grand public interrogé sur un cas clinique, ne bénéficie d'aucune des garanties d'un dispositif médical, et l'envoi de données identifiantes à un service non autorisé peut constituer une violation du secret professionnel. En télémédecine, chaque professionnel répond de ses propres actes — le requérant de la question posée et de l'usage de l'avis, le requis de l'avis rendu — tandis que la défaillance technique relève de l'organisation du service et des contrats avec l'opérateur de la plateforme.

#### L'établissement, l'éditeur et le fabricant

Un dommage peut aussi trouver sa cause dans l'organisation : une alerte désactivée lors du paramétrage, une interface qui perd des résultats sans alerter, une formation absente, une procédure dégradée inexistante. Une telle défaillance peut constituer une faute dans l'organisation du service. L'établissement examine aussi les recours possibles contre l'éditeur ou le fabricant, d'où l'importance des clauses de garantie, de maintenance et de responsabilité négociées à l'achat (voir {{ch:achats-exploitation}}).

| Situation | Responsabilité susceptible d'être recherchée | Prévention |
|---|---|---|
| Alerte d'interaction désactivée au paramétrage sans validation | Établissement, au titre de l'organisation du service | Paramétrage des alertes validé par la pharmacie et la CME, tracé |
| Résultat critique perdu par une interface silencieuse | Établissement ; éditeur par recours contractuel | Supervision des flux et accusés applicatifs (voir {{ch:interoperabilite}}) |
| Suggestion erronée d'un logiciel d'aide au diagnostic, suivie sans contrôle | Professionnel et établissement ; fabricant si le produit est défectueux | Formation, règles d'usage, information du patient, traçabilité |
| Compte rendu rédigé avec un outil d'IA non autorisé | Professionnel et établissement, pour défaut d'encadrement | Charte, outils autorisés, sensibilisation |
| Algorithme interne utilisé pour décider | Établissement, selon la destination et son rôle | Qualifier le logiciel et examiner le régime de fabrication interne |

#### Les logiciels dispositifs médicaux

Le règlement (UE) 2017/745 relatif aux dispositifs médicaux (RDM, en anglais MDR), applicable depuis le 26 mai 2021, prend en compte la destination assignée au logiciel par son fabricant : diagnostic, prévention, surveillance, prédiction, pronostic, traitement ou atténuation d'une maladie, par exemple. Le guide européen MDCG 2019-11 aide à qualifier le logiciel. Le simple stockage, l'archivage, la communication ou la recherche élémentaire d'informations ne suffisent pas à caractériser un dispositif médical. En revanche, un module conçu pour détecter une anomalie sur une image à des fins diagnostiques peut en être un. Dans un DPI, la qualification s'examine donc fonction par fonction, avec le périmètre et les interfaces de chaque module.

La règle 11 de l'annexe VIII classe les logiciels destinés à fournir des informations utilisées pour prendre des décisions à des fins diagnostiques ou thérapeutiques en classe IIa, en classe IIb si ces décisions peuvent entraîner une détérioration grave de l'état de santé ou une intervention chirurgicale, en classe III si elles peuvent entraîner la mort ou une détérioration irréversible. Les logiciels de surveillance de processus physiologiques relèvent de la classe IIa, ou IIb pour des paramètres vitaux dont les variations peuvent présenter un danger immédiat ; les autres logiciels à finalité médicale sont en classe I. Dès la classe IIa, l'intervention d'un organisme notifié est requise, ce qui explique que beaucoup de logiciels autrefois autocertifiés aient dû être réévalués ; des dispositions transitoires, prolongées par le règlement (UE) 2023/607, permettent sous conditions de commercialiser certains dispositifs certifiés sous l'ancienne directive jusqu'en 2027 ou 2028 selon leur classe (à vérifier).

Trois conséquences pratiques en découlent pour l'établissement :

- **Achat et évolution** — Vérifier le marquage CE, la classe et la destination déclarée. Changer la destination d'un dispositif ou le modifier d'une manière susceptible d'affecter sa conformité peut entraîner les obligations du fabricant (article 16).
- **Développement interne** — Examiner toutes les conditions de l'article 5, paragraphe 5, notamment l'absence de transfert à une autre entité juridique, le système de gestion de la qualité, la justification documentée du besoin non satisfait au niveau de performance approprié par un dispositif équivalent sur le marché, la déclaration publique et le suivi de l'expérience clinique. Les exigences générales pertinentes de sécurité et de performances restent applicables.
- **Matériovigilance** — Organiser avec le correspondant local le signalement sans délai à l'Agence nationale de sécurité du médicament et des produits de santé (ANSM) des incidents ou risques d'incidents graves relevant de la matériovigilance, y compris pour les logiciels. Les exigences de cybersécurité imposées aux fabricants et leur traduction dans les achats sont traitées au {{ch:infrastructures-dm}}.

> **ATTENTION** — Prévoir le nombre de lits à ouvrir et orienter la prise en charge d'un patient ne sont pas la même destination. Avant de réutiliser un prototype de recherche en clinique, documentez sa finalité, les décisions qu'il éclaire et son périmètre de diffusion avec l'ingénierie biomédicale, le DIM et la direction juridique. L'accord pour une étude ne vaut pas autorisation d'usage clinique.

### Prospectives : les textes qui redessinent le cadre d'ici 2030

Le règlement (UE) 2025/327 sur l'espace européen des données de santé (EHDS) organise l'usage primaire des données (accès du patient, échanges transfrontières, exigences pour les logiciels de dossier, dont des composants harmonisés d'interopérabilité et de journalisation) et leur usage secondaire via des organismes d'accès. Le patient y gagne un droit d'information sur les accès des professionnels à ses données, ce qui renforce l'enjeu des traces ; l'application, étalée entre 2027 et le début de la décennie suivante, est à vérifier.

Le règlement (UE) 2024/1689 sur l'IA classe à haut risque, entre autres, les systèmes d'IA constituant des dispositifs médicaux soumis à organisme notifié au titre du règlement (UE) 2017/745. L'hôpital, le plus souvent « déployeur », doit assurer un contrôle humain, conserver les journaux, informer les personnes et, comme organisme public, analyser l'impact sur les droits fondamentaux de certains déploiements ; les échéances s'étalent de 2025 à 2027, sous réserve des reports discutés au niveau européen. Le *Cyber Resilience Act*, règlement (UE) 2024/2847, impose aux fabricants de produits numériques sécurité dès la conception, gestion des vulnérabilités et mises à jour pendant une durée de support annoncée ; les dispositifs médicaux en sont exclus, mais pas les équipements réseau, logiciels et objets connectés achetés par l'hôpital. Le signalement des vulnérabilités exploitées s'applique à partir de 2026, l'essentiel fin 2027 (dates à vérifier) : un levier d'achat pour exiger durée de support et nomenclature logicielle.

S'y ajoutent la fin de la transposition de NIS 2, la transition vers le référentiel HDS de 2024, la doctrine « cloud au centre » et la loi n° 2024-449 du 21 mai 2024 (SREN) face aux législations extra-européennes. La tendance est nette : la sécurité devient une obligation de gouvernance portée par la direction, outillée par la preuve et adossée aux achats.

### Synthèse : tableau récapitulatif, erreurs fréquentes et liste de contrôle

#### Tableau récapitulatif

| Texte | Objet | Conséquence pour l'établissement |
|---|---|---|
| Loi 78-17 ; RGPD (UE) 2016/679 | Protection des données | Registre, DPO, AIPD, sécurité, violations en 72 h |
| Loi 2002-303 du 4 mars 2002 | Droits des malades | Accès au dossier en 8 jours ou 2 mois |
| CSP L1110-4 ; loi 2016-41 ; décret 2016-994 | Secret et partage | Habilitations par équipe, bris de glace |
| Décret 2007-960 ; PGSSI-S | Confidentialité, identification | CPS ou équivalent, MFA à distance |
| CSP L1111-8 ; décret 2018-137 | Hébergement | Hébergeur certifié HDS, clauses minimales |
| Certification HAS | Qualité des soins | Identitovigilance, crise cyber, dossier |
| Loi HPST 2009-879 | Certification des comptes | Contrôles généraux informatiques |
| Ordonnance 2005-1516 ; RGS | Échanges électroniques | Homologation des téléservices |
| Circulaire 5725/SG ; PSSI MCAS | Politiques de l'État | Modèle de PSSI, attentes des tutelles |
| CSP L1111-8-2 ; décret 2016-1214 | Incidents graves | Signalement sans délai à l'ARS |
| Loi 2018-133 ; directive 2022/2555 | NIS, NIS 2 | Gouvernance, mesures, notification ANSSI |
| Code pénal 323-1 et s. ; 226-13 | Intrusions, secret | Plainte, preuves, mandat de test |
| CSP R1112-7 ; Code du patrimoine | Archives | Durées, visa d'élimination, SAE |
| Statut FPH ; arrêt Nikon | Contrôle des usages | Charte, information, vie privée |
| CSP L1142-1 ; L4001-3 | Responsabilité médicale, IA | Principe de faute et régimes particuliers ; information sur certains dispositifs algorithmiques |
| Règlement (UE) 2017/745 ; CSP L5212-2 | Dispositifs médicaux | Qualification des logiciels, développements internes, matériovigilance |
| Directive (UE) 2024/2853 | Produits défectueux | Logiciels et IA couverts, recours contre le fabricant |
| Règlements 2024/1689, 2024/2847, 2025/327 | IA, produits, EHDS | Déploiement d'IA, achats, journalisation |

#### Erreurs fréquentes

- **Confondre les consentements** — Consentement aux soins, au partage hors équipe et au sens du RGPD sont distincts ; fonder le registre sur le consentement fragilise les traitements.
- **Croire que HDS vaut conformité** — Le certificat couvre un système de management sur un périmètre, pas la licéité du traitement.
- **Notifier un seul destinataire** — ARS, CNIL, ANSSI et parquet ont des fondements et délais différents.
- **Faire du RSSI le responsable juridique** — La direction accepte les risques et répond des manquements.
- **Contrôler sans avoir informé** — Des traces collectées sans information préalable fragilisent toute procédure disciplinaire.
- **Croire que l'outil décide** — Le professionnel répond de sa décision, l'établissement de l'organisation et du paramétrage, le fabricant des défauts de son produit ; aucun ne se décharge sur l'autre.
- **Ignorer le statut de dispositif médical** — Un module de calcul de dose ou un algorithme interne utilisé pour décider relève du règlement (UE) 2017/745, avec ses obligations de qualification et de vigilance.
- **Citer un texte de mémoire** — Une procédure qui vise une version périmée perd sa crédibilité au premier audit.

#### Liste de contrôle

- [ ] Registre à jour, avec base légale et exception de l'article 9 pour chaque traitement.
- [ ] AIPD réalisées ou planifiées pour le DPI, l'entrepôt de données et les outils d'IA.
- [ ] DPO désigné, déclaré à la CNIL, indépendant et doté de moyens.
- [ ] Procédure d'accès au dossier couvrant délais, soins sans consentement et ayants droit.
- [ ] Habilitations alignées sur l'équipe de soins, bris de glace contrôlé.
- [ ] Certificat HDS au périmètre vérifié pour chaque contrat d'hébergement.
- [ ] Téléservices homologués.
- [ ] Fiche réflexe listant destinataires, délais et responsables de chaque notification.
- [ ] Statut NIS de l'établissement ou du GHT connu et documenté.
- [ ] Charte informatique adoptée après consultation des instances et notifiée.
- [ ] Logiciels à finalité médicale qualifiés au regard du RDM, classe et destination vérifiées, développements internes encadrés.
- [ ] Information des patients prévue lorsqu'un dispositif à traitement algorithmique est utilisé, et passages outre les alertes majeures tracés.

### En résumé

- La responsabilité juridique de la sécurité incombe à l'établissement et à sa direction ; RSSI et DPO conseillent, alertent et contrôlent.
- Le RGPD fonde l'obligation de sécurité (article 32), la notification des violations en 72 heures, le DPO, le registre et les AIPD.
- La loi du 4 mars 2002, l'article L1110-4 et l'équipe de soins imposent habilitations fines, bris de glace tracé et contrôles a posteriori.
- L'hébergement pour compte de tiers exige un certificat HDS au périmètre vérifié ; le référentiel de 2024 ajoute localisation et transparence.
- Certification HAS, certification des comptes, RGS et PGSSI-S produisent des exigences de preuve qui servent de levier au RSSI.
- Un incident peut déclencher des signalements à l'ARS, à la CNIL, à l'ANSSI et une plainte : la fiche réflexe doit les prévoir.
- Le contrôle des usages repose sur une charte adoptée selon le statut, l'information des agents et le respect de la vie privée résiduelle.
- La responsabilité médicale reste fondée sur la faute : l'outil numérique ne la transfère pas, mais l'organisation, le paramétrage et la traçabilité de son usage engagent l'établissement, et le fabricant répond des défauts de son produit, logiciels compris.
- Un logiciel à finalité médicale est un dispositif médical : qualification, classe, modifications locales, développements internes et matériovigilance relèvent du règlement (UE) 2017/745.
- NIS 2, règlement sur l'IA, CRA et EHDS font de la sécurité une obligation de gouvernance et d'achat, à suivre par une veille datée.
