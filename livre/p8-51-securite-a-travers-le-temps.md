## La sécurité du SI de santé à travers le temps

Au début des années 2000, la sécurité informatique de bien des hôpitaux se résumait à un antivirus et à des sauvegardes sur bande. En 2026, la direction doit aussi savoir quels incidents signaler, vérifier que les prestations d'hébergement soumises à certification sont couvertes et organiser des exercices de crise. Qu'est-ce qui a changé pour les équipes de soins ? Pour le comprendre, comparons les circuits de travail de 2002, de 2017-2018 et de 2026, avant d'examiner plusieurs scénarios pour 2030-2035. L'histoire générale de l'informatique et de la sécurité est retracée au {{ch:histoire-informatique-securite}}. Les portraits successifs d'un établissement de santé mentale comme Mangot-Vulcin sont fictifs et composites.

### 2002 : retrouver un dossier, prouver sa transmission

**Scénario fictif.** Après la loi du 4 mars 2002, une personne demande directement les éléments de son dossier. Le bureau des entrées retrouve le séjour ; le secrétariat doit encore localiser le courrier signé et vérifier si un compte rendu reçu après la sortie est classé avec lui. L'établissement possède un index informatique de patients mais le délai de réponse dépend du circuit des pochettes, de la disponibilité des archives et de la trace des prêts. La première décision utile est d'attribuer à quelqu'un le rapprochement entre l'index et les pièces remises. Vingt ans plus tard, cette responsabilité subsiste lorsque les documents sont dispersés entre plusieurs logiciels.

#### Une informatique de gestion qui gagne le soin

Au tournant des années 2000, l'informatique hospitalière est d'abord une informatique de gestion : paie, gestion économique et financière, admissions et facturation, hébergées sur des systèmes centraux ou des serveurs départementaux. Le PMSI a imposé le codage des séjours, et le recueil d'information médicalisée en psychiatrie se généralise au cours de la décennie. Le dossier patient reste en grande partie sur papier ; les premières applications cliniques apparaissent service par service — laboratoire, imagerie, pharmacie, parfois un dossier de spécialité développé en interne par un informaticien passionné. Dans un établissement de santé mentale, le dossier de soins circule sous forme de classeurs entre l'unité d'hospitalisation et le CMP ; les courriers sont dictés, dactylographiés, imprimés puis postés. Les plans nationaux d'investissement de la décennie financent surtout les bâtiments et les équipements, et ne commencent que progressivement à soutenir les systèmes d'information.

#### Une sécurité artisanale

La sécurité est l'affaire de quelques techniciens consciencieux, rarement d'une politique. Il n'existe pas de RSSI ; au mieux, un informaticien « s'occupe aussi de la sécurité ». Les menaces dominantes sont les vers et virus de masse — Blaster en 2003, Conficker à la fin de 2008 —, qui paralysent des réseaux entiers sans viser personne en particulier. L'objectif implicite est la disponibilité : que les postes démarrent et que la paie sorte. La confidentialité repose sur le secret professionnel et sur la discrétion des personnes plus que sur des mécanismes techniques ; l'intégrité n'est guère pensée en dehors des sauvegardes.

| Domaine | Pratique courante | Conséquence observable |
|---|---|---|
| Réseau | Réseau plat, sans cloisonnement | Un ver se propage partout en quelques heures |
| Comptes | Comptes génériques par service, mots de passe affichés | Aucune traçabilité individuelle |
| Sauvegarde | Bandes rarement testées, rangées près des serveurs | Restauration incertaine, sinistre commun |
| Postes | Mises à jour manuelles et irrégulières | Postes vulnérables pendant des mois |
| Accès distants | Modems et prises de main des éditeurs | Portes d'entrée non inventoriées |
| Organisation | Ni politique ni responsable désigné | Décisions au cas par cas |

#### Un droit en avance sur les pratiques

Le droit, lui, progresse. La loi Informatique et Libertés de 1978, révisée en 2004 pour transposer la directive européenne de 1995, encadre les traitements de données de santé. La loi du 4 mars 2002 relative aux droits des malades ouvre l'accès direct au dossier médical, réaffirme le secret et pose le principe d'un hébergement encadré des données de santé, dont l'agrément est organisé par un décret de janvier 2006. Le décret du 15 mai 2007 relatif à la confidentialité des informations médicales impose l'usage de la carte de professionnel de santé ou d'un dispositif équivalent agréé, exigence longtemps appliquée de façon inégale. Les atteintes aux systèmes de traitement automatisé de données sont réprimées depuis la loi Godfrain de 1988. Le {{ch:cadre-juridique}} détaille ces textes. Le trait marquant de la période est l'écart entre un droit déjà exigeant et des pratiques artisanales : les obligations existent, les moyens et la culture pour les tenir beaucoup moins.

### 2017-2018 : des progrès qui ne se voient pas partout

#### Le verre à moitié plein

Quinze ans plus tard, le paysage a changé. Le programme Hôpital numérique (2012-2017) a fixé des prérequis — identités et mouvements, fiabilité et disponibilité, confidentialité — qui ont fait entrer la sécurité dans le langage des directions. L'ASIP Santé publie la PGSSI-S, corpus de référentiels propres au secteur. La certification des comptes, mise en œuvre à partir des comptes 2014, soumet les systèmes d'information aux contrôles généraux informatiques des commissaires aux comptes. La loi de 2016 crée les GHT et leur demande de converger vers un système d'information commun ; un décret de septembre 2016 rend obligatoire le signalement des incidents graves de sécurité, traités par l'ARS et le CERT Santé. Le guide d'hygiène informatique de l'ANSSI (2017) et la méthode EBIOS Risk Manager (2018) offrent des outils accessibles. L'année 2018 concentre trois jalons : la transposition de la directive NIS, le passage de l'agrément à la certification des hébergeurs de données de santé et l'entrée en application du RGPD, qui impose un DPO à tout établissement public.

Dans beaucoup d'établissements existent désormais une politique de sécurité, une charte, un RSSI — souvent partagé à l'échelle d'un groupement —, une cartographie partielle et quelques tests de restauration. La sécurité a acquis une légitimité institutionnelle ; elle figure à l'ordre du jour des directoires, au moins une fois par an.

#### Le verre à moitié vide

Les fondations restent fragiles. La part du budget d'exploitation consacrée au SI demeure de l'ordre de 1,5 à 2 %, et la sécurité n'en reçoit qu'une fraction. Les systèmes hors support persistent : Windows XP, dont le support a pris fin en avril 2014, reste présent sur des automates et des postes pilotant des équipements biomédicaux ; Windows 7 arrive en fin de support en janvier 2020 sans que tous les parcs aient migré. Les annuaires ont grandi sans conception, avec trop de comptes administrateurs et des comptes de service jamais renouvelés. Les sauvegardes ont quitté les bandes pour des disques plus rapides, mais en ligne et accessibles depuis le domaine — donc chiffrables par l'attaquant qui le contrôle. Les compétences sont rares, en particulier hors des grandes métropoles et dans les territoires insulaires.

WannaCry, en mai 2017, sert d'avertissement : ce rançongiciel, propagé par une vulnérabilité de Windows corrigée deux mois plus tôt, perturbe fortement le service national de santé britannique. Les hôpitaux français sont peu touchés, et la leçon reste largement théorique. Le modèle criminel est pourtant en train de changer : on passe du ver aveugle à l'attaque ciblée, avec intrusion préalable, prise de contrôle de l'annuaire, destruction des sauvegardes, chiffrement puis menace de divulgation.

| Domaine | Acquis de la fin des années 2010 | Fragilité persistante |
|---|---|---|
| Gouvernance | RSSI, politique, comités | RSSI isolé, sans moyens propres |
| Conformité | DPO, registre, signalement | Conformité documentaire, peu testée |
| Technique | Pare-feu, antivirus, sauvegardes sur disque | Annuaire à plat, sauvegardes en ligne |
| Parc | Inventaire partiel | Systèmes hors support, biomédical |
| Territoire | GHT, convergence engagée | SI hétérogènes, interconnexions mal maîtrisées |

### 2026 : l'état des lieux après la vague

#### La vague et ses leçons

Entre 2021 et 2024, une série d'attaques par rançongiciel frappe des hôpitaux français : Dax et Villefranche-sur-Saône en février 2021, le centre hospitalier Sud Francilien en août 2022, Versailles en décembre 2022, le CHU de Rennes en 2023, Armentières puis Cannes en 2024. Sans entrer dans le détail de chaque affaire, les retours d'expérience rendus publics convergent : retour au papier pendant des semaines, déprogrammations, transferts de patients, reconstruction longue, coût humain pour des équipes épuisées. Ces événements ont fait de la sécurité un sujet de direction générale et de santé publique. La conduite de crise qui en découle est traitée au {{ch:incidents-crise}}.

#### Des réponses structurées

Les pouvoirs publics ont répondu par vagues successives. Le plan de renforcement de la cybersécurité annoncé en février 2021 conduit à désigner progressivement les GHT comme opérateurs de services essentiels. Le Ségur du numérique en santé, doté d'environ 2 Md€, accélère le partage de données — INS obligatoire depuis 2021, Mon espace santé généralisé début 2022, MSSanté — et accroît d'autant la surface à protéger. Le programme CaRE, lancé fin 2023 pour 2023-2027, finance exercices de crise, sauvegardes et résilience, avec une enveloppe annoncée de l'ordre de 750 M€ (à vérifier). Le nouveau référentiel HDS publié en 2024 renforce les exigences de localisation dans l'Espace économique européen et de transparence sur les transferts, avec une période de transition dont le calendrier est à vérifier. La directive NIS 2 élargit le champ des entités régulées et les obligations de gouvernance ; sa transposition en France, attendue pour octobre 2024, relève d'un projet de loi relatif à la résilience des infrastructures critiques et au renforcement de la cybersécurité dont le statut est à vérifier dans la version en vigueur.

L'Union européenne ajoute trois règlements. Le règlement sur l'intelligence artificielle (2024/1689) s'applique par étapes. Le Cyber Resilience Act (2024/2847) impose des exigences de sécurité aux produits comportant des éléments numériques, avec une application progressive jusqu'à la fin de 2027 (calendrier à vérifier) ; les dispositifs médicaux relèvent pour l'essentiel de leur propre règlement. L'espace européen des données de santé (2025/327) organise, avec une application progressive, l'usage primaire et secondaire des données. Enfin, l'ANS publie chaque année un observatoire des incidents signalés, utile pour situer les tendances sans s'y comparer naïvement.

> **NOTE** — Les textes cités dans cette section évoluent rapidement : décrets d'application, calendriers de transition, actes délégués européens. Ce chapitre est rédigé en décembre 2026 ; avant toute décision, vérifiez la version en vigueur avec le DPO et le service juridique.

#### Un bilan nuancé

Le bilan de 2026 n'est ni triomphal ni désespéré. Les fondamentaux ont progressé là où des financements ciblés ont rencontré une équipe capable de les employer ; ils stagnent là où l'investissement n'a pas été suivi de moyens de fonctionnement.

| Domaine | Progrès observés en 2026 | Fragilités en 2026 |
|---|---|---|
| Sauvegarde | Copies hors ligne ou immuables plus fréquentes | Restaurations complètes rarement chronométrées |
| Identité | MFA sur les accès distants et la messagerie | Comptes à privilèges, comptes de service |
| Crise | Exercices financés, cellules formées | Mode dégradé clinique peu répété |
| Fournisseurs | Clauses de sécurité, hébergeurs certifiés | Dépendance à quelques éditeurs et infogérants |
| Compétences | RSSI de GHT, filière reconnue | Recrutement difficile, notamment outre-mer |

Pour un établissement de santé mentale comme Mangot-Vulcin, le bilan prend une couleur particulière : des données parmi les plus sensibles, des équipes dispersées en ambulatoire, un SI longtemps moins prioritaire que celui des établissements MCO et une dépendance aux ressources mutualisées du groupement, décrite au {{ch:ght}}. L'insularité ajoute ses contraintes : câbles sous-marins, réseau électrique non interconnecté, fournisseurs éloignés, décalage horaire avec la métropole.

### Prospectives 2030-2035

Les exercices de prospective se trompent souvent sur le calendrier et plus rarement sur les tendances. Les éléments qui suivent sont des hypothèses de travail, destinées à orienter les choix d'aujourd'hui, et non des prédictions.

#### L'informatique de santé en 2035

Le soin sort des murs : télésurveillance, téléconsultation, applications de suivi, objets connectés. En psychiatrie, le suivi ambulatoire intensif, les outils de prévention de la récidive suicidaire et les plateformes de coordination avec le médico-social et la ville s'appuient sur des échanges continus. Le dossier devient un ensemble de services interopérables, fondés sur des standards comme FHIR, partagés à l'échelle du territoire et, avec l'espace européen des données de santé, au-delà des frontières ; l'usage secondaire des données pour la recherche et le pilotage se banalise. L'intelligence artificielle s'insère dans le travail quotidien : transcription et synthèse des entretiens, aide au codage, alertes, recherche documentaire. La psychiatrie pose ici des questions propres — données narratives, subjectivité, risque de stigmatisation —, examinées au {{ch:ia-innovation}}. L'hébergement se déplace largement vers des services externalisés et des nuages qualifiés : l'établissement opère moins d'infrastructure et pilote davantage de contrats.

#### Les menaces

L'intelligence artificielle offensive abaisse le coût de l'attaque. Elle produit des courriels d'hameçonnage sans fautes, personnalisés à grande échelle à partir d'informations publiques, et accélère la reconnaissance et l'exploitation des vulnérabilités, ce qui raccourcit le délai entre la publication d'une faille et son exploitation. Les systèmes d'IA deviennent eux-mêmes des cibles : injection d'instructions dans un assistant documentaire, empoisonnement de données d'apprentissage, extraction d'informations confidentielles.

Les hypertrucages vocaux et vidéo rendent l'usurpation crédible. La voix d'un directeur demande un virement urgent ; un faux psychiatre appelle pour obtenir un renseignement sur un patient ; un faux agent sollicite le support pour réinitialiser son authentification forte. Le standard, le support informatique et les secrétariats médicaux deviennent des points d'entrée privilégiés.

La menace quantique change la nature du risque cryptographique. Un ordinateur quantique suffisamment puissant casserait les algorithmes à clé publique fondés sur la factorisation et les logarithmes discrets, dont RSA et les courbes elliptiques. L'échéance est incertaine, mais la stratégie « récolter maintenant, déchiffrer plus tard » rend le risque actuel : des données chiffrées interceptées aujourd'hui pourraient être déchiffrées demain, alors que des données de santé doivent rester confidentielles pendant des décennies. Les premiers standards post-quantiques du NIST (FIPS 203, 204 et 205) ont été publiés en août 2024, et l'ANSSI recommande une transition par hybridation, détaillée au {{ch:cryptographie}}. L'inégalité de Mosca fournit un outil de priorisation simple : si la durée pendant laquelle une donnée doit rester secrète, ajoutée au délai de migration, dépasse l'horizon d'apparition d'une machine capable, le flux est déjà exposé.

```python
from dataclasses import dataclass

VULNERABLES = {"RSA", "ECDH", "ECDSA", "DH"}


@dataclass(frozen=True)
class Flux:
    nom: str
    algorithme: str
    duree_secret_ans: int  # durée pendant laquelle la donnée doit rester secrète
    duree_migration_ans: int  # délai réaliste pour migrer ce flux


def a_prioriser(flux: list[Flux], horizon_quantique_ans: int) -> list[str]:
    """Inégalité de Mosca : risque si secret + migration > horizon."""
    alertes = []
    for f in flux:
        if f.algorithme not in VULNERABLES:
            continue
        marge = horizon_quantique_ans - (f.duree_secret_ans + f.duree_migration_ans)
        if marge < 0:
            alertes.append(f"{f.nom} : dépassement de {-marge} an(s)")
    return alertes


if __name__ == "__main__":
    inventaire = [
        Flux("Archives du dossier patient", "RSA", 20, 5),
        Flux("Messagerie de santé", "ECDH", 10, 3),
        Flux("Sauvegardes externalisées", "AES-256", 20, 2),
        Flux("Supervision technique", "ECDSA", 1, 2),
    ]
    # Hypothèse de travail, non une prédiction : 12 ans.
    for alerte in a_prioriser(inventaire, horizon_quantique_ans=12):
        print(alerte)
```

L'exemple signale les archives et la messagerie de santé, mais ni les sauvegardes chiffrées par un algorithme symétrique, ni la supervision, dont les données perdent vite leur valeur. L'horizon de douze ans est une hypothèse ; l'intérêt de l'exercice tient à l'inventaire qu'il oblige à constituer.

> **ATTENTION** — Ne remplacez pas précipitamment des algorithmes éprouvés par des implémentations post-quantiques isolées et peu matures. La voie recommandée est l'hybridation, combinant un algorithme classique et un algorithme post-quantique, et l'agilité cryptographique : savoir où se trouve chaque algorithme et pouvoir le changer sans refondre l'application.

La chaîne d'approvisionnement concentre le risque. La compromission d'un éditeur, d'un mécanisme de mise à jour, d'un infogérant ou d'un prestataire de télémaintenance touche simultanément des dizaines d'établissements, et la concentration du marché des logiciels hospitaliers accentue cet effet. Les atteintes à l'intégrité, enfin, pourraient devenir plus redoutables que le chiffrement visible : une modification discrète d'allergies, de posologies ou de résultats provoque des erreurs de soins silencieuses, et l'extorsion par simple menace de divulgation dispense l'attaquant de chiffrer quoi que ce soit.

#### Les impacts

| Tendance | Effet probable | Préparation dès maintenant |
|---|---|---|
| IA offensive | Hameçonnage crédible, exploitation rapide | MFA résistante à l'hameçonnage, correctifs accélérés |
| Hypertrucages | Fraude et ingénierie sociale par téléphone | Procédures de rappel, double validation |
| Post-quantique | Confidentialité à long terme menacée | Inventaire cryptographique, hybridation |
| Chaîne d'approvisionnement | Incidents touchant plusieurs établissements | Clauses contractuelles, accès tiers cloisonnés |
| Soins hors les murs | Surface d'attaque étendue au domicile | Gestion des terminaux, données minimales |
| Atteintes à l'intégrité | Erreurs de soins silencieuses | Contrôles de cohérence, traces, signatures |

**Scénario fictif — Mangot-Vulcin en 2033.** Un vendredi soir de saison cyclonique, le support informatique reçoit un appel vidéo d'un psychiatre de l'équipe mobile, visage et voix reconnaissables : bloqué dans une commune isolée par une route coupée, il demande la réinitialisation urgente de son authentification forte pour accéder au dossier d'un patient en crise. Le technicien applique la règle écrite après un exercice de 2027 : aucune réinitialisation sans rappel sur le numéro professionnel enregistré dans l'annuaire. Le vrai psychiatre, joint chez lui, n'a jamais appelé. L'analyse montre que la voix avait été synthétisée à partir d'une conférence en ligne. Le même mois, l'inventaire cryptographique lancé deux ans plus tôt classe les archives du dossier patient en priorité de migration. Aucune de ces deux réussites ne doit grand-chose à une technologie nouvelle : la première repose sur une procédure exercée, la seconde sur un inventaire tenu à jour.

### Les invariants

D'une période à l'autre, les outils, les menaces et les textes changent ; certaines exigences demeurent. Elles constituent le socle sur lequel juger les modes et les promesses.

#### La culture de la procédure

L'hôpital possède une culture de la procédure que peu de secteurs égalent : identitovigilance, liste de contrôle au bloc opératoire, traçabilité du médicament, hygiène. La sécurité du SI gagne à s'y adosser plutôt qu'à inventer un vocabulaire parallèle. Une procédure utile est écrite, connue, exercée et tracée ; une procédure dégradée de prescription ou de transmission est une procédure de soins, et non une annexe informatique. Le piège reste le même qu'en 2003 : une procédure jamais exercée n'existe pas le jour de la crise.

#### La sécurité continue

La sécurité n'est pas un projet doté d'une date de fin. Chaque nouveau service ajoute une surface d'attaque, chaque départ laisse un compte, chaque correctif en appelle un autre. Le système de management de la sécurité décrit au {{ch:smsi}} organise cette continuité : planifier, faire, vérifier, corriger, chaque année. Le décommissionnement fait partie du cycle : ce qui n'est plus utile doit disparaître, faute de quoi la dette technique de 2035 se construit dès aujourd'hui.

#### La maîtrise technique

L'externalisation ne dispense pas de compétence ; elle la déplace. L'établissement doit continuer à savoir ce qu'il possède, comprendre son architecture, son annuaire, ses sauvegardes et ses flux, piloter ses fournisseurs et conserver la capacité de restaurer. Les fondamentaux du début des années 2000 — cloisonnement, sauvegarde séparée, comptes nominatifs, correctifs réguliers — restent les fondamentaux de 2035. La plupart des attaques réussies de la décennie 2020 ont exploité des faiblesses que le guide d'hygiène de 2017 décrivait déjà.

#### La certification et la preuve

L'agrément des hébergeurs est devenu une certification ; la certification de la Haute Autorité de santé a connu plusieurs itérations, de la V2010 à la certification pour la qualité des soins ; les comptes sont certifiés depuis le milieu des années 2010 ; les normes ISO 27001 et ISO 22301 structurent les démarches volontaires. La certification apporte un regard extérieur et une discipline de la preuve. Le risque est de confondre le certificat et la sécurité : une certification atteste qu'un système de management fonctionne sur un périmètre donné, pas qu'une restauration réussira. La preuve d'efficacité — un test chronométré, un exercice, un indicateur de résultat — reste la seule qui compte le jour de l'incident.

#### Les budgets

Le financement de la sécurité hospitalière suit une logique de programmes successifs : Hôpital numérique, Ségur, CaRE. Ces programmes ont permis des rattrapages réels, mais ils financent surtout l'investissement, alors que la sécurité est majoritairement faite de fonctionnement — licences récurrentes, supervision, personnel, exercices. Un budget SI de l'ordre de 1,5 à 2 % des charges d'exploitation, dont 5 à 10 % pour la sécurité, reste un ordre de grandeur de référence, à rapprocher du coût d'une crise majeure, présenté au {{ch:aspects-financiers-securite}}.

| Invariant | Début des années 2000 | 2026 | 2035 (hypothèse) |
|---|---|---|---|
| Procédure | Savoir oral, fiches papier | Fiches réflexes, exercices | Procédures intégrées aux outils |
| Continuité | Bande et classeur | Sauvegarde hors ligne, mode dégradé | Restauration rapide et répétée |
| Technique | Réseau plat, comptes génériques | MFA, cloisonnement partiel | Contrôle d'accès continu, agilité cryptographique |
| Preuve | Déclarations | Certifications, audits | Preuves produites en continu |
| Budget | Non identifié | Programmes ponctuels | Ligne pérenne, à construire |

> **ASTUCE** — Tenez une chronique de la sécurité de l'établissement : incidents, décisions, exercices, arbitrages budgétaires, sur au moins dix ans. Quand les équipes se renouvellent, cette mémoire écrite évite de refaire les mêmes erreurs et permet de mesurer le chemin parcouru.

### Erreurs de lecture fréquentes

- **Le progrès linéaire** — croire que chaque décennie est plus sûre que la précédente, alors que la surface d'attaque croît souvent plus vite que les protections.
- **La fascination pour la nouveauté** — prioriser l'IA défensive ou le post-quantique en négligeant les sauvegardes, les comptes et les correctifs.
- **La conformité comme ligne d'arrivée** — considérer qu'un établissement certifié et conforme est un établissement protégé.
- **Le fatalisme** — juger toute défense inutile face à des attaquants organisés, alors que la plupart des intrusions exploitent des faiblesses élémentaires.
- **La comparaison sans contexte** — se mesurer à un CHU métropolitain sans tenir compte de la taille, de l'insularité ni de la spécialité.
- **L'amnésie institutionnelle** — perdre, au gré des départs, la mémoire des incidents et des décisions.

Une fois par an, la revue prospective suivante relie le passé, le présent et l'avenir.

- [ ] Les fondamentaux — cloisonnement, sauvegarde séparée, comptes nominatifs, correctifs — sont attestés par des preuves récentes.
- [ ] Les textes en cours d'application (NIS 2, HDS, CRA, règlement IA, EHDS) ont été revus avec le DPO et le juriste.
- [ ] Un inventaire cryptographique couvre les flux et les archives à longue durée de confidentialité.
- [ ] Les procédures de réinitialisation d'authentification résistent à un appel usurpé.
- [ ] Les contrats critiques prévoient la notification des incidents, l'audit et la réversibilité.
- [ ] Le budget de sécurité distingue l'investissement et le fonctionnement récurrent.
- [ ] La chronique des incidents et des décisions est à jour.

### En résumé

- Au début des années 2000, un droit déjà exigeant coexiste avec une sécurité artisanale : réseau plat, comptes génériques, sauvegardes non testées, aucun responsable désigné.
- À la fin des années 2010, la sécurité a gagné une légitimité institutionnelle (Hôpital numérique, GHT, signalement, NIS, HDS, RGPD), mais les fondations techniques et budgétaires restent fragiles.
- La vague d'attaques de 2021-2024 a fait de la sécurité un sujet de direction et de santé publique ; plan de 2021, Ségur, CaRE et nouveaux textes européens structurent la réponse.
- Le bilan de 2026 est nuancé : progrès réels sur les sauvegardes, l'authentification et les exercices, fragilités persistantes sur les privilèges, les fournisseurs et les compétences.
- À l'horizon 2030-2035, l'IA offensive, les hypertrucages, la menace quantique, la chaîne d'approvisionnement et les atteintes à l'intégrité dominent les scénarios.
- L'inégalité de Mosca aide à prioriser la migration post-quantique ; l'hybridation et l'agilité cryptographique sont la voie recommandée.
- Les invariants traversent les époques : culture de la procédure, sécurité continue, maîtrise technique, preuve d'efficacité plutôt que conformité, budgets de fonctionnement pérennes.
- Les fondamentaux de 2003 restent ceux de 2035 ; les nouveautés s'y ajoutent sans les remplacer.
