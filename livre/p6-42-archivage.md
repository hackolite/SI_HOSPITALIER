## Archiver le numérique

Un hôpital produit chaque jour des informations qu'il devra pouvoir retrouver, lire, communiquer et prouver dans vingt ans ou davantage : dossiers, images, comptes rendus, registres, traces d'accès, pièces administratives. Le passage au numérique a déplacé le problème sans le résoudre. Le papier se dégradait lentement mais restait lisible ; le fichier numérique reste intact jusqu'au jour où plus aucun logiciel ne sait l'ouvrir, où la clé qui le chiffrait a disparu, ou où l'application qui lui donnait sens a été arrêtée. Ce chapitre distingue sauvegarde, conservation et archivage, présente les durées applicables et leur calcul, les éléments techniques d'un système d'archivage électronique et la dimension juridique propre aux archives publiques, puis deux situations où tout se joue : le décommissionnement d'une application et la convergence des SI de GHT.

### Contexte et enjeux

Pendant des décennies, l'archivage hospitalier a été une affaire de papier, de locaux et de magasiniers. Le dossier patient informatisé, le PACS, la dématérialisation des factures et des documents RH ont fait basculer l'essentiel de la production vers le numérique, sans que les fonctions d'archivage suivent au même rythme. Résultat typique : des données « archivées » dans la base de production, mélangées aux données vivantes ; des applications anciennes maintenues en service pour consultation, sur des systèmes qui ne reçoivent plus de correctifs ; des exports ponctuels sur des disques dont plus personne ne connaît le contenu exact. Un MCO de la taille du CHA fictif produit chaque année plusieurs dizaines de téraoctets, l'imagerie représentant l'essentiel du volume (ordre de grandeur à recaler sur l'inventaire local).

Les enjeux sont concrets. Le patient peut demander l'accès à son dossier (article L1111-7 du CSP) dans des délais brefs, huit jours en principe et deux mois pour les informations de plus de cinq ans : une archive introuvable est une obligation non tenue. Les actions en responsabilité médicale se prescrivent par dix ans à compter de la consolidation du dommage (article L1142-28 du CSP), ce qui suppose de pouvoir produire des éléments probants longtemps après les faits. À l'inverse, le RGPD interdit de conserver indéfiniment des données personnelles au-delà de ce que justifie la finalité (article 5) : tout garder « au cas où » n'est pas une politique. Les applications anciennes conservées pour consultation constituent enfin une dette de sécurité réelle, et les archives de la psychiatrie ont une valeur historique et scientifique qui justifie, pour une partie d'entre elles, une conservation définitive.

### Sauvegarde, conservation, archivage : trois finalités

La confusion la plus répandue consiste à tenir la sauvegarde pour un archivage. La sauvegarde protège la disponibilité du système d'information à court terme : elle permet de restaurer un état récent après une panne ou une attaque (voir {{ch:sauvegarde-restauration}}). La conservation active maintient les données dans l'application de production tant qu'elles servent au soin et à la gestion. L'archivage garantit, sur le long terme, l'intégrité, la lisibilité, le contexte et la communicabilité d'informations qui n'évoluent plus, puis organise leur sort final.

| Critère | Sauvegarde | Conservation active | Archivage |
| --- | --- | --- | --- |
| Finalité | Restaurer le système | Soigner, gérer | Prouver, communiquer |
| Horizon | Jours à mois | Durée d'usage | Années à décennies |
| Objet | Systèmes entiers | Données vivantes | Documents figés, contexte |
| Intégrité | Cohérence technique | Contrôles applicatifs | Empreintes, journal |
| Fin de vie | Rotation automatique | Clôture du dossier | Élimination visée ou versement |

Les archivistes décrivent ce cycle en trois âges : archives courantes (usage quotidien), intermédiaires (usage occasionnel, conservation pour des raisons juridiques ou administratives pendant la durée d'utilité administrative, ou DUA) et définitives (conservation sans limite pour leur intérêt historique). Le dossier d'un patient suivi est une archive courante ; vingt ans après la dernière venue, il devient éliminable ou, s'il est retenu, archive définitive.

> **NOTE** — Une sauvegarde conservée vingt ans n'est pas une archive : elle n'est ni indexée ni consultable sans restaurer tout un système disparu, elle mélange données vivantes et données à éliminer, et elle conserve indistinctement ce que le RGPD imposait de supprimer.

### Cadrer la démarche

Le cadrage commence par l'inventaire : catégories de documents et de données, applications productrices, volumes, supports (numérique natif, numérisé, papier, hybride), localisation. Il se poursuit par une politique d'archivage, document court signé par la direction, qui fixe les principes, les rôles et les moyens, et par un référentiel de conservation, parfois appelé tableau de gestion. Pour chaque catégorie, ce référentiel indique la durée d'utilité administrative, son point de départ, le sort final (élimination, conservation définitive, tri ou échantillonnage), la base réglementaire et le service responsable. Il est validé par le service d'archives compétent, qui exerce sur les archives publiques le contrôle scientifique et technique de l'État.

Peu d'établissements disposent d'un archiviste à temps plein. La fonction se mutualise à l'échelle du GHT ou s'appuie sur le service d'archives territorial, mais elle doit être nommément attribuée : sans elle, la DSI conserve tout par prudence et les métiers éliminent par commodité. Le DIM est un acteur central pour le dossier médical, le DPO veille à la limitation de conservation et aux droits des personnes, le RSSI à l'intégrité et à la confidentialité.

| Activité | Archives | DIM | DSI | DPO, RSSI |
| --- | --- | --- | --- | --- |
| Référentiel de conservation | A, R | C | C | C |
| Versement dans le SAE | C | C | R | I |
| Contrôles d'intégrité | I | I | R | A |
| Communication au patient | C | A, R | C | I |
| Proposition d'élimination | A, R | C | C | C |
| Décommissionnement | C | C | A, R | C |

### Durées de conservation et sort final

L'article R1112-7 du CSP fixe les règles du dossier médical, applicables aux établissements publics comme privés : vingt ans à compter du dernier séjour ou de la dernière consultation externe dans l'établissement ; si ce délai s'achève avant le vingt-huitième anniversaire du patient, prolongation jusqu'à cette date ; si le patient décède moins de dix ans après son dernier passage, conservation dix ans à compter du décès. Ces délais sont suspendus par tout recours gracieux ou contentieux mettant en cause la responsabilité médicale de l'établissement ou de ses professionnels. Les autres catégories obéissent à des textes et à des instructions de l'administration des archives propres aux établissements de santé, à vérifier dans leur version en vigueur ; certaines informations relevant de vigilances particulières ont des durées plus longues.

| Catégorie | Durée minimale | Point de départ | Référence |
| --- | --- | --- | --- |
| Dossier médical | 20 ans | Dernier séjour ou consultation | R1112-7 CSP |
| Échéance avant 28 ans | Prolonger jusqu'à 28 ans | Naissance | R1112-7 CSP |
| Décès moins de 10 ans après le dernier passage | 10 ans | Décès | R1112-7 CSP |
| Journaux techniques | 6 mois à 1 an en principe | Création | Recommandation CNIL |
| Autres catégories | Selon les textes | Variable | Référentiel local |

Le calcul se prête à l'automatisation, à condition de disposer des bonnes métadonnées : date de naissance, date du dernier passage dans l'établissement, date de décès connue, existence d'un recours. La fonction ci-dessous applique la règle de manière simplifiée ; elle traite un recours en cours comme un blocage plutôt que comme une suspension, ce qui est prudent.

```python
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Dossier:
    naissance: date
    dernier_passage: date
    deces: date | None = None
    recours_en_cours: bool = False


def plus_ans(jour: date, ans: int) -> date:
    try:
        return jour.replace(year=jour.year + ans)
    except ValueError:  # 29 février vers une année non bissextile
        return jour.replace(year=jour.year + ans, day=28)


def fin_conservation(d: Dossier) -> date | None:
    """Règle simplifiée de l'article R1112-7 du CSP, à valider localement."""
    if d.recours_en_cours:
        return None  # délais suspendus : aucune élimination envisageable
    fin = max(plus_ans(d.dernier_passage, 20), plus_ans(d.naissance, 28))
    if d.deces and d.deces < plus_ans(d.dernier_passage, 10):
        fin = plus_ans(d.deces, 10)
    return fin


cas = {
    "adulte": Dossier(date(1961, 5, 2), date(2019, 3, 14)),
    "mineur": Dossier(date(2012, 2, 29), date(2015, 1, 10)),
    "décès": Dossier(date(1950, 1, 1), date(2020, 6, 1), deces=date(2021, 2, 1)),
    "recours": Dossier(date(1980, 7, 7), date(2004, 9, 9), recours_en_cours=True),
}
for libelle, dossier in cas.items():
    print(f"{libelle:8} {fin_conservation(dossier)}")
```

```text
adulte   2039-03-14
mineur   2040-02-29
décès    2031-02-01
recours  None
```

La date obtenue marque la fin de la DUA, pas une autorisation d'éliminer. Pour un établissement public, le sort final est fixé par le référentiel validé : une partie des dossiers peut être retenue pour conservation définitive selon des critères de tri ou d'échantillonnage définis avec l'administration des archives, le reste fait l'objet d'une proposition d'élimination soumise à visa. Aucune élimination ne doit être déclenchée automatiquement par un logiciel.

### Éléments techniques

#### Le système d'archivage électronique

Un système d'archivage électronique (SAE) n'est pas un espace de stockage, mais un ensemble de fonctions et de processus. Le modèle OAIS (ISO 14721) en fournit le vocabulaire : versement de paquets d'informations accompagnés de leurs métadonnées, stockage sous forme de paquets d'archives, gestion des données descriptives, accès et diffusion, administration, planification de la pérennisation. En France, le SEDA (standard d'échange de données pour l'archivage), maintenu par l'administration des archives, normalise la description des versements entre applications productrices et SAE. Des solutions libres issues de programmes publics, comme Vitam, coexistent avec des offres commerciales et des tiers archiveurs.

La norme NF Z42-013, et son pendant international l'ISO 14641, précise les exigences d'un SAE destiné à conserver des documents dans des conditions garantissant leur intégrité : supports ou mécanismes logiques empêchant la modification, calcul et contrôle d'empreintes, journal des événements lui-même protégé et horodaté, traçabilité des accès, procédures de migration, documentation de l'ensemble. La conformité peut être attestée par une certification, utile pour un tiers archiveur et précieuse en cas de contestation de la valeur probante.

#### Formats pérennes

Un format pérenne est ouvert, documenté, largement utilisé et indépendant d'un logiciel particulier. Le choix se fait au versement, car convertir quinze ans plus tard un format propriétaire disparu est coûteux, parfois impossible.

| Contenu | Format recommandé | À éviter |
| --- | --- | --- |
| Documents textuels | PDF/A (ISO 19005) | Bureautique propriétaire |
| Données structurées | XML ou JSON avec schéma, CSV UTF-8 | Export binaire non documenté |
| Documents cliniques | HL7 CDA R2, FHIR | PDF seul sans données |
| Imagerie médicale | DICOM | JPEG recomprimé |
| Papier numérisé | PDF/A, TIFF | Formats propres au scanner |

#### Intégrité, preuve et chiffrement

Chaque objet versé reçoit une empreinte (SHA-256 par exemple), recalculée périodiquement et à chaque migration ; toute divergence déclenche une restauration à partir d'une autre copie. Le SAE tient au moins deux copies sur des sites distincts, dont une sur un stockage immuable résistant aux rançongiciels. La signature électronique d'un document se périme avec les certificats qui l'ont produite : sur le long terme, c'est la chaîne de conservation du SAE, journal et empreintes, qui porte la preuve, éventuellement renforcée par un horodatage qualifié au sens du règlement eIDAS. Le chiffrement des archives protège la confidentialité mais crée une dépendance aux clés sur des décennies (voir {{ch:chiffrement}}).

> **ATTENTION** — Une archive chiffrée dont la clé est perdue est une archive détruite, sans visa ni traçabilité. Séquestre des clés, documentation des algorithmes et plan de rechiffrement font partie du dossier d'archivage, au même titre que les données.

#### Migration et veille

Les supports vieillissent, les formats s'éteignent, les logiciels de lecture disparaissent. Le SAE organise une veille sur les formats conservés, un renouvellement des supports à intervalles réguliers (de l'ordre de cinq à sept ans, à adapter aux technologies), et des migrations de format documentées : conversion, vérification, conservation de l'original lorsqu'elle est possible, inscription au journal. L'émulation d'anciens environnements reste une solution de dernier recours.

### Dimension juridique

#### Archives publiques et élimination sous visa

Au sens du Code du patrimoine, les archives sont l'ensemble des documents, y compris les données, produits ou reçus par une personne ou un organisme dans l'exercice de son activité, quels que soient leur date, leur forme et leur support. Les dossiers et données d'un établissement public de santé sont des archives publiques : imprescriptibles, placées sous la responsabilité du directeur, soumises au contrôle scientifique et technique de l'État. Leur élimination exige le visa du service d'archives compétent, sur bordereau d'élimination ; une destruction non autorisée est sanctionnée pénalement. Pour les établissements privés, le statut dépend de leur nature et de leurs missions, à analyser au cas par cas. Les règles générales sont présentées au {{ch:cadre-juridique}}.

#### Valeur probante, copie fiable et numérisation

L'écrit électronique a la même force probante que l'écrit papier si son auteur peut être identifié et s'il est conservé dans des conditions garantissant son intégrité (article 1366 du Code civil). La copie fiable a la même force probante que l'original (article 1379), la présomption de fiabilité étant attachée au respect des conditions du décret n° 2016-1673 du 5 décembre 2016. Ce cadre permet la numérisation des dossiers papier ; la destruction des originaux après numérisation obéit cependant à des conditions propres au CSP et, pour les archives publiques, au visa d'élimination. Le projet se conduit donc avec le service d'archives, procès-verbaux de numérisation et contrôles qualité à l'appui.

#### Externalisation et données personnelles

Un établissement public peut confier ses archives courantes et intermédiaires à un prestataire agréé par l'administration des archives ; s'il s'agit de données de santé numériques, la certification HDS s'ajoute à cet agrément (voir {{ch:hebergement-hds-cloud}}). Les archives définitives ont vocation à rejoindre le service public d'archives compétent. Le RGPD prévoit des garanties et dérogations pour l'archivage dans l'intérêt public (article 89) ; la communication d'archives couvertes par le secret médical obéit à des délais de communicabilité longs, calculés à partir du décès ou de la naissance de l'intéressé.

### Décommissionner une application

Toute convergence ou tout changement de logiciel laisse derrière lui une application dont les données restent soumises à conservation. La garder en service « pour consultation » est la solution de facilité : licences et maintenance continuent de courir, le système vieillit hors support, et l'on découvre au moment d'une demande d'accès que plus personne ne sait l'interroger. Le décommissionnement est un projet à part entière, avec un budget, un pilote et une décision formelle de clôture.

| Stratégie | Atouts | Limites | Quand la retenir |
| --- | --- | --- | --- |
| Migration complète | Continuité d'usage | Coût, perte de sens | Données encore vivantes |
| Versement au SAE | Pérennité, sort final | Moins d'interactivité | Dossiers clos |
| Application gelée | Restitution fidèle | Coût, sécurité | Transition courte |
| Base de consultation | Recherche simple | Développement à valider | Volumes moyens |
| Élimination | Économie | Visa obligatoire | DUA échue |

La démarche suit une séquence stable. Inventorier les données, y compris documents attachés, paramétrages, référentiels locaux et traces d'accès. Qualifier chaque catégorie au regard du référentiel de conservation. Choisir une stratégie par catégorie, souvent combinée : migration des dossiers actifs, versement des dossiers clos, élimination de ce qui est échu. Exporter dans des formats pérennes avec un manifeste d'empreintes. Vérifier par rapprochement des volumes, recalcul des empreintes et contrôle d'échantillon par les utilisateurs. Valider par procès-verbal signé de la direction, du DIM, des archives et du DPO. Mettre enfin le système hors service, effacer les supports de façon sûre et mettre à jour la cartographie et le registre des traitements. Les traces d'accès au dossier doivent suivre les données (voir {{ch:traces-journalisation}}).

**Scénario fictif — Mangot-Vulcin.** Lors du passage au DPI commun du GHT fictif des Alizés, seuls les patients suivis dans les trois dernières années ont été migrés. L'ancien dossier de psychiatrie contient 41 200 dossiers, dont les registres de soins sans consentement et d'isolement et de contention ; son serveur n'est plus maintenu et sa maintenance coûte 38 k€ par an. Le projet exporte pour chaque dossier une synthèse en PDF/A, les données structurées en XML documenté, les documents numérisés et les traces d'accès, le tout accompagné d'un manifeste SHA-256. Le rapprochement retrouve 41 200 dossiers ; 0,4 % des documents échouent à la conversion PDF/A et sont retraités. Le DIM et deux psychiatres contrôlent un échantillon de 300 dossiers, dont tous les dossiers comportant une mesure de soins sans consentement contestée devant le juge. Après versement dans le SAE du GHT et procès-verbal, l'application est arrêtée neuf mois après le lancement, pour un coût indicatif de 70 k€, amorti en deux ans.

### L'impact des GHT

Le GHT n'a pas la personnalité morale : chaque établissement membre reste producteur et responsable de ses archives, même lorsque le DPI est commun. Cette évidence juridique a des conséquences techniques. Chaque document doit porter l'établissement producteur dans ses métadonnées, faute de quoi il devient impossible d'appliquer le bon référentiel, de saisir le bon service d'archives ou de répondre correctement à une demande d'accès. Dans une lecture prudente de l'article R1112-7, qui raisonne par établissement, le passage d'un patient au CHA ne prolonge pas la conservation des documents produits à Mangot-Vulcin ; cette lecture est à valider avec le service d'archives avant de paramétrer quoi que ce soit (voir {{ch:dossier-patient-medicament}}).

La convergence est aussi une opportunité : un SAE mutualisé porté par l'établissement support, un archiviste de territoire, un référentiel de conservation harmonisé, un DIM de territoire. Elle impose une convention précisant qui verse, qui contrôle, qui propose les éliminations et qui finance. Surtout, elle transforme les décommissionnements en programme : chaque vague de convergence laisse des applications à éteindre, et les traiter au fil de l'eau coûte bien moins cher que de découvrir, dix ans plus tard, une vingtaine de systèmes orphelins. La stratégie d'ensemble est traitée au {{ch:ght}}.

> **ASTUCE** — Exigez dès le cahier des charges d'un nouveau logiciel la capacité d'exporter, par établissement producteur, les dossiers clos au format SEDA ou dans un format documenté, avec leurs métadonnées de conservation : c'est la moitié du décommissionnement de demain.

### Erreurs fréquentes et liste de contrôle

- **Prendre la sauvegarde pour l'archive** — Les sauvegardes longues ne sont ni consultables ni triables, et conservent ce qu'il fallait éliminer.
- **Tout garder par prudence** — La conservation illimitée viole le principe de limitation et accroît la surface d'attaque.
- **Éliminer sans visa** — Pour un établissement public, toute destruction d'archives sans visa est irrégulière, même lorsque la DUA est échue.
- **Choisir les formats trop tard** — La conversion d'un format propriétaire disparu coûte plus cher que tout le projet initial.
- **Perdre les clés** — Une archive chiffrée sans séquestre de clés est perdue.
- **Oublier les traces et le contexte** — Un dossier sans journal d'accès ni paramétrages perd une partie de sa valeur probante.

Avant de clore un projet d'archivage ou de décommissionnement, vérifiez :

- [ ] Référentiel de conservation validé par le service d'archives compétent.
- [ ] Établissement producteur et dates de calcul présents dans les métadonnées.
- [ ] Formats pérennes et manifeste d'empreintes pour chaque versement.
- [ ] Deux copies sur des sites distincts, dont une immuable.
- [ ] Clés de chiffrement séquestrées et documentées.
- [ ] Procédure de communication au patient testée sur des dossiers archivés.
- [ ] Bordereaux d'élimination visés et conservés.
- [ ] Cartographie applicative et registre des traitements mis à jour.

### En résumé

- Sauvegarde, conservation active et archivage poursuivent des finalités distinctes ; une sauvegarde longue n'est pas une archive.
- Le dossier médical se conserve vingt ans après le dernier passage dans l'établissement, au moins jusqu'aux 28 ans du patient, avec une règle distincte si le décès intervient moins de dix ans après le dernier passage : dix ans à compter du décès ; les recours suspendent ces délais.
- La fin de la DUA ouvre une décision de sort final, jamais une élimination automatique ; dans le public, l'élimination exige le visa du service d'archives.
- Un SAE repose sur des processus (OAIS, SEDA, NF Z42-013) autant que sur du stockage : formats pérennes, empreintes, journal protégé, migrations documentées.
- La valeur probante repose sur l'intégrité démontrable ; la copie fiable et la numérisation s'inscrivent dans le cadre du décret de 2016 et du visa d'élimination.
- Décommissionner une application est un projet budgété : inventaire, qualification, export, vérification, procès-verbal, arrêt.
- En GHT, chaque établissement reste producteur de ses archives : l'établissement d'origine doit figurer dans les métadonnées, et la mutualisation passe par une convention.
