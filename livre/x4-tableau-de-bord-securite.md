## Exemple de tableau de bord sécurité

Cette annexe propose un tableau de bord de la sécurité du SI organisé en trois étages, chacun destiné à une instance : le comité opérationnel, le comité de sécurité et la direction. Pour chaque indicateur, elle donne la définition, la formule, la source, la fréquence et une cible indicative ; le destinataire est celui de l'étage. Elle se termine par un exemple rempli, fictif, et par un petit script de calcul des statuts. Les principes généraux de construction d'un indicateur sont exposés au {{ch:donnees-pilotage}}, la place du tableau de bord dans le système de management au {{ch:smsi}} et le rôle des instances au {{ch:rssi-organisation}}.

### Principes de construction

Un tableau de bord de sécurité n'a qu'une raison d'être : provoquer une décision. Chaque indicateur doit donc permettre à son destinataire de constater un écart et d'agir, sans quoi il relève du rapport d'activité. Trois règles en découlent. D'abord, chaque étage ne reçoit que ce qu'il peut décider : le comité opérationnel corrige, le comité de sécurité arbitre entre actions et moyens, la direction accepte des risques et fixe une trajectoire. Ensuite, le nombre d'indicateurs reste limité, entre six et dix par étage ; au-delà, personne ne lit. Enfin, les indicateurs de résultat, qui mesurent une capacité démontrée, comme une restauration réussie dans le délai, priment sur les indicateurs de moyens, comme un nombre de jours de formation.

Les données proviennent autant que possible des outils, extraites automatiquement : console de gestion des correctifs, console EDR, logiciel de sauvegarde, annuaire, SIEM, outil de tickets. Une extraction manuelle mensuelle de vingt indicateurs mobilise un ingénieur pendant plusieurs jours et produit des chiffres dont personne ne peut reconstituer le calcul. Chaque indicateur affiche sa tendance sur au moins quatre périodes, car une valeur isolée ne dit rien de la trajectoire.

| Rubrique | Contenu attendu |
|---|---|
| Définition | Ce que l'indicateur mesure, en une phrase |
| Formule | Numérateur, dénominateur, exclusions |
| Source | Outil ou registre, mode d'extraction |
| Fréquence | Calcul et présentation |
| Cible et seuil d'alerte | Valeur visée, valeur qui déclenche une action |
| Destinataire | Instance qui décide |
| Responsable | Personne qui calcule et commente |
| Limites | Biais connus, périmètre non couvert |

### Indicateurs du comité opérationnel

Le comité opérationnel réunit chaque mois le RSSI, le DSI ou son adjoint, les responsables d'exploitation et, le cas échéant, le prestataire de surveillance. Ses indicateurs portent sur l'hygiène quotidienne du parc et des comptes ({{ch:securisation-parc}}).

| Indicateur | Formule | Source | Fréquence | Cible |
|---|---|---|---|---|
| Correctifs critiques appliqués | Équipements à jour sous 30 j / équipements gérés | Console de correctifs | Mensuelle | 95 % ou plus |
| Vulnérabilités critiques exposées | Vulnérabilités ouvertes depuis plus de 7 j sur systèmes exposés | Scanner, alertes CERT | Hebdomadaire | 0 |
| Couverture EDR | Équipements avec agent actif / équipements inventoriés | Console EDR, inventaire | Mensuelle | 98 % ou plus |
| Sauvegardes réussies | Travaux réussis / travaux planifiés, classes A et B | Logiciel de sauvegarde | Quotidienne | 99 % ou plus |
| Comptes de départ actifs | Comptes actifs d'agents partis depuis plus d'un jour ouvré | Rapprochement RH et annuaire | Mensuelle | 0 |
| Comptes inactifs | Comptes nominatifs sans connexion depuis 90 j / comptes nominatifs | Annuaire | Mensuelle | Moins de 2 % |
| Alertes traitées dans le délai | Alertes critiques qualifiées sous 4 h / alertes critiques | SIEM, SOC | Mensuelle | 95 % ou plus |
| Systèmes hors support | Systèmes en fin de support non isolés | Gestion de configuration | Mensuelle | En baisse |
| Signalements d'hameçonnage | Messages suspects signalés par les agents | Boîte de signalement | Mensuelle | En hausse |

Le dernier indicateur se lit à l'envers de l'intuition : une hausse des signalements traduit une vigilance accrue, pas une hausse des attaques. Le taux de clic lors des campagnes simulées peut le compléter, mais il ne doit jamais servir à désigner des agents.

### Indicateurs du comité de sécurité

Le comité de sécurité se réunit chaque trimestre autour d'un membre de la direction, avec le DSI, le RSSI, le DPO, le médecin DIM, la direction des soins et l'ingénierie biomédicale. Ses indicateurs mesurent l'avancement des plans et la tenue des engagements de contrôle ({{ch:iam}}, {{ch:audits-conformite}}).

| Indicateur | Formule | Source | Fréquence | Cible |
|---|---|---|---|---|
| Plan de traitement des risques | Actions soldées à l'échéance / actions échues | Registre des risques | Trimestrielle | 80 % ou plus |
| Authentification multifacteur | Comptes à privilèges et accès distants protégés / total | Annuaire, VPN, bastion | Trimestrielle | 100 % |
| Recertification des droits | Applications A et B revues dans l'année / applications A et B | Outil IAM, comptes rendus | Trimestrielle | 100 % par an |
| Tests de restauration | Restaurations réussies / restaurations planifiées | Procès-verbaux de test | Trimestrielle | 100 % |
| Écarts d'audit en retard | Non-conformités ouvertes au-delà de l'échéance | Plan d'audit | Trimestrielle | 0 majeure |
| Contrôles d'accès aux dossiers | Campagnes réalisées / prévues ; anomalies confirmées | Journaux du DPI | Trimestrielle | 100 % des campagnes |
| Sensibilisation | Agents formés dans l'année / effectif | Plateforme de formation | Trimestrielle | 80 % ou plus |
| Incidents de sécurité | Nombre par catégorie et gravité ; délai médian de clôture | Outil de tickets | Trimestrielle | Suivi de tendance |
| Contrats critiques encadrés | Contrats avec clauses de sécurité / contrats critiques | Achats, juridique | Semestrielle | 100 % au renouvellement |

### Indicateurs de direction

La direction reçoit, deux fois par an et lors de la revue annuelle, une page unique. Ses indicateurs traduisent la sécurité en capacité de soigner et en risques acceptés, dans un vocabulaire qui n'exige aucune compétence technique ({{ch:modeles-maturite}}).

| Indicateur | Formule | Source | Fréquence | Cible |
|---|---|---|---|---|
| Risques majeurs non acceptés | Risques résiduels élevés sans décision formelle | Registre des risques | Semestrielle | 0 |
| Reprise démontrée | Applications A restaurées dans leur RTO lors d'un test / applications A | Exercices, procès-verbaux | Annuelle | 100 % |
| Exercice de crise | Exercices réalisés ; actions de retour d'expérience soldées | Comptes rendus | Annuelle | 1 par an ; 80 % soldées |
| Incidents significatifs | Incidents ayant affecté les soins ; signalements ARS, CERT Santé, CNIL | Main courante, registre | Semestrielle | Suivi commenté |
| Maturité par thème | Niveau de 0 à 4 sur huit thèmes | Auto-évaluation, audit | Annuelle | Un niveau gagné sur les priorités |
| Effort budgétaire | Budget sécurité / budget SI | Comptabilité analytique | Annuelle | Trajectoire votée |
| Exigences nationales | Indicateurs exigés par les programmes en vigueur | Plateformes de suivi | Semestrielle | Conformité aux échéances |

La part du budget SI consacrée à la sécurité est souvent recommandée entre 5 et 10 % ; cet ordre de grandeur indicatif sert à situer l'effort, pas à le fixer. Les indicateurs exigés par les programmes nationaux, comme le programme CaRE, évoluent d'une campagne à l'autre et sont à recaler sur les instructions en vigueur. Les échelles de risque utilisées pour le premier indicateur sont proposées en annexe ({{ch:metriques-risques}}).

> **NOTE** — Présentez toujours un indicateur de direction avec la décision attendue : « accepter ce risque jusqu'en juin », « financer un second environnement de test », « arbitrer entre deux projets ». Un tableau de bord sans demande explicite est lu, approuvé et oublié.

### Exemple rempli

**Scénario fictif.** Tableau de bord présenté au comité de sécurité du Centre hospitalier des Alizés pour le troisième trimestre 2026. Les valeurs sont inventées pour l'exercice.

| Indicateur | Valeur | Cible | Tendance | Statut |
|---|---|---|---|---|
| Correctifs critiques sous 30 j | 91 % | 95 % | En hausse | Orange |
| Vulnérabilités critiques exposées | 2 | 0 | Stable | Rouge |
| Couverture EDR des serveurs | 99,4 % | 98 % | Stable | Vert |
| Sauvegardes réussies, classes A et B | 99,2 % | 99 % | Stable | Vert |
| Tests de restauration | 60 % | 100 % | En baisse | Rouge |
| Comptes de départ actifs | 7 | 0 | En hausse | Rouge |
| MFA comptes à privilèges et accès distants | 88 % | 100 % | En hausse | Orange |
| Agents sensibilisés dans l'année | 64 % | 80 % | En hausse | Orange |
| Plan de traitement des risques | 72 % | 80 % | Stable | Orange |
| Applications A à reprise démontrée | 3 sur 5 | 5 sur 5 | Stable | Rouge |

Le commentaire du RSSI tient en quelques lignes et se termine par des demandes de décision. Les tests de restauration ont reculé parce que l'environnement de test a été mobilisé par la migration du DPI : le comité doit arbitrer entre décaler un jalon de migration et financer un espace de restauration dédié. Les sept comptes de départ encore actifs concernent des intérimaires et des internes dont les fins de contrat ne remontent pas automatiquement à l'annuaire ; une action est confiée à la DRH et à la DSI pour étendre le flux d'identités. Les 12 % de comptes privilégiés sans MFA correspondent à la télémaintenance de trois éditeurs ; le comité est invité à imposer le passage par le bastion lors des renouvellements de contrats. Les deux vulnérabilités exposées attendent un correctif éditeur : le risque résiduel est présenté pour acceptation temporaire, avec une mesure de filtrage compensatoire.

### Calculer les statuts

Le calcul des statuts doit être reproductible et tenir compte du sens de chaque indicateur : pour certains, une hausse est favorable, pour d'autres, elle est défavorable. Un dénominateur nul ou inconnu doit produire un statut « non calculé », jamais un 100 % flatteur. Le script suivant illustre ces règles avec la bibliothèque standard.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Indicateur:
    nom: str
    valeur: float | None
    cible: float
    alerte: float
    hausse_favorable: bool = True


def taux(numerateur: int, denominateur: int) -> float | None:
    """Taux en pourcentage ; None si le périmètre est vide ou inconnu."""
    if denominateur <= 0:
        return None
    return round(100 * numerateur / denominateur, 1)


def statut(ind: Indicateur) -> str:
    """Compare la valeur à la cible puis au seuil d'alerte, dans le bon sens."""
    if ind.valeur is None:
        return "NON CALCULÉ"
    sens = 1 if ind.hausse_favorable else -1
    if sens * (ind.valeur - ind.cible) >= 0:
        return "VERT"
    if sens * (ind.valeur - ind.alerte) >= 0:
        return "ORANGE"
    return "ROUGE"


T3_2026 = [
    Indicateur("Correctifs critiques sous 30 j (%)", taux(2_412, 2_650), 95, 85),
    Indicateur("Couverture EDR serveurs (%)", taux(318, 320), 98, 95),
    Indicateur("Restaurations testées (%)", taux(6, 10), 100, 80),
    Indicateur("Comptes de départ actifs", 7, 0, 3, hausse_favorable=False),
    Indicateur("Couverture EDR biomédical (%)", taux(0, 0), 90, 70),
]
for ind in T3_2026:
    print(f"{statut(ind):<12} {ind.valeur!s:>6}  {ind.nom}")
```

```text
ORANGE         91.0  Correctifs critiques sous 30 j (%)
VERT           99.4  Couverture EDR serveurs (%)
ROUGE          60.0  Restaurations testées (%)
ROUGE             7  Comptes de départ actifs
NON CALCULÉ    None  Couverture EDR biomédical (%)
```

La dernière ligne est la plus instructive : faute d'inventaire des postes biomédicaux, la couverture ne peut pas être calculée. C'est une information à part entière, qui doit figurer au tableau de bord plutôt que disparaître.

### Erreurs fréquentes

- **Le tableau pastèque** — vert à l'extérieur, rouge à l'intérieur : des indicateurs de moyens tous au vert masquent une incapacité à restaurer.
- **Le dénominateur flottant** — une couverture EDR de 100 % sur un parc mal inventorié ne prouve rien ; l'inventaire est un indicateur préalable.
- **La cible devenue objectif** — lorsqu'une mesure devient un objectif, elle cesse d'être une bonne mesure ; un taux de correctifs peut s'améliorer en excluant discrètement les serveurs difficiles.
- **L'agrégat trompeur** — une moyenne d'établissement masque le pôle ou le site qui décroche ; conservez la ventilation par périmètre.
- **L'indicateur orphelin** — sans responsable nommé pour le calculer et le commenter, il disparaît au premier départ.
- **La sanction individuelle** — utiliser le taux de clic d'une campagne d'hameçonnage pour sanctionner des agents détruit la culture de signalement.

> **ATTENTION** — Les indicateurs fondés sur les journaux d'accès ou les comportements des agents relèvent de traitements de données personnelles : finalité, information des agents, durée de conservation et accès doivent être définis avec le DPO avant leur mise en place.

### Liste de contrôle

- [ ] Chaque indicateur a une fiche complète : définition, formule, source, fréquence, cible, seuil, destinataire, responsable.
- [ ] Chaque instance reçoit au plus dix indicateurs, adaptés aux décisions qu'elle peut prendre.
- [ ] Les indicateurs de résultat, dont la reprise démontrée, figurent à chaque étage.
- [ ] Les extractions sont automatisées ou, à défaut, documentées et reproductibles.
- [ ] Les tendances sont affichées sur au moins quatre périodes.
- [ ] Chaque présentation à la direction se termine par des décisions explicitement demandées.
- [ ] Les indicateurs sont revus chaque année et retirés lorsqu'ils ne servent plus de décision.
