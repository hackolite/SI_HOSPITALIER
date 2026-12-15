## Mots de passe et authentification

Avant de lire un dossier, de prescrire ou de valider un résultat, le professionnel doit prouver qui il est. Cette preuve conditionne l'imputabilité des actes et la valeur des traces ; elle est aussi le point d'entrée favori des attaquants, qui préfèrent se connecter plutôt que forcer une porte. Ce chapitre explique comment protéger les comptes et dimensionner le service d'authentification, puis présente les recommandations de la CNIL et de l'ANSSI, l'authentification forte propre au secteur (cartes CPx, e-CPS, Pro Santé Connect, FIDO2), le poste de soins partagé et les comptes qui n'appartiennent à personne. Les primitives employées sont présentées au {{ch:cryptographie}}, la gestion des identités et des habilitations au {{ch:iam}}.

### Le mot de passe, dernier rempart fragile

On s'authentifie avec ce que l'on sait (mot de passe, code), ce que l'on possède (carte, téléphone, clé de sécurité) ou ce que l'on est (empreinte, visage). Le mot de passe, simple facteur de connaissance, cumule les faiblesses : il se devine, se vole, se partage et se réutilise. Beaucoup d'utilisateurs emploient le même secret partout, si bien que la fuite d'un site de loisirs ouvre la messagerie professionnelle ; une fausse page de connexion, envoyée depuis la boîte d'un partenaire compromis, récolte des identifiants valides.

Au poste de soins, la contrainte est d'abord temporelle. Prenons un ordre de grandeur fictif : une infirmière qui ouvre soixante-dix sessions par vacation et perd quarante secondes à chacune y consacre près de quarante-sept minutes. Le contournement devient rationnel : post-it sous le clavier, session laissée ouverte toute la nuit, compte générique dont le mot de passe est inscrit au tableau blanc. Ce n'est pas de la négligence, mais un conflit entre sécurité et soins que la sécurité perd toujours. Une politique d'authentification hospitalière se juge donc à deux critères : résister aux attaques réelles et ne pas faire perdre de temps aux soignants.

### Assurer la continuité sans partager de secret

Dans une unité de soins, l'identification doit rester praticable à trois moments différents : la prise de poste, les changements répétés de professionnel sur un même terminal et le recours exceptionnel à l'assistance. Un excellent résultat au premier peut masquer une impasse au deuxième. Pour comprendre le problème, on observe les changements de poste sans recueillir de secrets, en chronométrant le temps nécessaire pour retrouver son espace de travail et vérifier son nom à l'écran. On relève aussi les situations où le soignant renonce au terminal et demande à un collègue de réaliser l'opération à sa place.

La réutilisation, l'hameçonnage, la divulgation accidentelle et le partage informel ont des causes différentes. Une campagne d'information ne corrige pas une organisation où la seule personne habilitée quitte l'unité avant la relève. Il faut traiter le risque à la fois par le choix d'un moyen d'authentification, la disponibilité d'un équipement compatible, la préparation des affectations et la qualité du service d'assistance.

| Situation observée | Protection recherchée | Critère de recette |
|---|---|---|
| Remplacement décidé la veille | Accès au nom du remplaçant, limité à la mission | Première prise de poste autonome |
| Lecteur indisponible | Équipement de réserve et procédure locale validée | La relève se fait sous le bon nom |
| Téléphone personnel indisponible | Alternative institutionnelle adaptée au rôle | Pas de dépendance à un équipement privé |
| Changement d'unité | Droits adaptés à la nouvelle affectation | Anciennes fonctions retirées à l'échéance |
| Suspicion de divulgation | Alerte et accompagnement par l'assistance | Incident tracé sans copie du secret |

**Scénario fictif.** Au centre hospitalier des Alizés, la relève commence à sept heures. Une équipe de six personnes dispose de trois postes. Les arrivées simultanées et les transmissions qui se prolongent rendent le temps d'attente très variable. En observation, cinq personnes retrouvent leur dossier de travail en moins de trente secondes, mais une remplaçante attend quatorze minutes : le dossier d'affectation n'a pas encore été traité. La médiane satisfait la cible alors qu'une professionnelle ne peut pas prendre son service normalement. La priorité du projet change : traiter les arrivées tardives, y compris le week-end, avant de chercher à gagner quelques secondes sur l'ouverture de l'application.

#### Perte d'un moyen d'authentification

Le service d'assistance recueille la déclaration par le canal prévu et fait vérifier l'identité selon la procédure de l'établissement. Il ne demande jamais de communiquer un mot de passe, un code porteur ou un code à usage unique. Les décisions de suspension et de remplacement, leurs heures et le nom du responsable figurent dans le dossier de suivi. Si la personne travaille dans une unité isolée, il faut organiser le relais de sa mission pendant ce délai. L'urgence de soins et le remplacement d'un moyen d'authentification sont deux processus distincts : une autorisation exceptionnelle d'accès à un dossier suppose encore de savoir à qui on l'accorde.

À la clôture, l'agent confirme qu'il a retrouvé son usage normal. Le support vérifie la fin du dispositif transitoire, documente la durée de l'indisponibilité et transmet au gestionnaire de parc les défaillances matérielles récurrentes. Le comité reçoit une statistique agrégée par cause et par plage horaire, non une liste nominative des personnes qui ont demandé de l'aide.

### Stocker les mots de passe : sel, lenteur et mémoire

Un service qui doit gérer des mots de passe locaux ne conserve ni le texte choisi, ni une version que l'opérateur pourrait déchiffrer. Il s'appuie sur une bibliothèque maintenue qui fournit une fonction de dérivation dédiée, telle qu'Argon2id ou scrypt. Une empreinte de fichier ordinaire ne convient pas : les exigences de performance sont différentes. Pour les fichiers on cherche souvent à vérifier rapidement un volume important. Pour un mot de passe, on accepte un coût de calcul et de mémoire mesuré afin de mieux protéger l'ensemble des utilisateurs en cas de divulgation de la base.

Le sel est une valeur aléatoire propre à chaque enregistrement. Il n'a pas à rester secret et accompagne le résultat de la dérivation. Il évite notamment que deux enregistrements identiques révèlent le choix d'un même mot de passe. La version du format, le nom de l'algorithme et les paramètres employés doivent également être conservés. Sans ces métadonnées, comment faire évoluer le service après cinq années d'exploitation, lorsque les réglages recommandés auront changé ?

Lors d'un achat, demander la documentation du format et de sa politique d'évolution plutôt qu'un export de la base. L'éditeur doit pouvoir expliquer comment il accompagne un changement de bibliothèque, retire progressivement un ancien format et protège les sauvegardes. La procédure de restauration est particulièrement importante : restaurer une version ancienne de l'annuaire ne doit pas annuler les décisions de retrait intervenues depuis cette version. Prévoir une réconciliation des affectations et des décisions de sécurité avec les sources d'autorité avant la reprise complète (voir {{ch:sauvegarde-restauration}}).

#### Dimensionner l'accueil du matin

Un projet doit intégrer la capacité de la plateforme. Le calcul qui suit porte sur un service fictif de vérification locale. Il estime une enveloppe mémoire pour un volume d'arrivées donné. Il ne manipule aucun identifiant et ne constitue pas une recommandation de paramètres cryptographiques.

```python
from math import ceil


def enveloppe_mio(debit: float, duree_ms: int, memoire_mio: int) -> int:
    if debit < 0 or duree_ms <= 0 or memoire_mio <= 0:
        raise ValueError("Débit positif ou nul et mesures strictement positives")
    simultanees = ceil(debit * duree_ms / 1_000)
    return simultanees * memoire_mio


for par_seconde in (12, 30, 60):
    print(par_seconde, enveloppe_mio(par_seconde, 200, 64))
```

À douze arrivées par seconde et pour 200 millisecondes de traitement moyen, la charge moyenne représente 2,4 traitements simultanés. En arrondissant au supérieur, l'enveloppe est de 192 Mio. Elle passe à 384 puis 768 Mio dans les deux autres hypothèses. Cette approximation en régime stable ne borne pas le pic : une arrivée groupée, la mise en file d'attente, les autres processus et la perte d'une instance peuvent modifier radicalement le résultat. On la confronte à des essais de charge sur plateforme dédiée, avec des comptes synthétiques et des objectifs de temps de réponse établis avec les utilisateurs. Réduire arbitrairement le niveau de protection pour faire disparaître une attente serait confondre le problème de capacité et celui de sécurité.

### Comprendre l'entropie sans noter les utilisateurs

Supposons que chaque caractère soit tiré indépendamment et uniformément parmi $N$ possibilités. Pour $L$ positions, l'entropie de ce modèle est $H = L \log_2 N$ bits. Le choix d'un symbole parmi deux possibilités équiprobables apporte un bit ; parmi seize, quatre bits. Un tirage uniforme de six mots indépendants dans une liste de 2 048 mots apporte 66 bits dans ce modèle. Le même calcul ne vaut pas pour six mots consécutifs d'une phrase connue, même si la liste de départ contient chacun des mots.

Le chiffrement et la longueur du champ d'affichage ne changent rien à la manière dont le choix a été effectué. Un utilisateur qui improvise sa phrase de passe n'est pas un générateur uniforme. Une politique de composition décrit ce que le service accepte ; elle ne révèle pas la distribution des choix réellement faits. Il serait donc erroné de promettre une entropie individuelle à partir du seul respect d'un formulaire, et encore plus de demander aux soignants de communiquer leur secret pour en calculer la qualité.

Pour la direction, les indicateurs utiles sont la proportion des usages couverts par un second facteur adapté, le délai de remplacement d'une carte et le nombre de postes qui restent sans solution nominative. Pour les équipes, les décisions importantes sont le choix d'un gestionnaire approuvé, l'accessibilité du support et la possibilité d'utiliser un moyen distinct pour chaque contexte. L'entropie renseigne sur une hypothèse de conception ; elle ne dispense d'aucun de ces travaux.

### Ce que recommandent la CNIL et l'ANSSI

La délibération de la CNIL n° 2022-100 du 21 juillet 2022 raisonne en entropie selon le contexte (seuils et exemples à vérifier dans le texte en vigueur) : environ 80 bits lorsque le mot de passe est le seul facteur, par exemple 12 caractères mêlant majuscules, minuscules, chiffres et caractères spéciaux ; environ 50 bits lorsque des mesures complémentaires, comme une temporisation, limitent les essais ; environ 13 bits, un code PIN à quatre chiffres, lorsque le secret débloque un dispositif détenu par la personne, carte à puce par exemple. Elle demande un stockage par fonction non réversible avec sel ou clé, l'information des personnes en cas de compromission et, pour les comptes ordinaires, un renouvellement sur soupçon plutôt qu'à échéance arbitraire.

L'ANSSI, dans ses recommandations sur l'authentification multifacteur et les mots de passe (2021), privilégie la MFA, déconseille les longueurs maximales trop courtes et l'expiration systématique des mots de passe des utilisateurs, encourage les gestionnaires de mots de passe et propose un barème qualifiant de très faible un mot de passe sous 64 bits et de fort au-delà d'une centaine (barème à vérifier dans la version en vigueur). Le NIST, dans sa publication SP 800-63B, a lui aussi renoncé aux règles de composition et au renouvellement périodique.

| Pratique ancienne | Recommandation actuelle |
|---|---|
| Changement imposé tous les 90 jours | Changement sur soupçon de compromission |
| Règles de composition complexes | Longueur, phrases de passe, refus des secrets compromis |
| Longueur maximale de 8 ou 12 caractères | Longueur maximale généreuse, collage autorisé |
| Questions « secrètes » | Réinitialisation avec vérification d'identité |
| Blocage définitif après trois échecs | Temporisation croissante et détection |
| Mot de passe seul pour l'accès distant | MFA systématique, résistante au hameçonnage |

> **NOTE** — Le renouvellement périodique produit des suites prévisibles et des post-it. Supprimez-le pour les utilisateurs dès que la MFA, la détection et le contrôle des mots de passe compromis sont en place, et documentez ce choix dans la politique de sécurité : un auditeur qui s'appuie sur une ancienne grille vous le demandera.

Le secteur de la santé ajoute ses exigences. Le décret n° 2007-960 du 15 mai 2007 relatif à la confidentialité des informations médicales prévoit l'usage de la carte de professionnel de santé ou d'un dispositif équivalent agréé pour accéder aux données de santé, et la PGSSI-S comporte un référentiel d'identification électronique qui fixe les niveaux de garantie attendus et leur calendrier de mise en conformité (échéances à vérifier dans la version en vigueur). Leur portée est analysée au {{ch:cadre-juridique}} : un mot de passe seul ne suffit plus pour accéder au dossier patient.

### L'authentification forte en santé

La carte CPx (CPS pour les professionnels de santé, CPE pour les personnels d'établissement, CPF pour les étudiants) combine possession et connaissance : la clé privée reste dans la puce, le code porteur est vérifié localement et la carte se bloque après quelques erreurs. Sa limite est logistique : lecteurs, intergiciel, cartes oubliées, intérimaires sans carte. La e-CPS, application mobile délivrée par l'ANS, en est le pendant dématérialisé ; Pro Santé Connect, fournisseur d'identité national fondé sur OpenID Connect, permet aux services numériques de santé d'accepter la carte CPx ou la e-CPS sans gérer eux-mêmes de mots de passe.

FIDO2 réunit le protocole WebAuthn du W3C et le protocole CTAP de l'alliance FIDO. L'authentificateur (clé de sécurité, puce du poste, téléphone) crée une paire de clés propre à chaque site et signe un défi ; la clé privée ne quitte pas l'appareil et le navigateur lie la signature au nom de domaine réellement visité. Une fausse page n'obtient rien d'utilisable : comme l'authentification par carte et certificat client, FIDO2 résiste par construction au hameçonnage par relais. Les clés d'accès (*passkeys*) étendent ce modèle au grand public ; synchronisées entre appareils, elles valent ce que vaut le compte qui les synchronise, et une clé matérielle convient mieux aux administrateurs.

| Moyen | Facteurs | Résistance au hameçonnage | Usage type |
|---|---|---|---|
| Mot de passe seul | Connaissance | Nulle | À proscrire pour les données de santé |
| Code par SMS | Possession de la ligne | Faible | Dépannage, en dernier recours |
| Code TOTP | Possession du secret | Faible | Accès distant en transition |
| Notification avec saisie d'un nombre | Possession du téléphone | Moyenne | Messagerie, VPN |
| Carte CPx et code porteur | Possession et connaissance | Élevée | DPI, signature, services nationaux |
| e-CPS par Pro Santé Connect | Téléphone et code | Moyenne, selon le parcours | Téléservices nationaux |
| Clé FIDO2 ou clé d'accès | Appareil et code ou biométrie | Élevée | Administrateurs, accès distant |

Un code à usage unique fondé sur le temps (TOTP) dépend de l'horloge et d'un moyen préalablement enrôlé. Il ne garantit pas, à lui seul, que l'utilisateur dialogue avec le bon service. Pour les usages sensibles, privilégier un mécanisme résistant au hameçonnage et prévoir dès l'achat la récupération accompagnée, le renouvellement et la perte de l'équipement. Une démonstration de connexion réussie ne dit rien du délai pendant lequel un professionnel restera sans solution si son équipement devient inutilisable un dimanche.

### Le poste partagé : SSO, badges et verrouillage

Au poste de soins, il faut concilier sessions nominatives et rapidité. L'authentification unique (SSO) ouvre toutes les applications après une seule authentification, par fédération d'identité ou, pour les logiciels anciens, par injection des identifiants dans les fenêtres de connexion. Le badge sans contact de l'établissement, ou la carte CPx, ouvre la session : code personnel à la première présentation de la vacation, badge seul ensuite pendant une durée bornée. Le changement rapide d'utilisateur fait passer d'un soignant à l'autre en quelques secondes sans fermer les applications du précédent ; la session itinérante, servie par des bureaux virtuels, suit l'agent de poste en poste. Le verrouillage, enfin, se déclenche au retrait de la carte ou après une inactivité dont la durée dépend de la zone : courte à l'accueil, plus longue au bloc opératoire, où le dossier d'anesthésie doit rester affiché.

L'accès en urgence (« bris de glace ») permet d'ouvrir un dossier hors de l'équipe de soins habituelle, à condition d'en justifier le motif ; il ne se conçoit qu'avec une revue a posteriori des accès, organisée au {{ch:traces-journalisation}}. Les gestes attendus des agents (verrouiller en quittant, ne jamais prêter sa carte) figurent dans l'{{ch:affiche-bonnes-pratiques}}.

**Scénario fictif — Mangot-Vulcin.** Dans trois unités d'hospitalisation de Mangot-Vulcin, l'audit interne relève que les infirmiers ouvrent le DPI avec un compte générique par unité, dont le mot de passe, inchangé depuis deux ans, figure sur une étiquette collée au poste de la salle de soins. Les traces ne permettent pas de savoir qui a consulté le dossier d'un patient hospitalisé sans consentement dont un proche a contesté la prise en charge. Le projet supprime les comptes génériques, équipe les postes partagés de lecteurs de badges, exige un code personnel une fois par vacation puis le badge seul pendant douze heures, et active le changement rapide d'utilisateur. Le verrouillage passe à deux minutes dans les salles de soins, où des patients peuvent entrer, et les écrans sont tournés hors de leur vue. Après un trimestre de pilote, le temps d'accès au dossier, chronométré par les cadres, tombe d'une quarantaine de secondes à moins de dix, et plus aucune session ne reste ouverte la nuit. Les équipes des centres médico-psychologiques, éloignés du site principal, reçoivent des clés FIDO2 pour l'accès distant.

### Comptes génériques, de service et à privilèges

Tout compte que personne ne possède en propre est un risque : il échappe à l'imputabilité, à la désactivation au départ des agents et souvent à la MFA.

| Type de compte | Risque typique | Parade |
|---|---|---|
| Générique de service de soins | Aucune imputabilité, mot de passe partagé | Comptes nominatifs, badge et changement rapide |
| Compte de service applicatif | Mot de passe figé dans des fichiers, droits excessifs | Comptes gérés par l'annuaire, coffre, mTLS |
| Administrateur local des postes | Même mot de passe sur tout le parc | Mot de passe unique géré (LAPS) |
| Administrateur de domaine | Vol d'empreinte, propagation | Comptes dédiés, poste d'administration, MFA |
| Télémaintenance d'un fournisseur | Accès permanent et invisible | Ouverture à la demande, bastion, traces |
| Équipement biomédical | Mot de passe par défaut | Changement à l'installation, inventaire |

Les comptes de service se recensent avec leur propriétaire et leur usage ; l'annuaire sait gérer des comptes de service dont il renouvelle lui-même le mot de passe, et un coffre-fort de secrets remplace les mots de passe inscrits dans les scripts. Les comptes à privilèges relèvent d'un modèle d'administration en tiers, d'un bastion et d'une MFA résistante au hameçonnage, détaillés au {{ch:iam}}.

> **ATTENTION** — La réinitialisation par le support est souvent la porte la plus faible : un appel convaincant, voire une voix imitée par intelligence artificielle, suffit à obtenir un nouveau mot de passe ou l'enrôlement d'un nouveau téléphone. Exigez une vérification hors bande (rappel au numéro de l'annuaire, validation par le cadre, remise en main propre) et renforcez-la pour les comptes à privilèges.

### Prospectives

Le « sans mot de passe » progresse avec les clés d'accès et l'authentification intégrée au système, à condition de soigner le parcours de secours : un appareil perdu ne doit pas ramener au mot de passe seul. Le règlement (UE) 2024/1183, qui révise eIDAS, crée le portefeuille européen d'identité numérique ; son articulation avec les identités professionnelles de santé reste à construire (calendrier à suivre). L'authentification adaptative module les exigences selon le contexte (poste, lieu, heure, sensibilité de l'action) : moins de sollicitations au poste de soins, davantage pour les accès inhabituels. L'intelligence artificielle générative rend le hameçonnage plus crédible et l'usurpation vocale accessible, ce qui renforce l'intérêt des facteurs liés à l'origine. La biométrie porte sur des données sensibles au sens du RGPD ; la CNIL a encadré son usage sur les lieux de travail par un règlement type en 2019 et privilégie les gabarits conservés sous le contrôle de la personne, comme un capteur qui ne fait que déverrouiller une clé locale. Enfin, les authentificateurs devront migrer vers des signatures post-quantiques, ce qui suppose des équipements capables de mise à jour.

### Erreurs fréquentes et liste de contrôle

- **Stockage faible** — Empreintes MD5 ou SHA-1 sans sel, voire mots de passe réversibles dans une application métier.
- **MFA partielle** — Accès distants protégés, mais messagerie web, portail fournisseur ou console d'administration oubliés.
- **Complexité sans longueur** — Règles de composition qui produisent des mots de passe prévisibles et des post-it.
- **Comptes génériques tolérés** — Commodité immédiate payée en imputabilité perdue lors du premier litige.
- **Support crédule** — Réinitialisation accordée sur simple appel, sans vérification hors bande.
- **Secrets dans les scripts** — Mots de passe de comptes de service en clair dans des fichiers de configuration ou des tâches planifiées.

La liste suivante sert de base à une revue annuelle.

- [ ] Inventaire des modes d'authentification de chaque application et de leur stockage des secrets.
- [ ] MFA sur tous les accès exposés à Internet et sur tous les comptes à privilèges.
- [ ] Longueur minimale conforme à la délibération de la CNIL et refus des mots de passe compromis.
- [ ] Renouvellement périodique supprimé pour les utilisateurs et choix documenté.
- [ ] Postes partagés équipés de badges, avec changement rapide d'utilisateur et verrouillage par zone.
- [ ] Comptes génériques supprimés ou justifiés, comptes de service recensés avec un propriétaire.
- [ ] Procédure de réinitialisation avec vérification hors bande, testée par un exercice.
- [ ] Clés FIDO2 ou cartes pour les administrateurs, et comptes de bris de glace sous scellé.

### En résumé

- La réutilisation et l'hameçonnage justifient de ne pas faire reposer la sécurité sur le seul mot de passe.
- La robustesse dépend autant du stockage que du choix de l'utilisateur : sel, fonction lente et coûteuse en mémoire (Argon2id, scrypt).
- L'entropie $H = L \log_2 N$ ne vaut que pour des secrets tirés au hasard ; longueur et phrases de passe battent la complexité.
- La CNIL et l'ANSSI raisonnent en entropie et en contexte, recommandent la MFA et abandonnent le renouvellement arbitraire.
- Cartes CPx, e-CPS et Pro Santé Connect forment le socle sectoriel ; FIDO2 et les cartes à certificat résistent par construction au hameçonnage par relais.
- Au poste partagé, badge, SSO, changement rapide d'utilisateur et verrouillage par zone rendent les sessions nominatives tenables.
- Comptes génériques, de service et à privilèges doivent avoir un propriétaire, un coffre et une MFA adaptée.
- Le support et les parcours de secours sont des cibles à part entière : leur vérification compte autant que la méthode principale.
