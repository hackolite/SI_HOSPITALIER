## Les aspects financiers de la sécurité

Un programme de sécurité que personne ne sait chiffrer n'est pas un programme : c'est une liste de souhaits que le premier arbitrage budgétaire renverra à l'année suivante. Ce chapitre propose une méthode pour estimer le coût de la sécurité d'un établissement de santé sur cinq ans, en distinguant investissement, fonctionnement et ressources humaines, puis l'applique projet par projet au Centre hospitalier des Alizés (CHA), établissement fictif de 650 lits. Il consolide ces estimations avec un court programme Python, les compare au coût d'une crise, examine ce que l'assurance cyber transfère réellement et propose une manière de présenter l'arbitrage à une direction. Les principes du coût complet posés au {{ch:financement-cout-complet}} sont supposés connus : l'enjeu est de les appliquer à un domaine dont le bénéfice principal est, par construction, un événement qui n'arrive pas.

### Pourquoi le chiffrage de la sécurité reste fragile

Le budget d'un établissement public de santé ne comporte aucune ligne « sécurité ». Les dépenses correspondantes se dispersent entre charges de personnel, charges à caractère hôtelier et général, où figurent abonnements, maintenance et prestations, et amortissements. Elles se dispersent aussi entre directions : la seconde salle informatique relève des travaux, le remplacement du poste qui pilote un automate de laboratoire du biomédical, la formation des soignants aux procédures dégradées de la direction des soins. Chaque établissement fait ses propres choix d'imputation, si bien que deux hôpitaux consentant le même effort peuvent afficher des ratios du simple au triple. Toute comparaison de « part du budget SI consacrée à la sécurité » suppose d'abord d'aligner les périmètres.

Le bénéfice, ensuite, est invisible. Une sauvegarde hors ligne jamais sollicitée, une segmentation qui a contenu une infection passée inaperçue, un compte d'administration dont l'authentification forte a découragé un attaquant : aucun de ces succès n'apparaît dans un tableau de bord. Les pertes évitées ne s'observent pas, les probabilités d'attaque sont mal connues et la distribution des pertes est très asymétrique. Les montants publiés sur les crises des hôpitaux français depuis 2021 proviennent de méthodes hétérogènes et se prêtent mal à l'extrapolation.

Les prix, enfin, sont volatils. Une part croissante des solutions est vendue par abonnement, par utilisateur, par poste ou par volume, avec révision annuelle ; le logiciel en service transforme des investissements en charges récurrentes. Les prix obtenus par une centrale d'achat diffèrent sensiblement des prix catalogue. En territoire insulaire s'ajoutent le transport, la fiscalité à l'importation (octroi de mer), le stock de pièces et les déplacements d'intervenants. Reste le temps interne, le plus sous-estimé : déployer une authentification forte mobilise techniciens, référents, cadres de santé et ressources humaines ; un exercice de crise immobilise trente personnes une journée. Ce temps n'est pas facturé, donc pas compté, et c'est lui qui fait échouer les projets bien financés.

| Source d'incertitude | Effet sur l'estimation | Parade |
|---|---|---|
| Imputation entre directions | Ratio faussé | Règle d'imputation écrite et stable |
| Bénéfice non observable | Justification jugée fragile | Scénarios et obligations |
| Abonnements indexés | Dérive du récurrent | Clauses de révision, horizon cinq ans |
| Prix d'achat public | Écart catalogue / marché | Recaler sur devis ou marché existant |
| Surcoûts insulaires | Sous-estimation de 10 à 30 % | Ligne logistique explicite |
| Temps interne | Projet sous-doté | Valoriser les ETP mobilisés |

### Une méthode : quatre colonnes et cinq ans

Un chiffrage de sécurité n'est utile que s'il suit une grille unique, appliquée à tous les projets, de sorte que les montants soient comparables et puissent être consolidés.

#### Investissement, fonctionnement, ressources humaines

La méthode range chaque dépense dans l'une de trois colonnes, puis la projette sur cinq ans, qui forment la quatrième dimension. L'investissement regroupe matériels, licences perpétuelles, prestations de mise en œuvre immobilisables et travaux ; il pèse sur le compte de résultat par les dotations aux amortissements. Le fonctionnement regroupe abonnements, maintenance, services managés, audits, certifications et assurance. Les ressources humaines comptent les équivalents temps plein (ETP) internes, valorisés à leur coût chargé, en distinguant créations de poste et redéploiements : seules les premières alourdissent la masse salariale, mais les secondes ont un coût d'opportunité, puisque le technicien affecté aux identités ne fait plus autre chose.

Le coût complet sur cinq ans s'écrit C₅ = I + somme, pour les années a = 1 à 5, de (Fₐ + c × Eₐ), où I est l'investissement, Fₐ le fonctionnement de l'année a, Eₐ les ETP mobilisés et c leur coût chargé annuel. La formule est triviale ; la discipline consiste à remplir chaque terme pour chaque projet.

#### Horizon, fourchettes et surcoût imputable

Cinq ans couvrent le déploiement, le régime de croisière et souvent un premier renouvellement : un pare-feu vit de cinq à sept ans, une baie de sauvegarde environ cinq ans, un abonnement de détection se renégocie tous les trois ou quatre ans. Chaque estimation est donnée en valeurs basse, centrale et haute, hypothèses écrites. Il faut enfin séparer le coût complet d'un projet du surcoût imputable à la sécurité : la rénovation des commutateurs est d'abord de l'infrastructure, seule la part liée au contrôle d'accès et à la segmentation relève du budget sécurité.

> **ATTENTION** — Les financements nationaux de la sécurité sont le plus souvent ponctuels et conditionnés, alors que la plupart des coûts qu'ils déclenchent sont récurrents. Un EDR acheté sur subvention la première année devient une charge d'exploitation la deuxième. Inscrivez dès l'origine le fonctionnement induit dans les prévisions pluriannuelles, faute de quoi la fin de la subvention produira une « falaise » budgétaire et l'abandon silencieux de l'outil.

#### Le cas de référence

**Scénario fictif.** Le CHA compte 650 lits et places de médecine, chirurgie et obstétrique, environ 2 800 agents dont 350 médecins, 2 400 postes de travail, 500 terminaux mobiles et quelque 300 serveurs virtuels répartis entre deux salles du même site. Son budget d'exploitation est de l'ordre de 300 M€ et son budget SI, personnel de la DSI compris, d'environ 2 % de ce montant, soit 6 M€ pour une trentaine d'ETP. Avant le programme, la sécurité y pèse environ 4 % du budget SI : un antivirus classique, la maintenance de deux pare-feux, un tiers de temps de RSSI partagé avec le groupement. Toutes les valeurs qui suivent sont des ordres de grandeur pédagogiques, à recaler sur devis.

### Projet par projet : ce qui coûte réellement

Le tableau suivant donne, pour le CHA, des fourchettes indicatives en surcoût imputable à la sécurité ; les sous-sections expliquent ce qui fait varier chaque ligne. L'ordre de lancement suit la logique de socle puis de projets structurants exposée au {{ch:strategie-securite}}.

| Projet | Invest. (k€) | Fonct. (k€/an) | ETP | Lancement |
|---|---|---|---|---|
| SMSI, sensibilisation | 30 à 80 | 25 à 70 | 0,6 à 1 | An 1 |
| PCA-PRA | 200 à 800 | 30 à 80 | 0,2 à 0,4 | An 3 |
| IAM, SSO, MFA | 150 à 400 | 40 à 90 | 0,5 à 1 | An 2 |
| Sauvegarde | 120 à 300 | 25 à 60 | 0,2 à 0,4 | An 1 |
| Bloc d'accès | 100 à 250 | 30 à 70 | 0,2 à 0,4 | An 2 |
| Parc | 40 à 120 | 15 à 40 | 0,3 à 0,6 | An 1 |
| Traces, SIEM | 40 à 150 | 20 à 60 | 0,2 à 0,5 | An 2 |
| Hébergement HDS | 30 à 100 | 20 à 80 | 0,1 à 0,3 | An 3 |
| Audits | 0 | 30 à 80 | 0,1 à 0,2 | An 1 |
| Archivage | 50 à 150 | 10 à 30 | 0,1 à 0,3 | An 4 |
| Antivirus, EDR | 10 à 40 | 90 à 200 | 0,2 à 0,4 | An 1 |
| Réseau | 100 à 300 | 15 à 40 | 0,2 à 0,4 | An 2 |
| Chiffrement | 20 à 60 | 5 à 15 | 0,1 | An 2 |
| Conformité | 10 à 30 | 10 à 25 | 0,2 à 0,5 | An 1 |
| Cloud | 10 à 50 | 10 à 40 | 0,1 à 0,2 | An 3 |

#### SMSI, gouvernance et sensibilisation

Le système de management coûte surtout du temps : celui du RSSI, du comité de sécurité et des propriétaires de risques. Un tableur maîtrisé suffit au départ pour le registre des risques ; un outil de gouvernance se loue de 10 à 30 k€ par an. La première appréciation des risques et la politique de sécurité justifient quelques dizaines de jours de conseil. La sensibilisation ajoute une plateforme d'apprentissage et de simulation d'hameçonnage, de 5 à 15 k€ par an, et des exercices de crise animés, de 10 à 30 k€ chacun, dont le vrai coût reste la journée des participants. Une certification ISO 27001 ajouterait les audits de l'organisme certificateur et au moins un an de préparation.

#### PCA-PRA

C'est la ligne la plus lourde et la plus variable, car elle dépend de l'existant. Si une seconde salle existe, le surcoût porte sur la réplication du stockage, les licences de bascule, les liaisons entre salles par des chemins distincts, l'énergie secourue et la climatisation redondée. S'il faut construire la salle, les travaux, de 0,5 à 1,5 M€ selon le génie civil, sortent du tableau et rejoignent le plan d'investissement. Le fonctionnement couvre maintenance, liaisons et exercices de bascule. Le mode dégradé papier coûte peu en euros et beaucoup en temps de cadres. Le {{ch:pca-pra}} détaille les choix d'architecture qui déterminent ces montants.

#### Identités et accès

Un projet d'identités et d'accès combine un référentiel alimenté par les ressources humaines et les affaires médicales, une authentification unique, une authentification multifacteur pour les accès sensibles et des lecteurs de cartes ou de badges aux postes partagés. Les licences se comptent par identité gérée, externes compris, et les lecteurs à quelques dizaines d'euros pièce. Le poste le plus lourd n'est pourtant pas technique : modéliser les profils métiers, nettoyer des milliers de comptes et raccorder les applications demande près d'un ETP pendant deux ans. Le retour est réel mais diffus : moins d'appels pour mots de passe perdus, ouverture de session plus rapide, donc du temps soignant rendu.

#### Sauvegarde et restauration

Le surcoût de sécurité porte sur l'immuabilité, la copie hors ligne et la capacité de restauration massive : stockage immuable pour quelques centaines de téraoctets, copie déconnectée sur bandes ou stockage isolé, licences. Le coût croît avec le volume protégé, que l'imagerie fait augmenter chaque année, et le fonctionnement inclut des tests de restauration consommateurs de temps. C'est sans doute le meilleur rapport entre coût et réduction de risque du portefeuille, car la sauvegarde protège aussi contre la panne, l'erreur humaine et le sinistre physique (voir {{ch:sauvegarde-restauration}}).

#### Bloc d'accès

Le bloc d'accès regroupe des pare-feux en haute disponibilité, un proxy filtrant, un relais de messagerie avec antispam souvent consommé en service, un pare-feu applicatif pour les services exposés, un résolveur DNS filtrant et un bastion pour la télémaintenance des éditeurs et du biomédical. L'investissement se renouvelle tous les cinq à sept ans, mais les souscriptions annuelles de signatures et de réputation pèsent lourd dans la durée. S'y ajoute la redondance des accès Internet chez deux opérateurs, qui, sur une île, ne garantit rien si les deux empruntent le même câble sous-marin.

#### Sécurisation du parc

Correctifs appliqués selon un calendrier tenu, configurations durcies, annuaire cloisonné selon un modèle en tiers, mots de passe d'administration locaux uniques : l'essentiel est du temps. Certains outils sont intégrés aux systèmes ; d'autres, comme la gestion des correctifs tiers ou des terminaux mobiles, se paient par poste. Un audit de l'annuaire par un prestataire coûte de 15 à 40 k€. Le coût caché est le remplacement des postes obsolètes qui pilotent des équipements biomédicaux : il relève souvent du budget biomédical et se négocie entre directions.

#### Traces et journalisation

Le coût d'une centralisation des journaux dépend du volume ingéré. Les offres commerciales se facturent au volume quotidien ou au nombre d'événements par seconde ; les solutions ouvertes, comme Wazuh, suppriment la licence mais exigent davantage d'ingénierie. Le stockage sur six mois à un an, durée de principe recommandée par la CNIL, n'est pas négligeable, et le premier levier d'économie consiste à choisir les sources utiles plutôt qu'à tout collecter. Les contrôles a posteriori des accès aux dossiers ajoutent un coût humain : quelqu'un doit examiner les alertes et instruire les cas.

#### Hébergement HDS

Lorsque le CHA confie des applications à un hébergeur certifié, le surcoût imputable à la sécurité n'est pas toute la facture, mais l'écart avec un hébergement interne de qualité équivalente, les prestations de réversibilité et le temps de contrôle contractuel. Si l'établissement héberge pour le compte de tiers, par exemple d'autres membres du groupement, la question de sa propre certification se pose et doit être instruite au regard des textes en vigueur ; elle ajouterait des audits annuels et une préparation proche d'une démarche ISO 27001. Le {{ch:hebergement-hds-cloud}} détaille ces choix.

#### Audits et tests d'intrusion

Un test d'intrusion mené par un prestataire qualifié coûte de 10 à 40 k€ selon le périmètre, un audit organisationnel ou d'annuaire un montant comparable. Un programme annuel de 30 à 80 k€ couvre un test externe, un test interne ou applicatif et un audit ciblé. L'erreur classique est de ne pas budgéter la remédiation : un audit qui produit quarante constats sans enveloppe pour les corriger documente surtout une négligence. Prévoyez une réserve de remédiation au moins égale au coût de l'audit.

#### Archivage

L'archivage électronique n'est que partiellement un sujet de sécurité ; une large part relève de la conservation patrimoniale et de la valeur probante. La part sécurité porte sur l'intégrité, la traçabilité et la disponibilité à long terme : stockage non réinscriptible, empreintes, journal du système d'archivage, migrations de formats. Le levier économique principal est le décommissionnement : maintenir un ancien dossier patient en lecture seule coûte des licences, un serveur obsolète et une surface d'attaque, alors qu'une reprise dans un système d'archivage se rembourse souvent en deux ou trois ans.

#### Antivirus, EDR et détection

Le passage de l'antivirus à l'EDR change la structure de coût : l'abonnement par poste augmente et l'outil ne vaut que si quelqu'un traite les alertes, y compris la nuit. Pour un établissement de la taille du CHA, une surveillance externalisée en continu, de type détection et réponse managées, constitue le premier poste récurrent du portefeuille. Un marché passé à l'échelle du groupement réduit le prix unitaire et permet une console commune. Un EDR sans surveillance est une alarme que personne n'écoute (voir {{ch:antivirale-detection}}).

#### Réseau

La segmentation, le contrôle d'accès par 802.1X et la séparation des réseaux Wi-Fi des soignants, des invités et des dispositifs médicaux coûtent peu en licences, mais révèlent l'obsolescence des commutateurs : si ceux-ci ne supportent pas les fonctions nécessaires, le projet de sécurité devient un renouvellement d'infrastructure. Le chiffrage doit alors isoler la part imputable à la sécurité, sans quoi le ratio s'envole artificiellement. Les pare-feux internes et la cartographie des flux demandent beaucoup d'ingénierie la première année.

#### Chiffrement

Le chiffrement des postes nomades s'appuie largement sur des fonctions intégrées aux systèmes ; le coût réside dans le séquestre et la récupération des clés, sans lesquels un poste chiffré devient un poste perdu. S'y ajoutent des clés USB chiffrées pour les usages résiduels, une infrastructure de gestion de clés interne et, selon l'édition du système de gestion de base de données, une licence supérieure pour le chiffrement transparent. Le montant reste modeste ; le risque principal est organisationnel.

#### Conformité

La conformité à la protection des données coûte surtout du temps de délégué à la protection des données, de juriste et de chef de projet : registre, analyses d'impact, revue des contrats de sous-traitance, demandes d'exercice des droits. Les outils de registre sont peu coûteux. Le délégué est souvent mutualisé à l'échelle du groupement et imputé hors budget sécurité ; seule la part d'appui technique figure au tableau. Une analyse d'impact confiée à un cabinet ne dispense pas les métiers d'y contribuer.

#### Cloud et services en ligne

Les services en ligne déplacent les coûts plutôt qu'ils ne les suppriment : fédération des identités, journalisation des accès, contrôle des usages, revue contractuelle et plan de réversibilité. Une offre qualifiée SecNumCloud comporte généralement un surcoût par rapport à une offre standard, à mettre en regard du risque d'extraterritorialité. Les frais de sortie des données et les abonnements inutilisés appellent une discipline de pilotage financier qui manque encore dans la plupart des établissements.

#### Deux options à chiffrer sans les compter deux fois

**Scénario fictif.** Le CHA reçoit deux offres complémentaires. La première vise la prévention des fuites de données (DLP), la seconde la détection d'intrusions sur le réseau (IDS). L'une est déjà comprise en partie dans la suite bureautique ; l'autre peut relever du marché de surveillance. La direction demande donc une variante à périmètre constant et une ligne séparée pour le traitement des alertes. Le tableau suivant suppose que les deux options sont absentes du socle et mises en service dès la première année, avec un ETP chargé à 70 k€ par an.

| Option | Mise en service | Charges annuelles hors personnel | Temps annuel | Total sur cinq ans |
|---|---|---|---|---|
| DLP : classement des documents, accompagnement, gestion des exceptions | 18 k€ | 12 k€ | 0,2 ETP | 148 k€ |
| IDS : installation, maintenance et revue des alertes | 25 k€ | 15 k€ | 0,1 ETP | 135 k€ |

Le calcul de la première ligne est 18 + 5 × (12 + 0,2 × 70) = 148 k€. Si le contrat existant couvre déjà les 12 k€ de licences annuelles, la dépense supplémentaire tombe à 88 k€, mais le temps de traitement des exceptions reste à financer. Si la surveillance managée inclut déjà le travail de revue de la seconde ligne, retrancher 35 k€ sur cinq ans, à condition de vérifier que les missions sont identiques. Les deux options sont exclues du total de base qui suit. Pour les inclure, on ajoute le coût **incrémental** justifié, pas le prix catalogue. Une exception urgente liée à la transmission d'un dossier médical exige aussi un interlocuteur joignable : la comparaison financière doit porter sur le même niveau de service.

### Consolider sur cinq ans

Les fourchettes ne disent rien de la chronique des dépenses, qui intéresse pourtant la direction financière au premier chef. Le programme suivant retient un scénario dans ces fourchettes et décompose le premier poste en deux lignes, gouvernance et sensibilisation. Il ajoute une année de lancement et une durée de déploiement, puis consolide année par année. L'investissement est réparti uniformément sur le déploiement, le fonctionnement court dès la dernière année de déploiement et les ETP sont comptés dès le lancement.

```python
COUT_ETP = 70  # k€ chargés par ETP et par an, hypothèse à recaler
HORIZON = 5
# Projet, investissement (k€), fonctionnement (k€/an), ETP, année de début, durée
Projet = tuple[str, float, float, float, int, int]
PORTEFEUILLE: list[Projet] = [
    ("SMSI et gouvernance", 40, 20, 0.6, 1, 1),
    ("Sauvegarde immuable", 200, 40, 0.3, 1, 1),
    ("EDR et surveillance", 20, 130, 0.3, 1, 1),
    ("Sécurisation du parc", 70, 25, 0.4, 1, 2),
    ("Sensibilisation, exercices", 10, 25, 0.2, 1, 1),
    ("Conformité RGPD", 15, 15, 0.3, 1, 1),
    ("Audits et tests", 0, 50, 0.1, 1, 1),
    ("Bloc d'accès", 150, 45, 0.3, 2, 1),
    ("IAM, SSO et MFA", 250, 60, 0.8, 2, 2),
    ("Traces et SIEM", 80, 35, 0.3, 2, 1),
    ("Réseau et segmentation", 180, 25, 0.3, 2, 2),
    ("Chiffrement", 30, 10, 0.1, 2, 1),
    ("PCA-PRA", 400, 50, 0.3, 3, 2),
    ("Hébergement HDS", 50, 40, 0.2, 3, 1),
    ("Cloud et SaaS", 25, 20, 0.1, 3, 1),
    ("Archivage", 80, 15, 0.2, 4, 1),
]


def annee(p: Projet, a: int) -> tuple[float, float, float]:
    """Investissement, fonctionnement et RH (k€) du projet p l'année a."""
    _, inv, fonct, etp, debut, duree = p
    if a < debut:
        return 0.0, 0.0, 0.0
    part_inv = inv / duree if a < debut + duree else 0.0
    part_fonct = fonct if a >= debut + duree - 1 else 0.0
    return part_inv, part_fonct, etp * COUT_ETP


cumul = 0.0
for a in range(1, HORIZON + 1):
    inv, fonct, rh = (sum(v) for v in zip(*(annee(p, a) for p in PORTEFEUILLE)))
    cumul += inv + fonct + rh
    print(f"An {a} : inv. {inv:4.0f}  fonct. {fonct:4.0f}  RH {rh:4.0f}  k€")
print(f"Total sur {HORIZON} ans : {cumul / 1000:.1f} M€")
```

L'exécution produit la chronique suivante :

```text
An 1 : inv.  320  fonct.  280  RH  154  k€
An 2 : inv.  510  fonct.  395  RH  280  k€
An 3 : inv.  490  fonct.  540  RH  322  k€
An 4 : inv.  280  fonct.  605  RH  336  k€
An 5 : inv.    0  fonct.  605  RH  336  k€
Total sur 5 ans : 5.5 M€
```

Trois enseignements s'en dégagent. L'investissement se concentre sur les années 2 et 3, ce qui permet de l'adosser à un plan pluriannuel plutôt que de le présenter d'un bloc. Le fonctionnement double entre l'année 1 et l'année 4 : c'est lui, et non l'investissement, qui structure la soutenabilité. En régime de croisière, le fonctionnement seul représente environ 605 k€ par an, soit 10 % du budget SI de l'hypothèse, et près de 16 % avec les 4,8 ETP valorisés ; rapporté au lit, environ 1 450 € par an, et à l'agent, environ 335 €.

> **NOTE** — Ce résultat dépasse la fourchette de 5 à 10 % du budget SI souvent citée pour la sécurité. L'écart tient au rattrapage, à l'inclusion d'ETP en partie redéployés et à la faiblesse du dénominateur : la part du budget d'exploitation consacrée au SI dans les hôpitaux français reste couramment estimée autour de 1,5 à 2 %. Un ratio appliqué à un budget SI sous-dimensionné reste sous-dimensionné.

Pour un usage réel, remplacez les valeurs centrales par les devis, ajoutez une colonne de financement et faites varier les hypothèses les plus incertaines, typiquement la surveillance externalisée, le PCA-PRA et le coût chargé de l'ETP, pour mesurer la sensibilité du total.

### Le coût de l'inaction

Le coût d'une crise cyber se décompose en quatre familles. Les pertes d'activité tiennent aux interventions reportées, aux transferts de patients et au ralentissement des services en mode dégradé. Les surcoûts directs couvrent la réponse à incident, l'expertise, le conseil juridique, la reconstruction, le remplacement de matériels et les renforts. Les coûts différés comprennent le rattrapage du codage et de la facturation, la ressaisie des données produites sur papier et les contentieux. Les coûts non financiers sont les plus graves : pertes de chance pour les patients, épuisement des équipes, atteinte à la confiance du public.

```text
Hypothèses fictives : rançongiciel, quatre semaines de mode dégradé au CHA

Recettes liées à l'activité, par semaine                    3,5 M€
Activité non réalisée : 15 % pendant 4 semaines             2,1 M€
  dont rattrapée dans les mois suivants (40 %)             -0,8 M€
Réponse à incident, expertise, conseil juridique     0,2 à 0,5 M€
Reconstruction : matériel, licences, prestations     0,5 à 1,5 M€
Heures supplémentaires, intérim, renforts            0,2 à 0,5 M€
Rattrapage du codage et de la facturation            0,1 à 0,3 M€
Coût net, ordre de grandeur                          2,3 à 4,1 M€
Décalage de trésorerie (facturation suspendue)       plusieurs M€, temporaire
```

L'espérance de perte annuelle, $P \times I$, conduit à un résultat inconfortable. Si la probabilité annuelle d'un tel événement se situe entre 2 et 10 %, l'espérance va de 50 à 400 k€ par an, moins que le fonctionnement du programme. Un raisonnement strictement actuariel ne suffit donc pas, et il serait malhonnête de gonfler les probabilités pour forcer la conclusion.

Cinq arguments complètent le calcul. Le programme réduit aussi les interruptions non malveillantes, panne de stockage, erreur de manipulation, incendie ou cyclone, bien plus fréquentes que les attaques. La distribution des pertes a une queue épaisse : le pire scénario, des mois de reconstruction et un préjudice aux patients, n'est pas représenté par une moyenne. Les impacts sur les personnes ne se convertissent pas en euros sans arbitraire. Une large part des mesures répond à des obligations : sécurité des traitements au sens du RGPD, exigences applicables aux opérateurs régulés, conditions des assureurs et des programmes de financement. Enfin, la probabilité dépend de l'effort, car les attaquants opportunistes choisissent les cibles les moins protégées. Le {{ch:incidents-crise}} montre comment ces coûts se matérialisent heure par heure.

### L'assurance cyber : ce qu'elle transfère et ce qu'elle ne transfère pas

Après un net durcissement au début des années 2020, marqué par des hausses de primes, des réductions de capacité et des exclusions plus larges, le marché de l'assurance cyber s'est partiellement détendu, mais les exigences de souscription sont restées. Les questionnaires portent sur l'authentification multifacteur des accès distants et des comptes d'administration, les sauvegardes hors ligne testées, la présence d'un EDR, le délai d'application des correctifs critiques, la segmentation et le plan de réponse. Un établissement public achète cette garantie selon les règles de la commande publique, ce qui suppose un besoin précis et une comparaison de garanties souvent hétérogènes.

| Garantie | Ce qu'elle couvre | Limites à l'hôpital |
|---|---|---|
| Gestion de crise | Investigation, avocats, communication | Plafonds, prestataires imposés |
| Pertes d'exploitation | Perte de marge, surcoûts | Franchise en heures, calcul inadapté |
| Reconstitution | Restauration des données et systèmes | Exclut souvent l'amélioration |
| Responsabilité civile | Réclamations de tiers | Articulation avec la RC hospitalière |
| Rançon | Rarement couverte | Paiement déconseillé par les autorités |
| Sanctions administratives | Généralement non assurables | Sans objet |

Trois points méritent attention. Le calcul des pertes d'exploitation repose sur des notions conçues pour les entreprises commerciales et s'adapte mal à un financement mêlant tarification à l'activité, dotations et forfaits : faites préciser la méthode avant la signature. Les exclusions des actes de guerre et de certaines attaques imputées à des États ont été renforcées ces dernières années et doivent être lues de près. Enfin, depuis la loi d'orientation et de programmation du ministère de l'Intérieur de janvier 2023, l'indemnisation des pertes liées à une cyberattaque est subordonnée au dépôt d'une plainte dans les 72 heures suivant sa découverte (modalités à vérifier dans la version en vigueur du Code des assurances) : la procédure de crise doit l'intégrer.

> **ASTUCE** — Traitez le questionnaire de l'assureur comme un audit gratuit. Répondez-y avec exactitude, car une déclaration inexacte expose à une réduction, voire à la perte de la garantie, et transformez chaque réponse négative en action du plan de traitement des risques : les exigences des assureurs recoupent presque exactement le socle prioritaire de ce chapitre.

L'assurance transfère une partie du risque financier ; elle ne transfère ni le risque pour les patients, ni la responsabilité du directeur, ni l'obligation de sécurité. Elle a un sens lorsque le socle est en place, condition pour être assurable à un prix raisonnable, et lorsque franchise et plafonds correspondent aux scénarios étudiés. Un achat groupé à l'échelle du groupement peut améliorer les conditions, à condition de ne pas partager un plafond unique qu'un seul sinistre épuiserait.

### Synthèse et arbitrage

La consolidation prépare une décision ; encore faut-il la présenter sous une forme qui permette à la direction de choisir en connaissance de cause.

#### Trois scénarios pour décider

Une direction n'arbitre pas une liste de seize projets : elle choisit entre quelques scénarios cohérents, dont on lui présente le coût, le calendrier et le risque résiduel. Le tableau suivant en propose trois pour le CHA, à partir de la consolidation précédente.

| Scénario | Contenu | Coût sur 5 ans | Risque résiduel |
|---|---|---|---|
| Socle | Sauvegarde, EDR surveillé, parc, MFA, exercices | ≈ 2,6 M€ | Élevé sur la continuité |
| Cible | Socle, IAM, bloc d'accès, réseau, SIEM, PCA-PRA | ≈ 5,5 M€ | Modéré |
| Ambition | Cible, certification, SOC dédié, site distant | ≈ 7 à 8 M€ | Faible, entretien coûteux |

Le socle n'est pas un scénario au rabais : il achète la plus forte réduction de risque par euro et doit être financé en premier quoi qu'il arrive. La cible correspond à ce que référentiels et tutelles attendent désormais d'un établissement de cette taille. L'ambition se justifie surtout portée à l'échelle du groupement, qui en partage les coûts fixes ; c'est l'objet du {{ch:ght}}. Les financements se combinent : programme CaRE, dont les modalités et montants par établissement relèvent d'instructions successives à vérifier, crédits régionaux, achats mutualisés, autofinancement et redéploiements.

**Scénario fictif.** Au CHA, le RSSI et le directeur des finances présentent ensemble le dossier au directoire : non pas une liste d'outils, mais la chronique sur cinq ans, le coût de l'inaction et les trois scénarios. Le directoire retient le socle pour l'année 1 et un engagement de principe sur la cible, revu chaque année. Le directeur financier obtient que le fonctionnement induit soit inscrit dès maintenant dans les prévisions pluriannuelles et que chaque projet affiche un indicateur de résultat : taux de restauration réussie, part des comptes à privilèges sous authentification forte, délai médian d'application des correctifs critiques. Le président de la commission médicale demande qu'un service clinique participe chaque année à un exercice de crise, planifié hors des périodes de tension.

#### Liste de contrôle du dossier budgétaire

- [ ] Chaque projet est chiffré en investissement, fonctionnement et ETP, en valeurs basse, centrale et haute.
- [ ] Le surcoût imputable à la sécurité est distingué du coût complet de l'infrastructure, selon une règle écrite.
- [ ] Le fonctionnement induit par chaque subvention est inscrit dans les prévisions pluriannuelles.
- [ ] Une réserve de remédiation accompagne le programme d'audits.
- [ ] Les surcoûts logistiques insulaires figurent sur une ligne explicite.
- [ ] Le coût de l'inaction est présenté avec sa méthode et ses limites.
- [ ] Les garanties d'assurance sont comparées aux scénarios de crise étudiés.
- [ ] Chaque projet porte un indicateur de résultat suivi par le comité de sécurité.

### Erreurs fréquentes

- **Oublier le récurrent** — Le dossier chiffre l'achat et omet abonnements, maintenance et surveillance, qui font l'essentiel du coût sur cinq ans.
- **Confondre subvention et financement** — Une aide ponctuelle couvre un démarrage, pas un service ; sans relais budgétaire, l'outil est abandonné à l'échéance.
- **Imputer toute l'infrastructure à la sécurité** — Le ratio s'envole, la direction conclut que la sécurité coûte trop cher et l'arbitrage se retourne contre elle.
- **Ignorer le temps interne** — Un projet d'identités financé en licences mais pas en ETP échoue au moment de nettoyer les comptes.
- **Acheter un outil sans exploitant** — Un EDR ou un SIEM sans personne pour traiter les alertes donne un faux sentiment de sécurité et un vrai coût.
- **Vendre la peur** — Des montants de crise spectaculaires sans méthode décrédibilisent le RSSI ; une estimation prudente et sourcée convainc davantage.

### En résumé

- Le budget d'un hôpital ne contient pas de ligne « sécurité » : toute estimation commence par une règle d'imputation explicite et stable.
- La méthode range chaque dépense en investissement, fonctionnement et ETP, sur cinq ans, en trois valeurs et en surcoût imputable à la sécurité.
- Pour un établissement fictif de 650 lits, un programme complet représente de l'ordre de 5,5 M€ sur cinq ans et environ 0,9 M€ par an en régime de croisière, ETP compris.
- Le fonctionnement double au cours du programme : c'est lui, et non l'investissement, qui conditionne la soutenabilité.
- Les financements ponctuels doivent être relayés par une inscription pluriannuelle du récurrent, sous peine de falaise budgétaire.
- L'espérance de perte seule ne justifie pas le programme : continuité, obligations, queue de distribution et impacts humains complètent l'argument.
- L'assurance cyber transfère une partie du risque financier, sous conditions de socle et de plainte rapide ; elle ne transfère ni le risque patient ni la responsabilité.
- Une direction arbitre entre quelques scénarios chiffrés, dont le socle est financé en premier, et suit chaque projet par un indicateur de résultat.
