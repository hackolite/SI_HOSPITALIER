## Exemple de cartographie applicative catégorisée

Cette annexe propose une cartographie applicative complète, entièrement fictive, pour un établissement MCO de taille moyenne, puis une variante pour un établissement de santé mentale. Elle illustre la méthode du {{ch:cartographie-processus}} : chaque application est rattachée à un domaine, à un propriétaire, à un besoin de sécurité exprimé selon les critères DICP, à des objectifs de reprise, à un mode d'hébergement, à des catégories de données et à des interfaces. Une telle cartographie n'est pas un inventaire pour l'auditeur. Elle sert à prioriser les restaurations après une crise, à dimensionner le plan de continuité ({{ch:pca-pra}}), à repérer les dépendances cachées et à instruire les décisions de la trajectoire ({{ch:trajectoire-schema-directeur}}).

**Scénario fictif.** Le Centre hospitalier des Alizés (CHA), établissement MCO de 650 lits membre du GHT fictif des Alizés, recense environ 140 applications. Les tableaux ci-dessous n'en retiennent qu'une trentaine, regroupées en catégories génériques ; aucun éditeur n'est nommé, et les valeurs sont des exemples à recaler sur le contexte de chaque établissement.

### Mode d'emploi

La cartographie est construite par la DSI, mais elle est validée par les propriétaires métier : c'est le chef de pôle, le directeur fonctionnel ou le pharmacien qui fixe la durée d'interruption tolérable, pas l'ingénieur système. Les besoins DICP et les objectifs de reprise sont recueillis en atelier, application par application, à partir de questions concrètes : « que se passe-t-il pour les patients si l'application est indisponible une heure, une journée, une semaine ? » ; « une erreur dans ses données peut-elle nuire à un patient ? ». L'analyse détaillée des critères figure au {{ch:dicp-risque}}.

La cartographie a une source de vérité unique, en général l'outil de gestion de configuration ou, à défaut, un tableur versionné, et une date de mise à jour sur chaque ligne. Elle est revue à chaque nouvelle application, changement d'hébergement, renouvellement de contrat et après chaque exercice de continuité. Elle est elle-même une information sensible : elle décrit les points faibles de l'établissement. Sa diffusion est restreinte, mais un exemplaire papier à jour se trouve dans le classeur de la cellule de crise ({{ch:cellule-de-crise}}).

### Échelles utilisées

| Niveau | Disponibilité | Intégrité | Confidentialité | Preuve |
|---|---|---|---|---|
| 1 | Arrêt d'une semaine tolérable | Erreur sans conséquence | Information interne | Aucune trace exigée |
| 2 | Arrêt de 24 à 72 h tolérable | Erreur détectable et corrigeable | Diffusion restreinte | Trace technique |
| 3 | Arrêt de 4 à 24 h tolérable | Erreur affectant la prise en charge | Données de santé | Trace nominative |
| 4 | Arrêt de moins de 4 h | Erreur grave pour le patient | Données de santé très sensibles | Trace probante, conservée |

Les besoins de disponibilité se traduisent en classes de reprise. Le RTO est le délai cible de reprise du service ; le RPO est la perte de données maximale admissible, mesurée en temps.

| Classe | RTO | RPO | Exemples |
|---|---|---|---|
| A — vitale | 4 h au plus | 15 min au plus | DPI, urgences, laboratoire, bloc |
| B — critique | 24 h au plus | 4 h au plus | Pharmacie, imagerie, messagerie |
| C — importante | 72 h au plus | 24 h au plus | Facturation, paie, achats |
| D — différable | Une semaine ou plus | 24 h au plus | Entrepôt de données, intranet |

### Domaines et applications génériques

| Domaine | Applications génériques | Propriétaire métier |
|---|---|---|
| Identité et mouvements | Gestion administrative du malade (GAM), serveur d'identités | Direction des finances, identitovigilance |
| Production de soins | DPI, prescription, plan de soins, dossier des urgences | Président de CME, direction des soins |
| Médico-technique | SGL, RIS, PACS, bloc et anesthésie, stérilisation | Chefs de pôle concernés |
| Pharmacie | Gestion des stocks, dispensation, traçabilité | Pharmacien gérant |
| Activité et facturation | Codage PMSI, facturation, recouvrement | DIM, direction des finances |
| Gestion | Finances, achats, GRH, paie, temps de travail | DAF, DRH |
| Communication et partage | Messagerie, MSSanté, DMP, portail patient | Direction générale, DSI |
| Pilotage | Entrepôt de données, décisionnel | DIM, contrôle de gestion |
| Technique et logistique | GMAO biomédicale et technique, GTB, brancardage | Biomédical, services techniques |
| Socle | Annuaire, SSO, réseau, virtualisation, sauvegarde, EAI | DSI |

### Criticité et objectifs de reprise

| Application | D-I-C-P | RTO | RPO | Classe |
|---|---|---|---|---|
| DPI et prescription | 4-4-4-4 | 4 h | 15 min | A |
| Dossier des urgences | 4-4-3-3 | 2 h | 15 min | A |
| GAM et identités | 4-4-3-3 | 4 h | 15 min | A |
| SGL | 4-4-3-3 | 4 h | 15 min | A |
| Bloc et anesthésie | 4-4-3-3 | 4 h | 15 min | A |
| Gestion de pharmacie | 3-4-3-3 | 8 h | 1 h | B |
| RIS | 3-3-3-2 | 8 h | 1 h | B |
| PACS | 3-4-3-2 | 8 h | 1 h | B |
| Traçabilité de stérilisation | 3-4-2-4 | 24 h | 1 h | B |
| Messagerie et MSSanté | 3-2-3-2 | 24 h | 4 h | B |
| Codage PMSI | 2-3-3-2 | 72 h | 24 h | C |
| Facturation | 2-3-3-3 | 72 h | 24 h | C |
| GRH et paie | 2-3-4-3 | 72 h | 24 h | C |
| Finances et achats | 2-3-2-3 | 72 h | 24 h | C |
| GMAO biomédicale | 2-3-1-2 | 72 h | 24 h | C |
| Entrepôt de données | 1-3-4-2 | 1 sem. | 24 h | D |

Deux nuances évitent les contresens. La criticité varie dans le temps : la paie passe de la classe C à une quasi-classe A dans les jours qui précèdent la clôture mensuelle, et la facturation devient pressante en fin d'exercice. La disponibilité n'est pas le seul critère : la traçabilité de stérilisation tolère une interruption de vingt-quatre heures grâce à un mode dégradé papier, mais elle exige une preuve de niveau 4, car elle doit démontrer pour chaque instrument le cycle qu'il a subi.

### Hébergement, données et interfaces

| Application | Hébergement | Données | Interfaces principales |
|---|---|---|---|
| DPI | Salle principale, réplication en salle secondaire | Santé, nominatives | GAM, SGL, RIS, pharmacie, DMP |
| SGL | Salle principale | Santé | GAM, DPI, automates |
| PACS | Archive chez un hébergeur HDS, cache local | Images, santé | Modalités, RIS, DPI |
| Bloc et anesthésie | Salle principale | Santé | GAM, DPI, dispositifs médicaux |
| GRH et paie | SaaS d'un éditeur, contrat à vérifier | Personnelles des agents | Finances, temps de travail |
| Facturation | Salle principale | Administratives, actes | GAM, PMSI, Assurance maladie |
| Messagerie | Infrastructure interne | Mixtes | MSSanté, annuaire |
| Entrepôt de données | Établissement support du GHT | Pseudonymisées | DPI, PMSI, SGL |

| Flux | Émetteur vers destinataire | Format | Supervision |
|---|---|---|---|
| Identités et mouvements | GAM vers DPI, SGL, RIS, pharmacie | HL7 v2 ADT | Rejets alertés sous 15 min |
| Demandes d'examens | DPI vers SGL et RIS | HL7 v2 | Accusés de réception |
| Résultats de biologie | SGL vers DPI | HL7 v2 ORU | Rejets alertés, astreinte |
| Images | Modalités vers PACS | DICOM | Files d'attente surveillées |
| Documents partagés | DPI vers DMP | CDA R2, IHE XDS | Bilan quotidien des échecs |
| Lettres de liaison | DPI vers MSSanté | Messagerie sécurisée | Accusés, retours en erreur |
| Actes à facturer | DPI et bloc vers facturation | Fichier ou HL7 | Contrôle quotidien des écarts |

Les formats et profils d'interopérabilité sont détaillés au {{ch:interoperabilite}}. Pour chaque flux, la colonne « Supervision » répond à une seule question : qui apprend qu'un message a été rejeté, et en combien de temps ? Un flux sans réponse claire est un risque clinique, même si l'interface est techniquement disponible.

### Socle technique transverse

Les applications reposent sur un socle commun que l'on oublie souvent de cartographier. Or une application ne peut pas redémarrer plus vite que les composants dont elle dépend.

| Composant | RTO exigé | Dépend de | Remarque |
|---|---|---|---|
| Énergie et climatisation | Immédiat | Groupe électrogène, cuves | Autonomie à mesurer en exercice |
| Réseau cœur et distribution | 2 h | Énergie | Liens inter-sites redondés |
| Stockage et virtualisation | 2 h | Réseau, énergie | Réplication entre salles |
| Annuaire, DNS, DHCP | 2 h | Virtualisation | Reconstruction documentée |
| SSO et authentification | 2 h | Annuaire | Procédure de contournement |
| Moteur d'intégration (EAI) | 2 h | Annuaire, virtualisation | Files rejouables |
| Sauvegarde | 2 h | Réseau, stockage dédié | Copie hors ligne isolée |
| Téléphonie IP | 1 h | Réseau, énergie | Postes analogiques de secours |

### Vérifier la cohérence et déduire l'ordre de redémarrage

La cartographie devient un outil de décision lorsqu'on l'interroge. Deux vérifications sont simples à automatiser : un composant ne doit jamais dépendre d'un autre dont le RTO est plus long que le sien, et l'ordre de redémarrage se déduit du graphe des dépendances. Le script suivant, limité à la bibliothèque standard, applique ces deux contrôles à un extrait de la cartographie du CHA.

```python
from graphlib import TopologicalSorter

# Extrait fictif du CHA : RTO en heures et dépendances directes.
Carto = dict[str, tuple[int, list[str]]]
CARTO: Carto = {
    "energie": (0, []),
    "reseau": (2, ["energie"]),
    "stockage": (2, ["energie"]),
    "virtualisation": (2, ["reseau", "stockage"]),
    "annuaire": (2, ["virtualisation"]),
    "sso": (8, ["annuaire"]),
    "eai": (2, ["virtualisation", "annuaire"]),
    "gam": (4, ["annuaire", "eai"]),
    "sgl": (4, ["gam", "eai"]),
    "dpi": (4, ["gam", "sso", "eai"]),
}


def incoherences(carto: Carto) -> list[str]:
    """Signale les dépendances dont le RTO dépasse celui du composant."""
    alertes = []
    for nom, (rto, deps) in carto.items():
        for dep in deps:
            if carto[dep][0] > rto:
                alertes.append(
                    f"{nom} (RTO {rto} h) dépend de {dep} (RTO {carto[dep][0]} h)"
                )
    return alertes


def vagues(carto: Carto) -> list[list[str]]:
    """Regroupe les composants redémarrables en parallèle, vague par vague."""
    ts = TopologicalSorter({nom: set(deps) for nom, (_, deps) in carto.items()})
    ts.prepare()
    resultat = []
    while ts.is_active():
        prets = sorted(ts.get_ready())
        resultat.append(prets)
        ts.done(*prets)
    return resultat


for alerte in incoherences(CARTO):
    print("Incohérence :", alerte)
for numero, vague in enumerate(vagues(CARTO), start=1):
    print(f"Vague {numero} : {', '.join(vague)}")
```

```text
Incohérence : dpi (RTO 4 h) dépend de sso (RTO 8 h)
Vague 1 : energie
Vague 2 : reseau, stockage
Vague 3 : virtualisation
Vague 4 : annuaire
Vague 5 : eai, sso
Vague 6 : gam
Vague 7 : dpi, sgl
```

L'incohérence détectée est typique : le SSO a été installé après le DPI, par un autre projet, et classé sans référence aux applications qui en dépendent. Deux réponses sont possibles : relever l'exigence de reprise du SSO, ou documenter une procédure de connexion directe au DPI en cas de panne du SSO, avec des comptes d'urgence sous enveloppe scellée. Les vagues de redémarrage alimentent directement le plan de reprise et les priorités de restauration ({{ch:sauvegarde-restauration}}).

### Variante pour un établissement de santé mentale

**Scénario fictif — Mangot-Vulcin.** Pour un établissement public de santé mentale, la cartographie conserve le même socle, mais les domaines de production de soins changent de nature. Les applications ci-dessous sont des catégories génériques imaginées pour l'exercice ; elles ne décrivent pas le système d'information réel du CHMD.

| Application générique | D-I-C-P | Classe | Point d'attention |
|---|---|---|---|
| DPI de psychiatrie | 3-4-4-4 | A | Confidentialité renforcée des notes |
| Suivi des soins sans consentement | 3-4-4-4 | A | Échéances légales, certificats, juge |
| Registre d'isolement et de contention | 3-4-4-4 | A | Traçabilité exigée par les textes |
| Agendas des CMP et CATTP | 3-3-3-2 | B | Multi-sites, liaisons inter-sites |
| Mobilité des équipes mobiles | 3-3-4-3 | B | Terminaux chiffrés, mode hors connexion |
| Recueil RIM-P | 2-3-3-2 | C | Exhaustivité et délais de transmission |

La criticité d'un module de suivi des soins sans consentement ne tient pas à la durée d'interruption tolérable au sens strict, mais aux échéances juridiques qu'il permet de respecter : une indisponibilité de quelques jours peut faire manquer un délai de saisine du juge. Le mode dégradé doit donc comporter un échéancier papier des mesures en cours, imprimé chaque jour ou chaque semaine.

### Modèle de fiche détaillée

Chaque ligne des tableaux renvoie à une fiche détaillée, tenue par le référent applicatif et revue au moins une fois par an.

```yaml
application: "Dossier patient informatisé (DPI)"
domaine: "Production de soins"
proprietaire_metier: "Président de CME (délégué : chef de pôle médecine)"
referent_technique: "Ingénieur d'applications cliniques"
besoins_dicp: {D: 4, I: 4, C: 4, P: 4}
classe_reprise: {rto_h: 4, rpo_min: 15}
hebergement: "Salle principale, réplication synchrone en salle secondaire"
donnees: ["santé", "identité", "prescriptions", "comptes rendus"]
dependances: ["annuaire", "sso", "eai", "gam", "stockage"]
mode_degrade: "Classeurs de prescription papier ; consultation de secours"
derniere_restauration_testee: "2026-10-14"
fin_de_support_editeur: "2029-12"
risques_ouverts: ["R-12 : dépendance SSO", "R-27 : réplication non testée"]
```

### Erreurs fréquentes

- **Cartographier sans les métiers** — des RTO fixés par la DSI reflètent ce que l'infrastructure sait faire, pas ce dont les soins ont besoin.
- **Oublier le socle et la technique** — la GTB qui pilote la climatisation des salles serveurs, l'horloge de référence ou l'impression sont souvent absentes de la cartographie.
- **Tout classer vital** — si soixante applications sont en classe A, aucune ne l'est ; la classe A doit rester rare pour orienter réellement les restaurations.
- **Figer le document** — une cartographie sans date de mise à jour par ligne est fausse au bout de six mois.
- **Ignorer les données hors applications** — tableurs critiques, bases locales et partages réseau portent parfois des informations vitales sans propriétaire.
- **Diffuser largement** — publier la cartographie sur l'intranet revient à offrir à un attaquant la carte des points faibles.

#### Liste de contrôle avant validation

- [ ] Chaque application a un propriétaire métier qui a validé ses besoins DICP et sa classe de reprise.
- [ ] Les dépendances vers le socle sont renseignées et leur cohérence de RTO est vérifiée.
- [ ] Chaque flux critique a un responsable de supervision et un délai de détection des rejets.
- [ ] L'ordre de redémarrage est déduit de la cartographie et intégré au plan de reprise.
- [ ] La date de dernière restauration testée figure sur chaque application de classe A et B.
- [ ] Un exemplaire papier daté se trouve dans le classeur de crise.
