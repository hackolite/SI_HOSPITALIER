## Gérer les identités et les accès

Qui est qui, qui a droit à quoi, qui a fait quoi : beaucoup d'hôpitaux ne savent pas répondre à ces trois questions sans une journée de recherches croisées entre la direction des ressources humaines, les affaires médicales et une dizaine de consoles d'administration. La gestion des identités et des accès (*identity and access management*, IAM) relie la décision de recrutement à l'ouverture d'un compte, la fonction exercée à un profil applicatif, le badge à une session, et chaque consultation de dossier à une trace exploitable. Ce chapitre la traite comme un grand projet de sécurité : enjeux, cartes CPx et e-CPS, architecture, sources des identités, habilitations, accès, autorités de certification, règles d'accès au dossier médical, confidentialité vis-à-vis des équipes techniques et des prestataires, planning, coûts et GHT. Les mécanismes d'authentification eux-mêmes sont présentés au {{ch:authentification-mots-de-passe}} ; l'identité des patients relève du {{ch:identite-admissions}}.

### Contexte, enjeux et objectifs

#### Un problème d'organisation avant d'être un problème technique

Le Centre hospitalier des Alizés (CHA), établissement fictif de 650 lits, emploie environ 3 000 personnes, auxquelles s'ajoutent internes, étudiants, intérimaires recrutés parfois la veille, praticiens libéraux, prestataires et équipes d'assistance des éditeurs. Cette population se renouvelle par vagues : les internes changent de stage en mai et en novembre, chaque rentrée des instituts de formation amène des dizaines de stagiaires. En face, plusieurs dizaines d'applications gèrent leur propre base de comptes, et un départ exige des actions manuelles dans autant de consoles, confiées à des équipes qui n'en sont informées que si quelqu'un y pense. D'où les comptes actifs des mois après un départ, les comptes génériques partagés par une unité et les droits accumulés au fil des mobilités. L'IAM est d'abord un processus qui transforme une décision administrative en effets techniques, avec un responsable pour chaque étape.

#### Ce que l'on risque

Le premier enjeu est le secret : la consultation d'un dossier par curiosité (personnalité hospitalisée, collègue, voisin, ancien conjoint) est une faute disciplinaire et peut constituer une violation du secret professionnel au sens de l'article 226-13 du Code pénal ; elle n'est détectable que si les accès sont nominatifs et tracés. Le deuxième est cyber : les rançongiciels qui ont frappé des hôpitaux français depuis 2021 progressent typiquement grâce à des comptes valides, souvent à privilèges, parfois ceux d'un prestataire jamais désactivés. Le troisième est la conformité : le décret n° 2007-960 du 15 mai 2007 subordonne l'accès aux informations médicales informatisées à la carte de professionnel de santé ou à un dispositif équivalent agréé, le RGPD exige des mesures de sécurité appropriées, la certification des comptes contrôle la séparation des tâches et la certification HAS interroge la maîtrise des accès au dossier. Le quatrième est le temps soignant : trente authentifications de vingt secondes par poste font dix minutes perdues par jour, et cette friction pousse au partage de sessions.

#### Objectifs du projet

Un projet IAM se juge à des résultats mesurables, pas au nombre de connecteurs installés. Les cibles ci-dessous sont indicatives.

| Objectif | Indicateur | Cible indicative |
|---|---|---|
| Comptes rattachés à une identité | Part des comptes nominatifs rattachés | > 98 % |
| Droits prêts à l'arrivée | Arrivées avec accès dès le premier jour | > 90 % |
| Fermeture rapide au départ | Délai médian de désactivation | < 24 h |
| Droits revus | Profils recertifiés dans l'année | 100 % |
| Privilèges protégés | Comptes d'administration sous MFA | 100 % |
| Accès rapide au poste de soins | Temps d'ouverture de session | < 10 s |

La protection des comptes à privilèges et la fermeture au départ réduisent le risque le plus vite et coûtent peu. L'authentification rapide au poste de soins conditionne l'adhésion des équipes. La recertification complète vient ensuite, quand le référentiel d'identité est fiable : construire un modèle de rôles exhaustif avant d'avoir nettoyé les sources revient à automatiser des données fausses.

### Cartes CPx, e-CPS et cadre national

#### La famille des cartes CPx

Les cartes CPx sont des cartes à puce délivrées par l'Agence du numérique en santé (ANS) et adossées à l'infrastructure de gestion de clés IGC Santé. La carte de professionnel de santé (CPS) est attribuée aux professionnels enregistrés au répertoire partagé des professionnels de santé (RPPS) ; elle porte leur identité, leur profession et des certificats d'authentification et de signature protégés par un code personnel. La carte de personnel d'établissement (CPE) est destinée aux personnels non soignants agissant sous la responsabilité d'une structure, qui la commande et en répond. La carte de professionnel en formation (CPF) vise les étudiants des professions de santé. D'autres déclinaisons existent, notamment pour les responsables de structure. À l'hôpital, ces cartes servent surtout à l'accès aux services nationaux, à la signature de certains documents et parfois à l'ouverture de session.

| Moyen | Titulaires | Usage hospitalier typique | Point d'attention |
|---|---|---|---|
| CPS | Professionnels inscrits au RPPS | Signature, services nationaux | Lecteur et code requis |
| CPE | Personnels non soignants | Accès délégué, services nationaux | Commandée par la structure |
| CPF | Étudiants en santé | Accès encadré en stage | Durée liée à la formation |
| e-CPS | Professionnels équipés d'un mobile | Services via Pro Santé Connect | Mobile et couverture réseau |
| Badge interne | Tout agent ou intervenant | Accès physique, session de poste | Moyen de l'établissement |

L'usage de la carte au poste suppose un lecteur, le composant cryptographique fourni par l'ANS et une intégration dans le système et les applications. Le code se bloque après plusieurs erreurs : sans procédure locale de déblocage, un médecin bloqué un dimanche ne peut plus signer. Une carte prêtée et laissée dans le lecteur est pire qu'un mot de passe partagé, car elle engage la signature de son titulaire.

> **NOTE** — Le périmètre des cartes CPx (populations éligibles, situation des internes, durée de validité, modalités de commande) évolue avec la bascule progressive des professions vers le RPPS et la modernisation des cartes. Vérifiez les règles en vigueur auprès de l'ANS avant de les inscrire dans une procédure interne.

#### e-CPS et Pro Santé Connect

L'e-CPS est la déclinaison mobile de la carte : une application activée à partir de la carte physique ou par un enrôlement à distance, qui permet de s'authentifier sans lecteur. Elle s'utilise avec Pro Santé Connect (PSC), fournisseur d'identité national fédéré fondé sur OpenID Connect, qui transmet au service raccordé une identité vérifiée comprenant l'identifiant national du professionnel. Pour un établissement, PSC simplifie l'accès des professionnels extérieurs (médecins traitants, libéraux, partenaires du territoire) à un portail ville-hôpital sans compte local à gérer ; il peut aussi être déclaré comme fournisseur externe auprès du fournisseur d'identité de l'établissement. L'e-CPS a ses limites : elle suppose un téléphone, souvent personnel, et une couverture réseau qui manque dans certains sous-sols et zones mal desservies ; elle ne remplace pas l'ouverture rapide d'une session sur un poste partagé.

#### Ce qu'exige le cadre national

La politique générale de sécurité des systèmes d'information de santé (PGSSI-S) comprend un référentiel d'identification électronique qui fixe les moyens acceptables et leurs niveaux de garantie. Il distingue l'authentification directe, où le professionnel s'authentifie auprès du service avec un moyen national, et l'authentification indirecte, où l'établissement authentifie son agent par ses propres moyens puis accède au service sous sa responsabilité, avec un certificat de personne morale. Ce référentiel a été rendu opposable par arrêté et assorti d'échéances ; dates et niveaux sont à vérifier dans la version en vigueur, car ils ont été ajustés depuis leur publication. L'établissement doit donc pouvoir démontrer que ses moyens internes atteignent le niveau requis, que l'identité des agents est vérifiée à l'enrôlement et que les accès sont nominatifs et tracés.

### Architecture d'une infrastructure de cartes et d'authentification

#### Les briques et leurs liens

Une infrastructure IAM hospitalière s'organise en couches : des sources qui font autorité sur les personnes, un référentiel d'identité qui consolide et décide, des cibles où les comptes sont créés, des services d'authentification et, en transverse, la confiance cryptographique.

```text
SOURCES                   RÉFÉRENTIEL D'IDENTITÉ        CIBLES
SIRH               ──┐                                 ┌──► Annuaire (AD, LDAP)
Affaires médicales ──┤   ┌───────────────────────┐     ├──► Messagerie, intranet
RPPS               ──┼─► │ identités, rôles,     │ ────┼──► DPI, PACS, SGL, GEF
Intérim, stages    ──┤   │ workflows, audit      │     └──► Autres : tickets tracés
Prestataires       ──┘   └───────────────────────┘

AUTHENTIFICATION   badge, CPS, e-CPS ──► session de poste, e-SSO
FÉDÉRATION         fournisseur d'identité (SAML, OIDC) ◄── Pro Santé Connect
ADMINISTRATION     bastion, coffre de secrets, MFA résistant à l'hameçonnage
CONFIANCE          AC interne, IGC Santé, AC publiques
```

Le référentiel reçoit les mouvements des sources, rapproche les fiches d'une même personne, attribue un identifiant pivot, calcule les rôles et déclenche création, modification ou désactivation des comptes. Les cibles sans connecteur reçoivent une demande d'intervention dont la clôture est tracée, ce qui vaut mieux qu'un connecteur fragile pour une application en fin de vie. L'annuaire et Kerberos servent l'ouverture de session, un fournisseur d'identité fédéré (Keycloak en est un exemple ouvert) sert les applications web par SAML 2.0 ou OpenID Connect, et un logiciel d'authentification unique d'entreprise (e-SSO) couvre les clients lourds. Trois principes s'imposent : une seule source faisant autorité par attribut ; un référentiel protégé comme l'annuaire, puisqu'il peut créer des comptes d'administration ; aucune panne de brique qui bloque les soins, les comptes existants continuant de fonctionner et un secours par mot de passe étant documenté si les lecteurs de badges tombent.

#### Le service de gestion des cartes

Cartes et badges ont un cycle de vie qui exige un service identifié, et non une activité diffuse entre l'accueil, le bureau du personnel et l'informatique. Ce service commande les CPE, accompagne les professionnels pour leur CPS, remet les cartes en main propre contre vérification d'identité, gère déblocage des codes, opposition en cas de perte, renouvellement et restitution. Il encode les badges internes, les associe à une identité du référentiel et délivre des badges temporaires valables une journée. Un badge identifié par son seul numéro de série sans contact se clone avec un matériel bon marché : préférez une puce à authentification cryptographique. Le guichet ouvre aux heures de bureau, mais le cadre ou l'administrateur de garde dispose d'une délégation limitée pour les nuits et les week-ends. Deux indicateurs suffisent : délai de remise à l'arrivée et badges actifs dont le titulaire est parti.

> **ASTUCE** — Traitez les arrivées d'internes comme une opération planifiée : liste nominative obtenue trois semaines avant le changement de semestre, comptes précréés avec date d'activation, demi-journée d'accueil où chacun repart avec badge, code, profil vérifié et vingt minutes de formation à la session rapide.

#### Les services aux utilisateurs

L'utilisateur juge l'IAM à quelques services : un portail de réinitialisation du mot de passe après vérification solide (pas de questions secrètes dont la réponse traîne sur les réseaux sociaux), un catalogue de droits soumis à validation, la consultation de ses propres droits, la délégation temporaire des validations d'un cadre. Le support, joignable jour et nuit, vérifie l'identité avant toute réinitialisation de mot de passe ou de second facteur (rappel sur un numéro connu, confirmation hiérarchique, présentation physique pour les privilèges), car se faire passer au téléphone pour un agent pressé est une technique d'intrusion éprouvée. Un parcours d'arrivée réunit remise du badge, signature de la charte d'usage du SI et courte formation.

#### Autorités de certification

Trois familles d'autorités de certification (AC) cohabitent. Les fondements des certificats X.509 et de leur révocation sont exposés au {{ch:cryptographie}} ; on s'intéresse ici à leur exploitation.

| Famille d'AC | Émetteur | Usages | Point d'attention |
|---|---|---|---|
| IGC Santé | ANS | Cartes CPx, certificats de structure | Procédures nationales |
| AC interne | Établissement ou GHT | Postes, 802.1X, serveurs internes | Racine hors ligne |
| AC publiques | Autorités du marché | Portails exposés sur Internet | Durées raccourcies |

L'IGC Santé émet les certificats des cartes et des certificats logiciels de personne morale ou de serveur, utilisés avec les services nationaux et les messageries sécurisées de santé. L'AC interne certifie postes, serveurs et authentification réseau ; sa racine reste hors ligne et ses clés sont protégées, idéalement dans un module matériel de sécurité, car sa compromission permettrait de fabriquer des identités de confiance. Pour les AC publiques, le CA/Browser Forum a adopté en 2025 une réduction progressive de la durée maximale des certificats TLS, jusqu'à quelques semaines vers 2029 (calendrier à vérifier), ce qui impose un renouvellement automatisé (protocole ACME). L'incident le plus fréquent reste l'expiration oubliée d'un certificat, qui coupe une interface de résultats un vendredi soir ; un inventaire supervisé (expiration, propriétaire, procédure) prévient l'essentiel de ces pannes.

### Sources des identités et cycle de vie

#### Qui fait foi pour qui

Le référentiel ne crée pas d'identité : il consomme celles que fournissent des sources faisant autorité, chacune pour une population, avec une fiabilité inégale.

| Source | Population | Apport principal | Fiabilité typique |
|---|---|---|---|
| SIRH | Personnels non médicaux | Fonction, affectation, dates | Bonne, sauf contrats courts |
| Affaires médicales | Praticiens, internes | Statut, spécialité, pôle | Variable, listes tardives |
| RPPS (Annuaire santé) | Professionnels de santé | Identifiant national, profession | Référence nationale |
| Intérim, planning | Intérimaires | Mission, dates, unité | Faible, souvent la veille |
| Écoles, universités | Étudiants, stagiaires | Dates de stage, terrain | Listes tardives |
| Contrats | Prestataires, éditeurs | Société, intervenant, durée | Souvent incomplète |

Le RPPS ne dit rien de l'affectation locale, mais il fournit l'identifiant national et la profession, qui permettent de vérifier qu'un praticien est ce qu'il déclare et d'alimenter messagerie sécurisée, prescription et services nationaux. Les professions encore enregistrées dans l'ancien répertoire ADELI basculent progressivement vers le RPPS, selon un calendrier à vérifier. Pour les populations sans source structurée, intérimaires et prestataires en tête, il faut créer une source : un formulaire rempli par le cadre ou le responsable du contrat, avec date de fin obligatoire et validation. L'identifiant pivot reste stable quand une personne passe d'intérimaire à contractuelle puis à titulaire ; le matricule de paie, qui change avec le statut, ne convient pas, et un identifiant de connexion n'est jamais réattribué.

#### Arrivées, mobilités, départs

Le cycle de vie tient en trois événements, souvent désignés par l'anglais *joiner, mover, leaver*. À l'arrivée, l'identité est créée quelques jours avant la prise de poste, avec des comptes inactifs jusqu'à la date d'effet. Les arrivées imprévues, fréquentes la nuit, passent par une procédure accélérée ouverte au cadre de garde, régularisée sous soixante-douze heures. La mobilité est le piège classique : l'agent muté conserve ses anciens droits et en accumule de nouveaux. Règle simple : à chaque changement de rôle, les droits de l'ancien expirent après une courte période de transition, sauf confirmation explicite. Les absences prolongées suspendent les accès sans supprimer le compte. Au départ, la désactivation intervient à la date de fin, immédiatement en cas de départ conflictuel ; le compte désactivé est conservé le temps d'exploiter les traces. Le maillon faible est l'information RH, saisie dans la paie après coup : une déclaration de départ par le cadre, qui déclenche la désactivation sans attendre la paie, comble ce décalage.

### Gérer les habilitations

#### Du métier au profil : un modèle de rôles

Le contrôle d'accès fondé sur les rôles (*role-based access control*, RBAC) attribue des droits à des rôles, puis des rôles aux personnes. À l'hôpital, un rôle utile combine une fonction (infirmier, médecin, secrétaire médicale, cadre, pharmacien, agent des admissions) et un périmètre (unité, pôle, site). Les droits de naissance (annuaire, messagerie, intranet) sont accordés à tout agent ; les droits de rôle découlent de la fonction et de l'affectation, comme le profil infirmier du DPI pour les patients de l'unité ; les droits sur demande (export de données, administration, accès à un autre site) relèvent d'une décision individuelle validée. Une vingtaine à une quarantaine de rôles bien conçus couvrent en général la grande majorité des agents ; modéliser chaque cas particulier conduit à des centaines de rôles que personne ne maintient. Chaque rôle a un propriétaire métier, et non informatique.

```yaml
role: ide-unite-soins
libelle: Infirmier(e) d'unité de soins
proprietaire: direction-des-soins
populations: [titulaire, contractuel, interimaire]
perimetre: unite-affectation
droits-de-naissance: [compte-annuaire, messagerie, intranet]
applications:
  dpi: {profil: infirmier, contexte: patients-de-l-unite}
  circuit-medicament: {profil: administration}
  planification: {profil: consultation}
fin-des-droits-interimaire: fin-de-mission
recertification: annuelle
```

Certaines décisions dépendent d'attributs de contexte (présence du patient dans l'unité, site, horaire, garde) : on parle de contrôle fondé sur les attributs (ABAC). Ce contrôle est le plus souvent réalisé par l'application elle-même : l'IAM dit qui est infirmier de quelle unité, le DPI en déduit quels dossiers ouvrir.

#### Séparation des tâches, exceptions et délégations

Certaines combinaisons de droits sont dangereuses même si chaque droit est légitime. En gestion économique et financière, la même personne ne devrait pas créer un fournisseur, modifier ses coordonnées bancaires et valider ses factures ; les commissaires aux comptes le vérifient. Dans l'IAM, demandeur, approbateur et exécutant d'un droit sensible sont distincts ; au circuit du médicament, prescription et validation pharmaceutique relèvent de profils différents. Ces incompatibilités se déclarent dans une matrice contrôlée à chaque attribution. Chaque dérogation a un motif, un approbateur et une date de fin, et réapparaît à la revue suivante ; les délégations temporaires expirent d'elles-mêmes.

#### Recertifier et revoir les droits

La recertification échoue quand elle soumet à un cadre de santé quatre cents lignes illisibles, validées en deux minutes. Elle réussit quand on sépare deux exercices. La revue technique, continue et menée par l'équipe IAM, détecte comptes orphelins (titulaire inconnu ou parti), dormants, non recertifiés et cumuls interdits. La recertification managériale, annuelle pour les droits courants et semestrielle pour les privilèges et les accès transversaux au dossier, ne présente au responsable que les écarts au modèle de rôle ; ses preuves servent aux auditeurs. L'exemple suivant illustre la revue technique d'un export de comptes. Il commence par le charger.

```python
import csv
import io
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Compte:
    login: str
    matricule: str
    application: str
    profil: str
    derniere_connexion: date
    recertifie_le: date | None


def charger(export: str) -> list[Compte]:
    comptes: list[Compte] = []
    for ligne in csv.DictReader(io.StringIO(export.strip())):
        recertif = ligne["recertifie_le"]
        comptes.append(
            Compte(
                login=ligne["login"],
                matricule=ligne["matricule"],
                application=ligne["application"],
                profil=ligne["profil"],
                derniere_connexion=date.fromisoformat(ligne["derniere_connexion"]),
                recertifie_le=date.fromisoformat(recertif) if recertif else None,
            )
        )
    return comptes
```

Les règles tiennent dans une fonction : un compte sans matricule qui n'est pas un compte de service n'a pas de titulaire ; un matricule absent des identités actives signale un orphelin ; une connexion ancienne, un compte dormant ; la recertification est plus fréquente pour les profils à privilèges.

```python
from datetime import timedelta

PROFILS_PRIVILEGIES = {"admin-domaine", "admin-base", "service"}
DORMANCE = timedelta(days=90)


def periodicite(compte: Compte) -> timedelta:
    privilegie = compte.profil in PROFILS_PRIVILEGIES
    return timedelta(days=183 if privilegie else 365)


def anomalies(compte: Compte, actives: set[str], jour: date) -> list[str]:
    constats: list[str] = []
    if not compte.matricule and compte.profil != "service":
        constats.append("sans titulaire")
    elif compte.matricule and compte.matricule not in actives:
        constats.append("orphelin")
    if jour - compte.derniere_connexion > DORMANCE:
        constats.append("dormant")
    if compte.recertifie_le is None:
        constats.append("jamais recertifié")
    elif jour - compte.recertifie_le > periodicite(compte):
        constats.append("recertification échue")
    return constats
```

Reste à appliquer ces règles à un export fictif.

```python
EXPORT = """
login,matricule,application,profil,derniere_connexion,recertifie_le
adurand,10412,DPI,infirmier,2026-12-14,2026-07-01
bmartin,10988,DPI,medecin,2026-09-02,
cleroy,,GEF,gestionnaire,2026-12-12,2026-03-15
jtech,11057,annuaire,admin-domaine,2026-12-13,2026-04-30
svc-labo,,interfaces,service,2026-12-15,2025-11-20
"""
IDENTITES_ACTIVES = {"10412", "11057"}

for compte in charger(EXPORT):
    constats = anomalies(compte, IDENTITES_ACTIVES, date(2026, 12, 15))
    if constats:
        print(f"{compte.login:<10}{compte.application:<12}" + " ; ".join(constats))
```

```text
bmartin   DPI         orphelin ; dormant ; jamais recertifié
cleroy    GEF         sans titulaire
jtech     annuaire    recertification échue
svc-labo  interfaces  recertification échue
```

Le compte bmartin, dont le titulaire est parti en septembre, illustre un départ non répercuté ; le compte de gestion sans matricule trahit une création hors processus ; les deux comptes à privilèges ont dépassé leur échéance semestrielle. En production, les identités actives agrègent toutes les sources, et la revue vérifie aussi le propriétaire de chaque compte de service, l'absence de second facteur sur les privilèges et les cumuls interdits.

### Gérer les accès

#### Authentification unique et poste partagé

Le poste de soins partagé concentre la difficulté : dix à vingt utilisateurs par jour, quelques minutes chacun, dans une salle où l'on est sans cesse interrompu. Une session nominative complète par utilisateur offre la meilleure traçabilité mais s'ouvre en plusieurs dizaines de secondes. Une session technique permanente avec authentification dans chaque application est rapide à l'ouverture mais multiplie les saisies. Le modèle le plus répandu dans les projets récents combine une session partagée ou une bascule rapide d'utilisateur, un badge sans contact (ou la CPS) avec code court, et un e-SSO qui injecte les identifiants et bascule la session quand un autre badge se présente. Les applications web devraient plutôt s'appuyer sur la fédération, l'injection de mots de passe supposant un coffre de secrets très protégé. Le délai de verrouillage est un arbitrage clinique : trop court, il interrompt une saisie au chevet ; trop long, il laisse un dossier ouvert dans un couloir. Des valeurs différenciées selon les lieux valent mieux qu'une règle unique. La configuration du poste partagé est traitée au {{ch:securisation-parc}}.

#### Authentification multifacteur

La MFA se déploie par ordre de risque : d'abord les comptes d'administration, avec un facteur résistant à l'hameçonnage (clé FIDO2 ou carte à puce) ; puis tous les accès depuis l'extérieur (accès distant, messagerie en ligne, prestataires, éditeurs) ; puis les applications en nuage exposées sur Internet. À l'intérieur, le badge associé à un code court constitue déjà deux facteurs, possession et connaissance, sans friction supplémentaire. Les notifications à valider sur téléphone sont vulnérables aux attaques par saturation ; la saisie d'un nombre affiché limite ce risque, et le SMS reste le facteur le plus faible. Le point fragile est la réinscription d'un facteur perdu, qui doit être aussi exigeante que l'inscription initiale. Enfin, le téléphone personnel ne s'impose pas comme second facteur : une clé matérielle est proposée à qui refuse.

#### Bris de glace : deux usages à ne pas confondre

Le bris de glace clinique permet à un professionnel d'ouvrir en urgence un dossier hors de son périmètre : il déclare un motif, l'accès est ouvert pour une durée limitée, tracé de façon renforcée et revu a posteriori. Si une part importante des accès d'un service passe par ce mécanisme, les règles ordinaires sont mal calibrées et le bris de glace devient une habitude qui ne protège plus rien. Le bris de glace technique désigne les comptes d'urgence d'administration utilisés quand le fournisseur d'identité, l'annuaire ou le service MFA sont indisponibles, typiquement pendant une cyberattaque. Peu nombreux, exclus des politiques d'accès conditionnel, protégés par un secret long sous pli scellé et une clé matérielle, ils déclenchent une alerte à chaque usage et sont testés au moins deux fois par an lors des exercices de continuité.

> **ATTENTION** — Un compte d'urgence jamais testé n'existe pas. Le jour de la crise, on découvre que son mot de passe a expiré, qu'il dépend du service MFA tombé ou que l'enveloppe est restée dans un bureau inaccessible.

#### Comptes à privilèges, comptes techniques et comptes génériques

Les comptes à privilèges sont la cible prioritaire des attaquants, car un seul suffit à chiffrer un parc. Leur inventaire dépasse les administrateurs du domaine : hyperviseurs, stockage, sauvegarde, bases, réseau, IAM, mais aussi administrateurs fonctionnels du DPI, qui peuvent modifier les habilitations et donc s'ouvrir tous les dossiers. Chaque administrateur a un compte dédié, distinct de son compte bureautique, utilisé depuis un poste d'administration ou via un bastion qui authentifie, autorise, enregistre et, pour les prestataires, filme les sessions. Les élévations temporaires réduisent le nombre de privilèges permanents, et l'administration de la sauvegarde est isolée de l'annuaire principal pour que sa compromission n'emporte pas la capacité de restaurer. Les comptes techniques (service, interface, traitements par lots) ont un propriétaire, une finalité, aucune session interactive, un secret long renouvelé et jamais de droits d'administration du domaine par facilité. Les comptes génériques sont proscrits, sauf cas justifiés (écran de suivi des urgences, automate, borne d'affichage) avec des droits réduits, et jamais pour pallier l'absence de compte d'un intérimaire.

### Règles d'accès au dossier médical local

#### De l'équipe de soins aux règles techniques

Le droit d'accéder à un dossier découle de la participation à la prise en charge et du besoin d'en connaître, non du statut de professionnel de l'établissement. L'article L1110-4 du Code de la santé publique organise l'échange et le partage entre professionnels ; la loi du 26 janvier 2016 a précisé la notion d'équipe de soins, dont le décret n° 2016-994 du 20 juillet 2016 fixe les modalités. Au sein de l'équipe de soins, les informations sont réputées confiées à l'équipe, mais le patient est informé et peut, dans les conditions prévues par les textes, s'opposer au partage de certaines informations ; le SI doit permettre de matérialiser cette opposition. Techniquement, on combine un accès par défaut aux patients présents ou attendus, une fenêtre temporelle après la sortie pour finaliser courriers et codage, des accès transversaux réservés à des fonctions identifiées et un accès motivé et tracé au-delà. Le tableau suivant en donne une déclinaison type, à adapter avec la commission médicale et le DPO.

| Profil | Périmètre par défaut | Au-delà du périmètre | Mécanisme |
|---|---|---|---|
| Soignant d'unité | Patients présents dans l'unité | Autres patients | Accès motivé |
| Médecin | Patients de ses unités | Séjours d'autres services | Motif tracé, revue |
| Urgentiste | Patients admis aux urgences | Historique complet | Ouvert par la venue |
| Secrétaire médicale | Documents des unités servies | Contenu clinique détaillé | Profil documentaire |
| Médecin DIM | Séjours à analyser et coder | Usage hors finalité | Profil dédié, traces |
| Agent des admissions | Identité et venue | Contenu médical | Aucun accès clinique |

Les accès transversaux (pharmacie, hygiène, équipes mobiles, psychiatrie de liaison, information médicale) sont légitimes mais concentrent la capacité de consultation : ils sont nominatifs, limités à leur finalité et revus plus souvent.

#### Dossiers et situations sensibles

Les patients connus du public, les agents hospitalisés dans leur propre établissement et les patients ayant demandé la non-divulgation de leur présence relèvent d'un accès restreint, avec alerte à chaque ouverture hors équipe de soins. L'accouchement sous le secret, les mineurs qui demandent le secret vis-à-vis de leurs parents pour certains soins et les informations concernant des tiers imposent des masquages ou circuits spécifiques, définis par les professionnels et le DPO. La psychiatrie ajoute ses sujets : soins sans consentement et pièces associées, informations confiées par l'entourage, prises en charge partagées entre unité d'hospitalisation, centre médico-psychologique et équipes mobiles. Le dossier psychiatrique ne doit pas pour autant devenir inaccessible : le psychiatre de liaison aux urgences ou le somaticien qui suit un patient hospitalisé a besoin des informations utiles, et un cloisonnement excessif est aussi un risque pour le patient.

#### Traçabilité et contrôles a posteriori

Des règles d'accès larges ne sont acceptables qu'avec une traçabilité complète et exploitée. Chaque consultation est enregistrée avec l'utilisateur, le patient, la date, le poste, l'action et le motif éventuel. Les contrôles a posteriori combinent un échantillonnage régulier et des contrôles ciblés : dossiers à accès restreint, accès d'agents à des dossiers portant leur nom de famille, accès sans venue récente, volumes inhabituels. Ils permettent aussi de répondre aux patients qui demandent les consultations de leur dossier ; la Cour de justice de l'Union européenne a jugé en 2023 que le droit d'accès couvre les dates et finalités des consultations, sans imposer nécessairement de révéler l'identité des agents. La charte d'usage informe les agents de ces contrôles, ce qui est déjà dissuasif. Collecte, conservation et analyse des traces sont détaillées au {{ch:traces-journalisation}}.

### Informaticiens et prestataires : la confidentialité à l'épreuve

#### Protéger les données des regards techniques

Un administrateur de base de données ou un technicien de l'éditeur peut, par construction, lire tous les dossiers. Le principe à affirmer est que pouvoir technique ne vaut pas droit d'accès. Les personnels techniques sont tenus au secret et à la discrétion professionnelle, dont l'étendue se vérifie avec le service juridique, mais l'essentiel tient à des mesures qui limitent et tracent ce pouvoir. Les comptes informatiques n'ont aucun profil clinique dans le DPI, et l'assistance passe par une prise en main à distance acceptée par l'utilisateur. L'accès aux serveurs et bases de production passe par le bastion, avec enregistrement des sessions et journalisation des requêtes sur les tables sensibles. Les environnements de recette et de formation ne reçoivent pas de copie brute de la production : données fictives ou pseudonymisées, et toute exception validée et protégée comme la production. Les extractions demandées par une direction passent par un circuit identifié, validé par le DIM ou le DPO selon leur nature. Pour les données les plus sensibles, un chiffrement applicatif dont l'exploitation ne détient pas les clés ajoute une protection, au prix d'une réelle complexité. Engagements de confidentialité et charte des administrateurs complètent le dispositif.

#### Externaliser la saisie des comptes rendus médicaux

La tension sur les secrétariats médicaux conduit à externaliser la frappe des comptes rendus dictés, ou à recourir à la reconnaissance vocale, locale ou hébergée. Le fichier audio contient des données de santé nominatives, et le document saisi doit revenir dans le bon dossier. Le prestataire est un sous-traitant au sens de l'article 28 du RGPD : le contrat comporte les clauses obligatoires (instructions, confidentialité, sécurité, sous-traitance ultérieure, assistance, sort des données, audits). S'il stocke fichiers ou documents, la certification HDS se pose et se vérifie au regard du référentiel en vigueur ; si une partie de la frappe a lieu hors de l'Espace économique européen, les règles du RGPD sur les transferts et les exigences de localisation du référentiel HDS publié en 2024 doivent être examinées, et une AIPD est en général justifiée. Chaque opérateur de saisie dispose d'un compte nominatif avec second facteur, limité à la file des dictées qui lui sont confiées, sans consultation libre du DPI. Les documents reviennent par un canal chiffré, sont validés par le praticien avant diffusion, et les fichiers audio sont purgés selon une durée contractuelle. La reconnaissance vocale hébergée pose les mêmes questions, plus celle de la réutilisation des enregistrements pour entraîner des modèles, à exclure par contrat.

> **ATTENTION** — Un compte partagé par toute une société de frappe rend impossible l'imputation d'un accès à une personne. En cas de fuite, l'établissement ne pourra ni identifier le responsable ni démontrer qu'il avait pris les mesures appropriées.

### Conduire le projet : planning, coûts et GHT

#### Planning type

Pour un établissement comme le CHA, un projet complet s'étale sur dix-huit à vingt-quatre mois, avec des résultats visibles dès le premier semestre si l'on commence par ce qui protège le plus.

| Phase | Période indicative | Livrables principaux |
|---|---|---|
| Cadrage, inventaire | M0 à M3 | Bases de comptes, populations, RACI |
| Comptes à privilèges | M2 à M8 | Bastion, MFA, comptes séparés |
| Référentiel d'identité | M3 à M9 | Connecteurs RH, identifiant pivot |
| Provisioning prioritaire | M6 à M12 | Annuaire, messagerie, DPI |
| Session rapide au poste | M6 à M15 | Pilote, généralisation par pôle |
| Rôles et recertification | M9 à M18 | Modèle de rôles, première campagne |
| Extension et GHT | M12 à M24 | Applications secondaires, fédération |

Le pilote de session rapide se conduit dans deux services contrastés, une unité de médecine et les urgences par exemple, avec une mesure du temps d'accès avant et après. Le nettoyage des données sources est presque toujours sous-estimé : comptez plusieurs semaines de travail avec la DRH et les affaires médicales. Évitez de faire coïncider une bascule avec l'arrivée des internes.

#### Aspects financiers

Les cartes CPx relèvent du dispositif national ; les dépenses de l'établissement portent sur les lecteurs, les badges, la plateforme, l'intégration et l'exploitation. Les montants suivants sont des ordres de grandeur indicatifs pour un établissement fictif de 650 lits, à recaler sur devis.

| Poste de coût | Hypothèse | Ordre de grandeur |
|---|---|---|
| Lecteurs de badge ou de carte | 1 200 postes, 40 à 120 € l'unité | 50 à 150 k€ |
| Badges sans contact sécurisés | 3 500 badges, 3 à 8 € l'unité | 10 à 30 k€ |
| Plateforme IAM et intégration | Projet de 12 à 18 mois | 100 à 300 k€ |
| e-SSO et session rapide | Par utilisateur et par an | 20 à 60 € |
| Bastion et coffre de secrets | Mise en place, première année | 40 à 120 k€ |
| Équipe IAM pérenne | 1 à 2 ETP | 60 à 70 k€ par ETP et par an |

Le gain principal est le temps soignant. Si 400 soignants présents chaque jour gagnent cinq minutes grâce à la session rapide, l'établissement récupère environ 33 heures par jour, de l'ordre de sept à huit équivalents temps plein sur l'année. Ce temps ne devient pas une économie budgétaire, mais il se présente utilement aux instances comme du temps rendu aux patients. La consolidation avec les autres projets de sécurité figure au {{ch:aspects-financiers-securite}}.

#### Le cas des GHT

La loi de 2016 fait converger les systèmes d'information des établissements d'un groupement hospitalier de territoire, ce qui place l'IAM parmi les premiers chantiers communs. Trois architectures sont possibles : annuaire et référentiel uniques, annuaires locaux fédérés par un fournisseur d'identité commun, ou domaines distincts reliés par des relations d'approbation. L'option unique simplifie la vie des praticiens à temps partagé et des équipes médicales de territoire, mais concentre le risque : la compromission de l'annuaire commun touche tous les établissements. Dans tous les cas, l'identité est commune mais les habilitations restent propres à chaque établissement et à chaque unité ; appartenir au GHT ne donne aucun droit sur les dossiers d'un autre site. La répartition des responsabilités de traitement entre établissement support et établissements parties se formalise par écrit. Un établissement de santé mentale veille à ce que la convergence du DPI ne rende pas les dossiers psychiatriques visibles par défaut aux professionnels MCO. La stratégie de sécurité du groupement est développée au {{ch:ght}}.

**Scénario fictif.** Dans le GHT fictif des Alizés, un cardiologue partage son temps entre le CHA et un hôpital de proximité. Avant le projet, il possède deux comptes, deux badges et deux instances du DPI, et il lui arrive de prescrire dans le mauvais contexte faute d'avoir vu sur quel site il était connecté. Après la fédération des annuaires, il dispose d'une identité et d'un badge reconnus sur les deux sites ; ses droits sont calculés à partir de ses deux affectations, et le bandeau de l'application affiche en permanence le site et l'unité.

### Mise en pratique : scénario, erreurs et liste de contrôle

#### Un intérimaire de nuit à Mangot-Vulcin

**Scénario fictif — Mangot-Vulcin.** Dans cet exemple imaginé, l'unité d'admission accueille chaque mois plusieurs dizaines de missions d'intérim infirmier, souvent décidées la veille. Avant le projet, elle utilise un compte générique « INTERIM » dont le mot de passe circule sur un papier ; quand un traitement est administré avec ce compte, personne ne peut dire par qui. Le projet crée une source : le bureau des cadres saisit chaque mission (identité, agence, unité, dates), l'accueil vérifie une pièce d'identité à la première mission, et le référentiel crée un compte nominatif doté du rôle « infirmier intérimaire », limité à l'unité et valable jusqu'à la fin de mission. L'accueil, ouvert la nuit, remet un badge temporaire, et le cadre de garde peut prolonger une mission de quarante-huit heures. Six mois plus tard, le compte générique est supprimé, les intérimaires réguliers retrouvent leur compte d'une mission à l'autre et la revue mensuelle ne trouve plus de compte actif au-delà de sa date de fin. Le coût principal n'a pas été technique : il a fallu convaincre l'encadrement que trois minutes de saisie par mission valaient la traçabilité gagnée.

#### Erreurs fréquentes

- **Outil avant processus** — Acheter une plateforme avant d'avoir défini qui déclare arrivées, départs et mobilités, et dans quel délai, revient à automatiser le désordre.
- **Sources non nettoyées** — Des affectations fausses produisent des droits faux à grande échelle ; le nettoyage précède les connecteurs.
- **Explosion des rôles** — Un rôle par cas particulier aboutit à des centaines de rôles ingérables ; préférez un socle de rôles et des droits sur demande.
- **Recertification de façade** — Des listes illisibles produisent des validations sans examen ; ne présentez que les écarts.
- **Comptes génériques tolérés** — Le compte partagé « provisoire » des intérimaires ou des étudiants devient permanent et rend toute imputation impossible.
- **Privilèges oubliés** — Se concentrer sur les soignants en négligeant administrateurs fonctionnels du DPI, comptes de service et accès des éditeurs.
- **Friction ignorée** — Une authentification lente au poste de soins provoque le partage de sessions que l'on voulait éviter.

#### Liste de contrôle

- [ ] Chaque population (agents, praticiens, internes, intérimaires, étudiants, prestataires) a une source faisant autorité et un responsable.
- [ ] Chaque personne a un identifiant pivot stable, jamais réattribué.
- [ ] Les départs désactivent les comptes sous 24 heures, sans attendre la paie ; les mobilités font expirer les anciens droits.
- [ ] Les comptes à privilèges sont inventoriés, séparés des comptes bureautiques et protégés par un facteur résistant à l'hameçonnage.
- [ ] Les comptes d'urgence technique sont conservés sous scellés et testés au moins deux fois par an.
- [ ] Le bris de glace clinique exige un motif, est tracé et revu a posteriori.
- [ ] Les règles d'accès au dossier, y compris pour les dossiers sensibles, sont validées par la commission médicale et le DPO.
- [ ] Les environnements de recette ne contiennent pas de données de production non protégées.
- [ ] Les contrats de saisie externalisée reprennent l'article 28 du RGPD et imposent des comptes nominatifs.
- [ ] Les certificats sont inventoriés et leur expiration est supervisée.
- [ ] Une revue technique mensuelle détecte comptes orphelins, dormants et non recertifiés.

### En résumé

- L'IAM transforme des décisions RH et médicales en effets techniques ; l'outil vient après la définition des responsabilités et le nettoyage des sources.
- Cartes CPx et e-CPS, adossées à l'IGC Santé et à Pro Santé Connect, coexistent avec les moyens internes, que le référentiel d'identification électronique admet sous la responsabilité de l'établissement.
- Chaque population a une source faisant autorité et chaque personne un identifiant pivot stable ; intérimaires et prestataires exigent souvent une source dédiée.
- Les habilitations reposent sur quelques dizaines de rôles métier, une matrice de séparation des tâches et une recertification qui ne présente que les écarts.
- La session rapide au poste partagé conditionne l'adhésion des soignants ; la MFA protège d'abord les privilèges et les accès extérieurs.
- Bris de glace clinique et comptes d'urgence technique sont deux dispositifs distincts : l'un tracé et revu, l'autre scellé et testé.
- L'accès au dossier découle de la participation à la prise en charge et n'est acceptable qu'avec une traçabilité exploitée.
- Le pouvoir technique des informaticiens et des prestataires de saisie ne vaut pas droit d'accès : bastion, recette protégée, comptes nominatifs et clauses contractuelles le rappellent.
- Dans un GHT, l'identité devient commune mais les habilitations restent locales.
