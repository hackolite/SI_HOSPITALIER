## Auditer et démontrer la conformité

Un établissement de santé ne manque pas de règles : politique de sécurité, charte informatique, procédures de sauvegarde, plan de continuité, registre des traitements. Ce qui lui manque le plus souvent, ce sont des preuves que ces règles sont appliquées et qu'elles produisent l'effet attendu le jour où il le faut. L'audit comble cet écart entre l'écrit et le réel : il confronte le dispositif à un référentiel, recueille des éléments vérifiables et donne à la direction une vision indépendante de l'exposition de l'établissement. Ce chapitre passe en revue les familles d'audits, ce que l'on examine projet par projet, la conduite et l'exploitation d'une mission, la conformité, les coûts et le programme pluriannuel.

### Audit, contrôle, certification : clarifier les mots

Le vocabulaire est flou à l'hôpital, et ce flou a des conséquences : on se croit « audité » parce qu'un éditeur a rempli un questionnaire, ou « certifié » parce que la HAS est passée. Un audit est un examen méthodique et documenté, conduit par une personne indépendante du périmètre, qui compare une situation à des critères explicites et fonde ses conclusions sur des preuves. Le contrôle interne est permanent : c'est la vérification qu'exercent au quotidien les équipes et leur encadrement, comme la revue mensuelle des comptes inactifs. La certification est une attestation délivrée par un organisme tiers accrédité au regard d'une norme publiée. Le contrôle d'une autorité (CNIL, ARS, ANSSI pour les opérateurs régulés) vérifie une obligation légale et peut déboucher sur une sanction. Le test d'intrusion, enfin, ne mesure pas la conformité : il établit si un attaquant peut atteindre un objectif.

Selon le modèle des trois lignes, les métiers et la DSI appliquent et contrôlent leurs règles, le RSSI, le DPO et la gestion des risques définissent le cadre, et les auditeurs apportent une assurance indépendante. À l'hôpital, cette troisième ligne s'achète le plus souvent : le RSSI, commanditaire et audité à la fois, fait donc signer la lettre de mission par la direction générale, destinataire directe du rapport.

| Démarche | Conduite par | Question posée | Résultat |
|---|---|---|---|
| Contrôle interne | Métiers, DSI | La règle est-elle appliquée ? | Enregistrement, écart |
| Audit interne | Auditeur indépendant | Conforme et efficace ? | Rapport, plan d'actions |
| Audit externe | Prestataire mandaté | Idem, regard extérieur | Rapport, plan d'actions |
| Test d'intrusion | Prestataire spécialisé | Un attaquant réussit-il ? | Chemins d'attaque |
| Certification | Organisme accrédité | La norme est-elle satisfaite ? | Certificat, écarts |
| Contrôle d'autorité | CNIL, ARS, ANSSI | L'obligation est-elle tenue ? | Procès-verbal, suites |

Auditer sert quatre objectifs qu'il faut distinguer dès la commande, car ils n'appellent ni le même prestataire ni le même livrable : éclairer une décision (faut-il financer la refonte de l'annuaire ?), démontrer à un tiers (certificateur, tutelle, assureur), objectiver l'efficacité d'une mesure, mesurer une progression d'une année sur l'autre. Un audit commandé pour « avoir un audit » ne sert aucun d'entre eux.

> **NOTE** — La visite de certification de la HAS n'est pas un audit de sécurité du SI. Les experts-visiteurs examinent la manière dont l'établissement maîtrise ses risques, y compris numériques, à travers des critères, des traceurs et des entretiens ; ils ne testent ni les configurations ni les sauvegardes. Un établissement bien certifié peut rester très vulnérable.

### Les grandes familles d'audits

#### Audit organisationnel et de conformité

L'audit organisationnel compare les processus à un référentiel : ISO/IEC 27002, guide d'hygiène informatique de l'ANSSI, référentiels de la PGSSI-S, NIST CSF 2.0 ou RGPD. Il procède par entretiens, revue documentaire et échantillonnage : l'auditeur demande la procédure de départ des agents, puis tire vingt départs de l'année et vérifie la date de désactivation de chaque compte dans l'annuaire et dans le DPI. Ce passage de « avez-vous une procédure ? » à « montrez-moi » distingue un audit d'un questionnaire. Pour un établissement de 650 lits, comptez de 15 à 25 jours d'auditeur. Sa limite : il voit les processus, pas les configurations.

#### Examiner les choix techniques sans perturber les soins

Un examen d'architecture relie les engagements de disponibilité à des preuves indépendantes. Si le contrat promet deux moyens de communication, les plans de maintenance, les procès-verbaux de réception et le compte rendu du dernier exercice permettent-ils de démontrer que l'un reste utilisable en l'absence de l'autre ? La conformité d'une configuration se documente à partir d'un état de référence approuvé, d'un relevé daté et des dérogations signées. Pour un développement interne, la revue porte aussi sur la traçabilité des changements et la séparation entre développement et approbation des versions.

#### Le dossier de preuve d'une restauration

**Scénario fictif.** Le service d'imagerie doit pouvoir relire les comptes rendus validés dans les deux heures. Le dossier présenté à l'auditeur contient une capture de la console de sauvegarde à 07 h 15 et un bon de remise en service à 09 h 05. Les deux pièces semblent démontrer une reprise en 110 minutes. Or 07 h 15 est l'heure de début de la restauration et non celle de l'interruption. L'astreinte a reçu le premier signalement à 06 h 40. À 09 h 05, la base répondait mais il a fallu attendre 09 h 25 pour qu'un praticien confirme la lecture d'un compte rendu de référence avec les bons droits.

| Pièce | Heure | Ce qu'elle démontre |
|---|---|---|
| Main courante | 06 h 40 | Première indisponibilité constatée |
| Fiche d'exploitation | 07 h 15 | Début des opérations de reprise |
| Bon technique | 09 h 05 | Disponibilité du composant |
| Procès-verbal métier | 09 h 25 | Retour du service attendu |

La durée observée est de 165 minutes, soit 45 minutes au-delà de l'objectif. Les 35 minutes avant la restauration et les 20 minutes de validation méritent deux actions distinctes. La direction demande au responsable de permanence de clarifier la chaîne de décision et au service d'imagerie de préparer un jeu d'essai synthétique utilisable la nuit. Le prochain exercice chronométrera séparément les trois intervalles. Supprimer l'étape de validation pour respecter le délai ferait disparaître la preuve même que le service est rendu.

> **ATTENTION** — Une revue de conformité n'autorise pas une intervention sur un dispositif en service. Privilégier les pièces déjà disponibles, les entretiens et les environnements pédagogiques. Une preuve absente est une limite à signaler, pas une invitation à interrompre les soins.

#### Prestataires qualifiés et choix de l'auditeur

L'ANSSI qualifie des prestataires d'audit de la sécurité des systèmes d'information (PASSI) après évaluation de leurs méthodes, de leurs auditeurs et de la protection des informations recueillies. Les portées couvrent notamment l'audit d'architecture, de configuration, de code source, les tests d'intrusion et l'audit organisationnel et physique ; des qualifications analogues existent pour la réponse aux incidents (PRIS) et la détection (PDIS). Le recours à un PASSI n'est pas toujours obligatoire, mais c'est un critère robuste, parfois exigé par un financeur ou par le régime des opérateurs régulés. Il ne garantit pas la connaissance de l'hôpital : demandez des références en établissement de santé et dans le biomédical et, aux Antilles, les modalités d'intervention sur site.

#### Audits et contrôles imposés par des tiers

Une part des audits échappe à l'initiative de l'établissement. Les commissaires aux comptes examinent les contrôles généraux informatiques (habilitations, séparation des tâches, changements, sauvegardes). Les périmètres certifiés passent des audits de surveillance annuels. CNIL, ANSSI pour les opérateurs régulés, ARS et corps d'inspection peuvent intervenir, notamment après un incident. Les assureurs conditionnent la couverture cyber à des prérequis (authentification multifacteur, sauvegardes hors ligne, EDR). Inscrivez ces échéances dans un calendrier unique.

| Audit imposé | Déclencheur | Objet principal | Rythme |
|---|---|---|---|
| Certification des comptes | Loi HPST | Contrôles généraux informatiques | Annuel |
| Certification HAS | Cycle national | Maîtrise des risques, crise | Pluriannuel |
| Contrôle CNIL | Plainte, programme, incident | Traitements, sécurité | Ponctuel |
| Contrôle ANSSI | Désignation OSE | Règles de sécurité NIS | Ponctuel |
| Questionnaire assureur | Souscription, renouvellement | Prérequis techniques | Annuel |

### Ce que l'on audite, projet par projet

Quel que soit le domaine, l'auditeur cherche trois niveaux de preuve. La preuve d'existence montre que le dispositif est défini : politique, procédure, architecture documentée. La preuve d'application montre qu'il fonctionne en routine : enregistrements datés, journaux, comptes rendus. La preuve d'efficacité montre qu'il atteint son but : test réussi, restauration chronométrée, continuité du service démontrée. Les établissements disposent souvent du premier niveau, parfois du deuxième, rarement du troisième, le seul qui compte le jour d'une attaque.

#### Le système de management de la sécurité

L'audit du SMSI vérifie que l'amélioration continue tourne réellement (voir {{ch:smsi}}). L'auditeur examine le périmètre, la politique signée, la date de la dernière appréciation des risques et la cohérence entre la déclaration d'applicabilité et les mesures déployées. Il cherche des décisions, et pas seulement des présentations, dans les deux dernières revues de direction, et échantillonne les non-conformités : cause analysée, action, responsable, échéance. L'audit interne exigé par ISO/IEC 27001 suppose un auditeur indépendant des activités auditées, ce qui passe souvent par un échange entre membres du GHT ; ISO 19011 et ISO/IEC 27007 en donnent la méthode.

#### Continuité et reprise d'activité

L'audit du PCA-PRA part du bilan d'impact : est-il récent, validé par les métiers, cohérent avec l'architecture (voir {{ch:pca-pra}}) ? Un RTO de quatre heures pour le DPI n'a pas de sens si la dernière restauration complète a pris trente heures. L'auditeur lit les comptes rendus d'exercices et la liste des dépendances (annuaire, DNS, réseau, énergie, climatisation), puis visite deux ou trois unités, de nuit si possible : où sont les formulaires papier, la dernière extraction des prescriptions en cours, la liste des numéros utiles ? Le contraste entre le classeur de la DSI et l'armoire de l'unité fournit souvent le constat le plus parlant.

#### Confidentialité des informations médicales et accès aux dossiers

Le décret du 15 mai 2007 relatif à la confidentialité des informations médicales impose la carte de professionnel de santé, ou un dispositif équivalent agréé, pour accéder aux informations médicales informatisées ; les référentiels de la PGSSI-S précisent les niveaux d'authentification attendus. L'auditeur mesure l'écart avec la pratique : part des accès au DPI en authentification forte (carte CPx, e-CPS, badge avec second facteur), comptes génériques du type « IDE nuit », verrouillage des sessions sur les postes partagés, usage et contrôle du bris de glace. Il examine aussi les habilitations (voir {{ch:iam}}) : profils métiers, recertification, retrait au départ, contrôle a posteriori des accès.

**Scénario fictif — Mangot-Vulcin.** L'auditeur constate que deux centres médico-psychologiques rattachés au site partagent un compte unique pour consulter le planning et les dernières observations, faute de lecteurs de cartes aux secrétariats. Le constat est classé majeur non pour les volumes, faibles, mais parce que ces dossiers concernent des soins psychiatriques, parfois sans consentement, et qu'aucune trace nominative ne permet de dire à un patient qui a consulté son dossier. Le plan d'actions retient l'e-CPS pour les soignants mobiles, des badges nominatifs pour les secrétariats, la suppression du compte à six mois et un contrôle des journaux à neuf mois ; le directeur accepte formellement le risque pendant la transition.

#### Sauvegarde et restauration

L'auditeur part de la cartographie applicative, non de la console : chaque application critique figure-t-elle dans la politique, et ses travaux réussissent-ils ? Il contrôle la copie immuable ou hors ligne, la séparation entre comptes d'administration de la sauvegarde et annuaire de production, le chiffrement des supports externalisés et le traitement des échecs (voir {{ch:sauvegarde-restauration}}). Surtout, il assiste à une restauration : base tirée au hasard, environnement isolé, contrôle d'intégrité, vérification par un utilisateur métier, durée comparée au RTO. Douze mois de journaux au vert ne prouvent rien tant que personne n'a relu les données restaurées.

#### Bloc d'accès et accès distants

La direction choisit un échantillon de prestations de télémaintenance clôturées sur le trimestre. Pour chaque intervention, l'auditeur rapproche la demande signée, le périmètre autorisé, le professionnel responsable, la durée prévue, la preuve de fin de l'accès et le compte rendu remis au métier. Si l'heure de fin manque, il ne conclut pas que l'accès a été prolongé : il constate que l'établissement ne peut pas encore démontrer sa clôture. Cette distinction détermine les mesures correctives et évite de transformer une pièce manquante en accusation.

#### Parc, annuaire et correctifs

L'audit du parc mesure le niveau de correctifs, la part de systèmes hors support, les droits d'administration locaux, l'unicité des mots de passe d'administrateur local et le chiffrement des postes nomades. L'annuaire mérite un audit dédié, car il est la clé de voûte des attaques par rançongiciel : comptes à privilèges trop nombreux, comptes de service aux mots de passe anciens, délégations dangereuses, administration des postes, des serveurs et du domaine non cloisonnée. Les systèmes non corrigeables (poste pilotant une modalité d'imagerie, console d'automate) doivent être inventoriés, isolés et couverts par une acceptation de risque signée et revue.

#### Hébergement des données de santé

Lorsque des données de santé sont confiées à un tiers, l'auditeur vérifie le certificat HDS, sa validité et surtout son périmètre : activités couvertes, sites, entité juridique (voir {{ch:hebergement-hds-cloud}}). Il remonte la chaîne de sous-traitance, par exemple un éditeur SaaS adossé à un hébergeur certifié pour certaines activités seulement, et contrôle la localisation des données et des accès d'administration, la réversibilité et la notification des incidents. Le référentiel publié en 2024 renforce les exigences de localisation dans l'Espace économique européen et de transparence sur les transferts ; le calendrier de mise en conformité est à vérifier. Un établissement qui héberge ses propres données n'est pas hébergeur au sens du Code de la santé publique, mais la question se pose dès qu'il héberge pour d'autres membres du GHT.

#### Protection antivirale et détection

Constater qu'un EDR a été acheté ne suffit pas. L'auditeur rapproche l'inventaire de la console pour mesurer la couverture réelle : des écarts de 5 à 15 % sont courants (serveurs oubliés, postes réinstallés, machines biomédicales exclues). Il contrôle la fraîcheur des agents et les exclusions, souvent trop larges sur les serveurs du DPI ou de sauvegarde. Il vérifie surtout la chaîne d'alerte : qui reçoit une alerte critique un dimanche à 3 heures, en combien de temps, avec quelle autorité pour isoler une machine ? Un fichier de test EICAR ou un scénario convenu avec le prestataire de SOC permet de chronométrer la réponse.

#### Réseau et segmentation

L'audit réseau confronte la segmentation documentée à la segmentation réelle : réseaux biomédicaux, techniques (gestion technique du bâtiment, vidéoprotection), bureautiques, d'administration et invités séparés ; flux conformes à la matrice validée ; aucun accès au cœur de réseau pour un ordinateur branché sur une prise libre. L'auditeur examine le contrôle d'accès au réseau (802.1X ou équivalent), l'isolement du Wi-Fi des patients, l'administration par un réseau dédié et les liaisons inter-sites. Dans un GHT, un réseau inter-établissements à plat transforme la compromission d'un membre en compromission de tous.

#### Conformité réglementaire

L'audit de conformité couvre la protection des données et les obligations sectorielles (signalement des incidents graves, hébergement, accès aux dossiers, archivage). Sa logique diffère : il ne s'agit pas seulement de réduire un risque, mais de démontrer à une autorité que les mesures appropriées ont été prises ; une section dédiée lui est consacrée plus loin. Le tableau suivant résume, pour chaque domaine, la preuve souvent présentée et celle que l'auditeur devrait exiger.

| Domaine | Preuve d'existence | Preuve d'efficacité |
|---|---|---|
| SMSI | Politique, déclaration d'applicabilité | Écarts clos avec preuve |
| PCA-PRA | Bilan d'impact, plans | Exercice de bascule réussi |
| Confidentialité | Politique d'accès, profils | Traces nominatives revues |
| Sauvegarde | Politique, copie isolée | Restauration chronométrée |
| Bloc d'accès | Matrice de filtrage | Test externe sans faille critique |
| Parc et annuaire | Politique de correctifs | Taux de correctifs, audit AD |
| Hébergement | Certificat, contrat | Périmètre et sous-traitance vérifiés |
| Antivirus, EDR | Contrat, console | Couverture mesurée, alerte testée |
| Réseau | Schéma, matrice de flux | Flux observés conformes |

### Conduire un audit

#### Cadrer la mission

La qualité d'un audit se joue avant la première réunion. La lettre de mission, signée par le directeur, fixe l'objectif, le périmètre (sites, applications, réseaux, prestataires), le référentiel, la méthode, le calendrier, les interlocuteurs et la diffusion du rapport. Un référentiel unique évite les rapports qui mélangent la norme et les préférences de l'auditeur. Mieux vaut auditer à fond le DPI, l'annuaire et les sauvegardes que survoler soixante applications. Informez les équipes, les représentants du personnel si des journaux nominatifs seront examinés, et les prestataires concernés.

#### Déroulement et rapport

Une mission suit cinq temps : réunion d'ouverture, revue documentaire souvent menée à distance, phase sur site (entretiens avec la direction, la DSI, le DPO, les cadres de santé, le biomédical et les prestataires, observations dans les unités, tests), réunion de clôture qui corrige les erreurs factuelles à chaud, restitution devant la direction. Prévoyez une charge interne de 30 à 50 % des jours d'auditeur. Le rapport sépare une synthèse de deux à quatre pages en langage d'impact, les constats détaillés et les annexes techniques. Chaque constat énonce le critère, la situation, la preuve, le risque et une recommandation, avec une gravité tirée d'une échelle commune à tous les audits.

| Gravité | Définition | Délai cible |
|---|---|---|
| Critique | Compromission ou arrêt des soins probable | 30 jours, mesure d'attente immédiate |
| Majeure | Faille exploitable ou obligation non tenue | 90 jours |
| Mineure | Écart limité, risque faible | 180 jours |
| Observation | Piste d'amélioration | Cycle suivant |

> **NOTE** — Un rapport d'audit technique décrit précisément comment attaquer l'établissement. Limitez sa diffusion, transmettez-le chiffré, conservez-le hors de la messagerie générale et ne joignez jamais ses annexes techniques aux dossiers des instances.

### Exploiter les résultats

Un audit ne vaut que par le plan d'actions qui le suit. Chaque constat retenu reçoit un porteur, une action, un budget, une échéance et un critère de clôture vérifiable. Ceux que l'on décide de ne pas traiter font l'objet d'une acceptation de risque formelle, datée et revue : l'arbitrage est assumé plutôt que subi. Le comité de sécurité suit les écarts critiques et majeurs en retard, et la clôture exige une preuve (relevé daté, exercice de reprise, contre-audit), jamais une déclaration. Inscrivez dès la commande un contre-audit à trois ou six mois : il coûte peu et rend le progrès mesurable. Le script suivant calcule deux indicateurs de suivi à partir d'un export du registre des écarts.

```python
from dataclasses import dataclass
from datetime import date

DELAI_MAX_JOURS = {"critique": 30, "majeure": 90, "mineure": 180}


@dataclass(frozen=True)
class Ecart:
    ref: str
    gravite: str
    ouvert_le: date
    clos_le: date | None = None


def en_retard(ecarts: list[Ecart], jour: date) -> list[tuple[str, int]]:
    retards = []
    for e in ecarts:
        age = (jour - e.ouvert_le).days
        if e.clos_le is None and age > DELAI_MAX_JOURS[e.gravite]:
            retards.append((e.ref, age))
    return sorted(retards, key=lambda r: r[1], reverse=True)


def taux_cloture(ecarts: list[Ecart], gravite: str) -> float:
    cibles = [e for e in ecarts if e.gravite == gravite]
    if not cibles:
        return 1.0
    return sum(e.clos_le is not None for e in cibles) / len(cibles)


registre = [
    Ecart("PT-01", "critique", date(2026, 6, 2), date(2026, 6, 20)),
    Ecart("PT-02", "critique", date(2026, 6, 2)),
    Ecart("AD-07", "majeure", date(2026, 3, 15)),
    Ecart("SV-03", "mineure", date(2026, 9, 1), date(2026, 11, 5)),
]
taux = taux_cloture(registre, "critique")
print(en_retard(registre, date(2026, 12, 15)))
print(f"Écarts critiques clos : {taux:.0%}")
```

Au 15 décembre, le script signale l'écart majeur AD-07 (275 jours) et l'écart critique PT-02 (196 jours), pour un taux de clôture des critiques de 50 %. Le comité doit alors financer, accepter formellement le risque ou réviser l'échéance, mais pas laisser vieillir.

**Scénario fictif.** Au CHA, la direction avait déclaré achevée la revue des droits de vingt agents mutés. La feuille de présence du comité était signée, mais seuls douze dossiers comportaient une décision et sa date d'application. Le comité rouvre les huit autres dossiers. Les responsables de service confirment les fonctions exercées, la DSI apporte la preuve de la mise à jour et le contrôle interne vérifie les dates sur un nouvel échantillon au trimestre suivant. Il distingue désormais deux indicateurs : la proportion de décisions prises et la proportion effectivement appliquée.

### La conformité : démontrer plutôt que déclarer

#### Contexte et objectifs

Les obligations se sont empilées : RGPD et loi Informatique et Libertés, Code de la santé publique (secret, hébergement, signalement des incidents graves), règles NIS pour les GHT désignés opérateurs de services essentiels, certification HAS, certification des comptes, conditions des financements comme le programme CaRE, exigences des assureurs (voir {{ch:cadre-juridique}}). Chacune a son vocabulaire et ses auditeurs, d'où le risque d'une conformité de façade, documentée sans rien changer dans les unités. La parade est un référentiel unique de contrôles reliés aux exigences qu'ils couvrent : la revue semestrielle des habilitations du DPI sert à la fois l'ISO 27001, le RGPD, le décret de 2007 et les commissaires aux comptes.

Côté protection des données, les objets à tenir sont connus. Le registre des activités de traitement décrit les finalités réelles, pas la liste des applications. Les analyses d'impact sont requises pour les traitements à risque élevé ; la liste de la CNIL des opérations soumises à AIPD vise notamment les traitements de données de santé mis en œuvre par les établissements pour la prise en charge des personnes (version en vigueur à vérifier). Les contrats de sous-traitance contiennent les clauses de l'article 28 du RGPD. Information des patients, exercice des droits, durées de conservation, transferts hors de l'Union et registre interne des violations complètent l'ensemble. Le DPO conseille et contrôle ; il ne porte pas la conformité à la place des responsables de traitement.

#### Les contrôles de la CNIL

La CNIL contrôle sur place, sur pièces, sur audition ou en ligne, à la suite d'une plainte, d'une notification de violation ou dans le cadre des thématiques prioritaires qu'elle annonce chaque année. Sur place, ses agents accèdent aux locaux professionnels, se font présenter traitements et mesures de sécurité et dressent un procès-verbal. Les suites vont de la clôture à la mise en demeure puis, devant la formation restreinte, au rappel à l'ordre, à l'injonction ou à l'amende, avec une publicité qui pèse souvent plus que le montant ; le régime applicable aux personnes publiques présente des particularités à vérifier dans la loi de 1978 en vigueur. Désignez à l'avance un point d'accueil, tenez prêts registre, AIPD, PSSI, politique de journalisation et contrats, et ne faites jamais obstacle au contrôle : l'entrave est elle-même sanctionnée.

#### Piloter par indicateurs

Quelques indicateurs suffisent ; leur fiche détaillée relève du tableau de bord de sécurité.

| Indicateur | Formule | Cible indicative |
|---|---|---|
| Registre à jour | Traitements revus dans l'année / total | ≥ 90 % |
| AIPD réalisées | AIPD faites / AIPD requises | 100 % |
| Contrats conformes | Contrats avec clauses art. 28 / total | ≥ 95 % |
| Demandes d'accès | Traitées dans le délai / reçues | 100 % |
| Violations | Notifiées sous 72 h / notifiables | 100 % |
| Recertification | Comptes revus / comptes actifs | ≥ 95 % |
| Sensibilisation | Agents formés dans l'année / effectif | ≥ 80 % |

### Coûts, mutualisation et GHT

#### Ordres de grandeur financiers

Les montants suivants sont indicatifs, hors taxes, pour un établissement de 650 lits, à recaler sur devis ; les taux journaliers des auditeurs qualifiés se situent couramment entre 900 et 1 500 € (voir {{ch:aspects-financiers-securite}}). Aux Antilles, ajoutez 2 à 3 k€ de déplacement par auditeur et par mission, ou négociez une partie des travaux à distance.

| Prestation | Charge typique | Coût indicatif |
|---|---|---|
| Test d'intrusion externe | 5 à 8 jours | 6 à 12 k€ |
| Test interne et audit d'annuaire | 10 à 15 jours | 12 à 22 k€ |
| Audit organisationnel complet | 15 à 25 jours | 18 à 35 k€ |
| Audit de configuration | 4 à 8 jours | 5 à 12 k€ |
| Hameçonnage simulé | Forfait annuel | 3 à 8 k€ |
| Audit de conformité RGPD | 8 à 15 jours | 10 à 20 k€ |

Un programme annuel de 60 à 100 k€, temps interne en sus, reste modeste au regard du coût d'une crise. Des financements nationaux ou régionaux ont parfois couvert audits et exercices : interrogez l'ARS sur les dispositifs ouverts au moment de la commande.

#### Le cas des GHT

La convergence des SI du GHT, sous la responsabilité de l'établissement support, change l'échelle de l'audit (voir {{ch:ght}}). Les infrastructures communes (annuaire, messagerie, réseau inter-sites, DPI convergent) s'auditent une fois pour tous, sur un marché mutualisé qui réduit les coûts et harmonise l'échelle de gravité. Les spécificités locales s'auditent membre par membre : un établissement de santé mentale n'a ni les flux ni les enjeux de confidentialité d'un hôpital de proximité. Les audits croisés entre RSSI des membres apportent à moindre coût l'indépendance requise pour l'audit interne. Le plan consolidé fait apparaître le maillon faible, qui fixe le niveau de risque du groupement.

### Construire un programme d'audit pluriannuel

Le programme couvre chaque domaine sur trois ans, avec une intensité proportionnée au risque. Il alterne contrôles internes fréquents et audits externes espacés, réserve une marge pour les audits déclenchés par un événement (nouveau DPI, migration, incident) et s'aligne sur les échéances imposées. Validé par le comité de sécurité, budgété et publié, il permet aux équipes d'anticiper la charge.

| Domaine | Année 1 | Année 2 | Année 3 |
|---|---|---|---|
| SMSI | Audit interne | Audit interne | Audit externe |
| PCA-PRA | Exercice, audit externe | Exercice | Exercice, audit interne |
| Accès et confidentialité | Revue, audit externe | Revue semestrielle | Revue, audit croisé |
| Sauvegarde | Restaurations, audit externe | Restaurations | Restaurations, audit interne |
| Bloc d'accès | Test externe | Test externe | Test externe |
| Parc et annuaire | Audit d'annuaire | Contrôle des correctifs | Test interne complet |
| Hébergement HDS | Revue des certificats | Revue des contrats | Audit d'un hébergeur |
| EDR et détection | Mesure de couverture | Test de détection | Exercice offensif |
| Réseau | Contrôle de flux | Audit d'architecture | Contrôle de flux |
| Conformité RGPD | Audit externe | Revue du registre | Audit croisé GHT |

**Scénario fictif.** Le GHT fictif des Alizés bâtit son premier programme triennal. Le CHA, établissement support, concentre l'effort externe de la première année sur l'annuaire commun, le bloc d'accès et les sauvegardes, qui concernent les quatre membres. L'établissement de santé mentale obtient un audit de confidentialité prioritaire, compte tenu de la sensibilité de ses dossiers et des accès de ses équipes mobiles. Les deux hôpitaux de proximité bénéficient d'audits croisés conduits par le RSSI de groupement. Un marché unique de trois ans à bons de commande réduit d'environ un quart le coût du jour d'auditeur et confie les contre-audits au même prestataire.

### Erreurs fréquentes

- **Auditer sans objectif** — Le rapport ne répond à aucune décision et rejoint une armoire.
- **Confondre certification et sécurité** — Un certificat atteste un système de management sur un périmètre, pas l'absence de failles.
- **Se contenter du déclaratif** — Sans échantillon, test ni visite des unités, l'audit mesure la qualité de la documentation.
- **Perturber le soin pour obtenir une preuve** — Un automate bloqué pendant les tests ruine la confiance des soignants.
- **Laisser vieillir les écarts** — Les mêmes constats d'un audit à l'autre signalent un problème de gouvernance, pas de technique.
- **Clore sur déclaration** — Sans preuve ni contre-audit, la clôture n'est qu'une promesse.

Avant de lancer un audit, vérifiez que la commande est mûre :

- [ ] Objectif explicite et décision attendue
- [ ] Lettre de mission signée par la direction générale
- [ ] Référentiel unique et échelle de gravité commune
- [ ] Périmètre réaliste, exclusions biomédicales documentées
- [ ] Règles de confidentialité partagées avec les intervenants
- [ ] Charge interne planifiée, interlocuteurs disponibles
- [ ] Diffusion du rapport et destruction des preuves encadrées
- [ ] Contre-audit prévu et budgété

### En résumé

- Contrôle interne, audit, test d'intrusion, certification et contrôle d'autorité répondent à des questions différentes : choisissez selon la décision à éclairer.
- Les audits organisationnels voient les processus, les audits techniques les configurations, les tests d'intrusion les chemins d'attaque.
- La qualification PASSI garantit méthode et confidentialité ; vérifiez en plus l'expérience hospitalière et biomédicale du prestataire.
- Dans chaque domaine, exigez la preuve d'efficacité : restauration chronométrée, alerte testée, flux observés, accès nominatifs tracés.
- À l'hôpital, tout test exige des règles d'engagement écrites et la protection des réseaux biomédicaux.
- Un audit ne vaut que par son plan d'actions : porteur, échéance, preuve de clôture, acceptation formelle des risques non traités, contre-audit.
- La conformité se démontre par un référentiel unique de contrôles reliés aux exigences et par quelques indicateurs suivis.
- Le GHT mutualise l'audit des infrastructures communes et organise des audits croisés dans un programme triennal budgété.
