## Évaluer la maturité et améliorer dans la durée

Un système d'information hospitalier ne s'améliore pas par projets successifs, mais par une boucle continue : observer, mesurer, corriger, vérifier. Ce chapitre décrit les outils de cette boucle, appliqués au cas fictif de Mangot-Vulcin : une évaluation de maturité fondée sur des preuves observables plutôt que sur des déclarations, un programme proportionné d'audits, de contrôles et de revues, des retours d'expérience menés dans un esprit de culture juste, une revue annuelle du portefeuille et des indicateurs qui mesurent des résultats plutôt que des activités. L'enjeu est double. Il s'agit d'abord de savoir où l'on en est réellement, ce qui suppose d'accepter de mauvaises nouvelles. Il s'agit ensuite d'éviter que l'évaluation devienne une fin en soi, productrice de scores, de tableaux et de rapports sans effet sur le soin ni sur la sécurité.

### Ce que mesure un modèle de maturité, et ce qu'il ne mesure pas

Un modèle de maturité aide à choisir la prochaine étape. Il décrit, pour un thème donné, des paliers successifs de capacité, du geste isolé dépendant d'une personne à la pratique pilotée et améliorée. Son intérêt est de rendre la progression lisible et de hiérarchiser les efforts : passer de l'absence de procédure à une procédure connue rapporte souvent plus que perfectionner ce qui fonctionne déjà. Les grands référentiels — niveaux de capacité de COBIT, paliers du NIST CSF, modèles propres au secteur de la santé — sont présentés au {{ch:modeles-maturite}} ; ce chapitre s'attache à leur usage dans la durée.

Un modèle de maturité ne mesure ni la compétence des personnes, ni la qualité des soins, ni la sécurité effective à un instant donné. Il ne constitue pas un classement des services ou des établissements, et il perd sa valeur dès qu'il le devient : un service jugé sur son score apprend à produire le score. La loi de Goodhart s'applique pleinement — lorsqu'une mesure devient un objectif, elle cesse d'être une bonne mesure. L'évaluation doit donc rester un outil de pilotage interne, partagé avec les équipes évaluées, et non un instrument de comparaison ou de sanction.

> **NOTE** — Une note globale de maturité masque presque toujours un risque important. Un établissement peut afficher un niveau moyen satisfaisant avec une documentation exemplaire et une restauration qui échoue. Conservez la maturité thème par thème, avec ses preuves, et présentez en priorité les thèmes les plus faibles.

### Une maturité observable, thème par thème

#### Cinq niveaux décrits par des preuves

Chaque niveau se définit par ce qu'un observateur extérieur peut constater, et non par l'intention ou la conviction des équipes. Le tableau suivant reprend l'échelle utilisée dans ce livre, avec un exemple de preuve pour le thème de la restauration des sauvegardes.

| Niveau | Description observable | Preuve typique pour la restauration |
|---|---|---|
| 0 — inconnu | Périmètre, responsable ou preuve absents | Personne ne sait si un test a eu lieu |
| 1 — réactif | Pratique dépendant des personnes | Restauration faite lors d'un incident |
| 2 — défini | Règles, responsables, procédures | Procédure écrite, responsable nommé |
| 3 — maîtrisé | Contrôles, indicateurs, exercices | Tests périodiques réussis, écarts traités |
| 4 — amélioré | Tendances analysées, apprentissage | Délais en baisse, procédure ajustée |

Les thèmes évalués couvrent le SIH et sa sécurité sans les séparer : gestion des accès et habilitations, sauvegarde et restauration, identitovigilance, flux et interfaces, fournisseurs et contrats, formation, gestion des incidents, conduite des changements, journalisation et revue des traces, détection, continuité d'activité. Une douzaine de thèmes suffit ; au-delà, l'évaluation devient un audit complet et perd sa légèreté.

#### Règles de cotation

Quatre règles rendent la cotation robuste. La dernière preuve fait foi : un test réussi l'an dernier ne compense pas un échec ce trimestre. Une preuve se périme : un test de restauration vaut quelques mois, un exercice de crise environ un an, une revue des habilitations six mois. La couverture compte : une pratique n'atteint le niveau maîtrisé que si elle s'applique à tous les sites et équipes de son périmètre, ambulatoire et médico-social compris. Enfin, un échec plafonne le niveau, quelle que soit la qualité de la documentation. Ces règles s'automatisent simplement, ce qui évite les discussions de complaisance.

```python
from dataclasses import dataclass
from datetime import date

VALIDITE_JOURS = {"restauration": 120, "habilitations": 200, "exercice": 400}


@dataclass(frozen=True)
class Preuve:
    theme: str
    niveau: int
    date_preuve: date
    reussie: bool
    sites_couverts: int


def niveau_retenu(preuves: list[Preuve], theme: str, sites: int, jour: date) -> int:
    candidates = [p for p in preuves if p.theme == theme]
    if not candidates:
        return 0
    derniere = max(candidates, key=lambda p: p.date_preuve)
    if not derniere.reussie:
        return 1
    if (jour - derniere.date_preuve).days > VALIDITE_JOURS.get(theme, 365):
        return min(derniere.niveau, 1)
    if derniere.sites_couverts < sites:
        return min(derniere.niveau, 2)
    return derniere.niveau


if __name__ == "__main__":
    preuves = [
        Preuve("restauration", 3, date(2026, 2, 10), True, 3),
        Preuve("restauration", 3, date(2026, 9, 15), False, 3),
        Preuve("habilitations", 3, date(2026, 6, 30), True, 2),
        Preuve("exercice", 4, date(2025, 3, 1), True, 3),
        Preuve("identitovigilance", 2, date(2026, 10, 1), True, 3),
    ]
    for theme in ("restauration", "habilitations", "exercice", "identitovigilance"):
        print(theme, niveau_retenu(preuves, theme, 3, date(2026, 12, 1)))
```

Les durées de validité sont des conventions locales, à fixer selon la criticité ; l'important est qu'elles soient écrites avant l'évaluation et non ajustées après.

**Scénario fictif — Mangot-Vulcin.** Lors de sa première autoévaluation, l'équipe déclare un niveau 3 sur la plupart des thèmes, documents à l'appui. L'application des règles de cotation modifie sensiblement le tableau. La restauration retombe au niveau 1, car le dernier test a échoué ; les habilitations plafonnent au niveau 2, car la revue n'a couvert que deux sites sur trois ; l'exercice de crise retombe au niveau 1, car le dernier date de près de deux ans. Loin de décourager l'équipe, ce résultat oriente le plan de l'année : trois actions précises remplacent un objectif vague d'« amélioration de la sécurité ».

| Thème | Niveau déclaré | Niveau retenu | Raison |
|---|---|---|---|
| Restauration | 3 | 1 | Dernier test en échec |
| Habilitations | 3 | 2 | Deux sites sur trois revus |
| Exercice de crise | 4 | 1 | Preuve trop ancienne |
| Identitovigilance | 2 | 2 | Indicateurs suivis |
| Flux et interfaces | 2 | 1 | Rejets non supervisés |

### Audit, contrôle et revue

#### Trois niveaux de maîtrise

L'assurance qu'une pratique fonctionne provient de trois niveaux complémentaires. Les équipes opérationnelles pratiquent l'autocontrôle : le cadre vérifie les droits de son unité, l'exploitant contrôle ses sauvegardes chaque matin. Les fonctions de contrôle — RSSI, qualité et gestion des risques, identitovigilance, DPO — vérifient par échantillonnage et consolident. L'audit, interne ou externe, apporte un regard indépendant : audit de sécurité par un prestataire qualifié, contrôles généraux informatiques de la certification des comptes, visite de certification de la Haute Autorité de santé. Chaque niveau a sa valeur ; aucun ne remplace les autres, et les multiplier sans coordination épuise les équipes sans gain de connaissance.

#### Un programme proportionné

Le programme de contrôle est annuel, publié et proportionné aux risques. Il précise pour chaque contrôle sa fréquence, son échantillon, son responsable et la preuve qu'il produit ; le {{ch:audits-conformite}} détaille la conduite des audits eux-mêmes.

| Contrôle | Fréquence indicative | Responsable | Preuve produite |
|---|---|---|---|
| Revue des habilitations | Semestrielle | Cadres, RSSI | Liste signée, retraits faits |
| Comptes inactifs et départs | Mensuelle | DSI | Rapport, comptes désactivés |
| Test de restauration critique | Trimestrielle | Production | Procès-verbal chronométré |
| Revue ciblée des traces d'accès | Mensuelle | Référent désigné | Registre des alertes traitées |
| Contrats et certifications | Annuelle | Achats, RSSI | Échéancier à jour |
| Validation des indicateurs | Annuelle | DIM, qualité | Fiches indicateurs relues |
| Exercice de continuité ou de crise | Annuelle | Direction | Retour d'expérience, actions |
| Audit externe de sécurité | Tous les 2 à 3 ans | Direction, RSSI | Rapport, plan de traitement |

> **ATTENTION** — Les contrôles portant sur l'activité des agents — revue des traces, contrôle de l'usage des outils — doivent respecter le droit applicable : information préalable des personnes, finalités définies, proportionnalité, consultation des instances représentatives du personnel compétentes. Dans la fonction publique hospitalière, le statut des agents s'ajoute ou se substitue au Code du travail ; la charte informatique et la procédure de contrôle sont à valider avec la direction des ressources humaines et le DPO.

#### Traiter les écarts jusqu'à la preuve

Toute anomalie constatée donne lieu à une analyse de cause, une action, un responsable et une date. La clôture repose sur une preuve de correction et, quand c'est pertinent, sur un nouveau test : une restauration qui avait échoué n'est close qu'après une restauration réussie. Les actions vagues sont refusées. « Sensibiliser les équipes » ne constitue pas une action tant que le public, le contenu, le canal, la date, le responsable et la mesure d'effet ne sont pas précisés. Le suivi des actions est présenté aux instances avec leur ancienneté : une action ouverte depuis plus d'un an est un risque accepté de fait, qui doit être soit traité, soit accepté formellement par la personne compétente.

### Les retours d'expérience

#### Une méthode d'analyse systémique

Après un incident, un presque-incident ou un exercice, le retour d'expérience reconstitue la chronologie, les informations dont disposait chaque acteur au moment de ses décisions, les dépendances techniques et organisationnelles, les contrôles qui ont fonctionné et ceux qui ont échoué. Il distingue la cause immédiate, les facteurs contributifs et les faiblesses systémiques. Les établissements de santé disposent déjà de méthodes éprouvées dans la gestion des risques associés aux soins — comités de retour d'expérience, revues de morbidité et de mortalité, analyses de type ALARM — qui s'appliquent sans difficulté aux incidents numériques. Les actions qui en découlent peuvent relever de la technique, du processus, du contrat, de la formation ou de la gouvernance ; un retour d'expérience qui ne produit que des actions techniques a souvent manqué l'essentiel.

#### Une culture juste

Le retour d'expérience n'est possible que si les personnes signalent leurs erreurs. La culture juste distingue trois situations : l'erreur humaine, qui appelle un soutien et une correction du système ; le comportement à risque, souvent né d'un contournement devenu habituel, qui appelle un accompagnement et une révision des règles ; l'imprudence délibérée, seule à justifier une réponse disciplinaire. Un agent qui signale avoir cliqué sur un lien d'hameçonnage rend un service à l'établissement : le sanctionner garantit que le suivant se taira. La règle doit être écrite, connue et appliquée avec constance par l'encadrement.

> **ASTUCE** — Fixez un délai court entre l'événement et le retour d'expérience, deux à trois semaines au plus : au-delà, les mémoires se reconstruisent et les journaux techniques peuvent avoir été purgés. Conservez dès le premier jour les traces utiles à l'analyse, dans le respect de leur durée de conservation.

**Scénario fictif — Mangot-Vulcin.** Une secrétaire d'un CMP saisit ses identifiants sur une fausse page de messagerie. Trois heures plus tard, une alerte signale une connexion depuis l'étranger ; le compte est bloqué, et l'agent, contacté, confirme spontanément son erreur. Le retour d'expérience montre que la messagerie web de ce site n'était pas couverte par l'authentification multifacteur, en vertu d'une exception accordée deux ans plus tôt pour un problème de compatibilité depuis longtemps résolu, et jamais revue. La cause immédiate est le clic ; la faiblesse systémique est l'absence de revue des exceptions. Trois actions en découlent : suppression de l'exception, date d'expiration obligatoire pour toute exception future, et remerciement public, anonymisé, du signalement rapide, présenté en réunion d'encadrement comme un comportement à reproduire. Le partage du retour d'expérience omet les détails techniques exploitables, diffusés au seul cercle restreint qui doit les connaître.

### Revue annuelle du portefeuille

Une fois par an, chaque service du portefeuille applicatif et technique est passé en revue. La revue vérifie qu'il a un propriétaire, une stratégie de maintenance, un financement, un niveau de criticité, des exigences de continuité, un support, une date de fin de support connue et un plan de sortie. Elle examine les évolutions réglementaires, les changements d'activité, les changements de fournisseurs, les besoins de compétences et les risques émergents. Les projets sont re-priorisés lorsque leurs hypothèses initiales ont changé ; le schéma directeur, présenté au {{ch:trajectoire-schema-directeur}}, est ajusté en conséquence au lieu d'être figé.

La revue est aussi le moment de retirer ce qui n'apporte plus de valeur. Une application conservée « au cas où » coûte en licences, en correctifs et en surface d'attaque ; son décommissionnement suppose cependant de traiter ses données selon les règles d'archivage et les durées de conservation, comme l'explique le {{ch:archivage}}. Les tableurs critiques, les outils installés par un service et les abonnements en ligne non déclarés sont recherchés à cette occasion : ils font partie du système d'information, qu'on le veuille ou non.

### Des indicateurs de résultat plutôt que d'activité

Un indicateur d'activité mesure ce que l'on fait ; un indicateur de résultat mesure ce que cela change. Les deux sont utiles, mais seuls les seconds disent si l'établissement est mieux protégé ou mieux servi. Le nombre de sessions de sensibilisation ne dit rien de la vigilance des agents ; la part des hameçonnages signalés et le délai de signalement en disent davantage.

| Domaine | Indicateur d'activité | Indicateur de résultat |
|---|---|---|
| Sensibilisation | Sessions réalisées | Part des hameçonnages signalés |
| Sauvegarde | Sauvegardes réussies | Délai de restauration observé |
| Habilitations | Revues lancées | Comptes de partants actifs |
| Correctifs | Correctifs déployés | Délai de correction des failles critiques |
| Traces | Journaux collectés | Alertes traitées dans le délai |
| Identité | Contrôles réalisés | Taux de doublons créés |
| Flux | Messages émis | Rejets non traités à 48 h |

Les indicateurs de résultat ont leurs pièges. Les petits effectifs d'un établissement de santé mentale rendent les variations trompeuses : deux incidents au lieu d'un ne font pas une dégradation. Certains indicateurs punissent la transparence : une hausse des signalements traduit souvent une meilleure vigilance, non une menace accrue. Chaque fiche indicateur doit donc préciser son interprétation attendue et ses limites. L'annexe {{ch:tableau-de-bord-securite}} propose un tableau de bord complet, avec définitions, sources et destinataires.

### Le rythme de l'amélioration

L'amélioration continue repose sur un calendrier connu, inscrit dans les instances existantes plutôt que dans des comités supplémentaires. Le système de management de la sécurité, décrit au {{ch:smsi}}, fournit le cadre ; le programme d'amélioration de la qualité et de la sécurité des soins de l'établissement fournit le point d'ancrage institutionnel.

| Rythme | Instance | Objet principal |
|---|---|---|
| Mensuel | Comité opérationnel de sécurité | Alertes, incidents, actions en retard |
| Trimestriel | Comité de sécurité et comité SI | Tableau de bord, risques, arbitrages |
| Semestriel | Encadrement des pôles | Revue des habilitations, retours d'expérience |
| Annuel | Directoire, revue de direction | Maturité, portefeuille, budget, programme d'audit |

Le cycle annuel s'articule avec les échéances externes : certification de la Haute Autorité de santé, contrôles de la certification des comptes, éventuelles inspections, renouvellement des contrats. Les preuves produites pour l'amélioration interne servent aussi à ces échéances ; l'inverse n'est pas vrai, car une preuve produite pour un auditeur est souvent trop tardive pour améliorer quoi que ce soit.

### Erreurs fréquentes

- **Le score pour le score** — l'évaluation devient un exercice de communication ; les niveaux montent, les incidents aussi.
- **La documentation contre le test** — une procédure exemplaire jamais exercée est cotée comme une pratique maîtrisée.
- **Le périmètre oublié** — l'évaluation porte sur le site principal et ignore l'ambulatoire, les équipes mobiles et le médico-social.
- **Le retour d'expérience sans suite** — le compte rendu est rédigé, les actions ne sont jamais vérifiées ; le même incident se reproduit.
- **La recherche du coupable** — une sanction pour une erreur signalée tarit les signalements pour des années.
- **L'empilement des audits** — plusieurs audits sur le même sujet, sans coordination, mobilisent les équipes sans apporter de connaissance nouvelle.

Avant la revue annuelle, la liste suivante permet de vérifier que la boucle d'amélioration fonctionne réellement.

- [ ] La maturité est présentée thème par thème, avec la date et la nature de chaque preuve.
- [ ] Chaque thème coté au niveau 3 ou plus a fait l'objet d'un test réussi dans sa période de validité.
- [ ] Le programme de contrôle de l'année a été réalisé ou ses écarts expliqués.
- [ ] Toutes les actions de plus d'un an sont traitées ou acceptées formellement.
- [ ] Chaque incident significatif a donné lieu à un retour d'expérience dans les trois semaines.
- [ ] Chaque service du portefeuille a un propriétaire, un financement et un plan de sortie.
- [ ] Les indicateurs présentés comprennent au moins autant d'indicateurs de résultat que d'activité.

### En résumé

- Un modèle de maturité sert à choisir la prochaine étape ; il ne classe ni les personnes ni les services, et perd sa valeur dès qu'il devient un objectif.
- La maturité se cote thème par thème, sur preuves datées, avec des règles écrites d'avance : la dernière preuve fait foi, une preuve se périme, la couverture compte, un échec plafonne le niveau.
- Le contrôle combine autocontrôle des équipes, vérification par les fonctions de contrôle et audit indépendant, selon un programme annuel proportionné.
- Les contrôles portant sur l'activité des agents respectent l'information préalable, la proportionnalité et le statut de la fonction publique hospitalière.
- Le retour d'expérience reconstitue le système et non la faute ; la culture juste protège le signalement des erreurs, condition de tout apprentissage.
- La revue annuelle du portefeuille vérifie propriétaires, financements, fins de support et plans de sortie, et retire ce qui n'apporte plus de valeur.
- Les indicateurs de résultat disent si l'établissement est mieux protégé ; ils s'interprètent avec prudence dans les petits effectifs.
- L'amélioration suit un rythme inscrit dans les instances existantes, dont les preuves servent aussi aux échéances externes.
