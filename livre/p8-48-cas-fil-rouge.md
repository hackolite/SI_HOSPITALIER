## Cas fil rouge : concevoir une transition coordonnée

Ce chapitre suit un projet de bout en bout sur le site fictif de Mangot-Vulcin : une demande d'« interface entre les logiciels » destinée à fiabiliser le relais entre l'hospitalisation complète et le suivi ambulatoire. Il reprend la méthode des premières parties du livre — partir du parcours, définir les données, comparer les options, spécifier, recetter, déployer, mesurer — et y intègre dès le cadrage les exigences de sécurité : analyse d'impact relative à la protection des données, habilitations, traces et mode dégradé. L'enjeu est de montrer que la sécurité n'est pas une validation ajoutée en fin de projet, mais une série de décisions prises en même temps que les décisions fonctionnelles, par les mêmes personnes. Un projet modeste en apparence, qui manipule des informations psychiatriques et traverse plusieurs structures, suffit à mobiliser presque toutes les fonctions de l'établissement.

> **NOTE** — Ce cas composite est entièrement fictif. Il illustre une méthode pour un site de santé mentale comme Mangot-Vulcin et ne décrit ni une personne, ni un événement, ni une application, ni une organisation réels du CHMD. Les chiffres sont illustratifs : ils indiquent un ordre de grandeur et un sens de variation, pas un résultat constaté.

### Situation initiale et problème à résoudre

**Scénario fictif — Mangot-Vulcin.** Une unité d'hospitalisation complète de psychiatrie adulte prépare chaque mois une quinzaine de sorties vers un suivi ambulatoire, assuré par deux centres médico-psychologiques (CMP) du secteur et, pour certaines personnes, par une équipe mobile. Les professionnels des CMP rapportent qu'ils apprennent parfois une sortie par la personne elle-même, lors d'un premier rendez-vous obtenu à la hâte ; ceux de l'unité affirment qu'ils envoient pourtant « tout ce qu'il faut ». Une infirmière de CMP tient un cahier où elle consigne les appels passés pour obtenir un traitement de sortie ou une synthèse ; un psychiatre ressaisit dans le dossier ambulatoire les éléments qu'il juge utiles. La direction, saisie par la commission médicale d'établissement, demande à la DSI « une interface entre les logiciels » et souhaite un calendrier.

#### Reformuler la demande

L'équipe projet — un chef de projet de la DSI, un cadre de santé de l'unité et un psychiatre de CMP désigné comme référent métier — suspend la solution prématurée et formule une question vérifiable : « À la date du relais, les professionnels habilités du suivi ambulatoire disposent-ils des informations nécessaires, et l'équipe hospitalière sait-elle si elles ont été reçues et prises en compte, sans multiplier les copies ni retarder la sortie ? » La question contient trois critères mesurables : la disponibilité au bon moment, la preuve de prise en compte et la limitation des copies. Elle laisse ouverte la nature de la solution. Le projet peut être reformulé, voire abandonné, si l'observation révèle une autre cause : un défaut de planification des rendez-vous, d'effectif ou de répartition des responsabilités ne se corrige pas par un flux informatique.

#### Ce que la sécurité ajoute au cadrage

Dès la première réunion, l'équipe qualifie la sensibilité des informations en jeu et invite le DPO et le RSSI, non pour valider un dossier terminé, mais pour orienter la conception. Les données échangées sont des données de santé au sens de l'article 9 du RGPD et, de surcroît, des informations psychiatriques dont la divulgation peut avoir des conséquences sociales, professionnelles et familiales durables. Les personnes concernées peuvent être vulnérables, faire l'objet de soins sans consentement ou d'une mesure de protection juridique. Une première estimation des besoins de sécurité, à confirmer avec le métier, oriente toutes les décisions qui suivent (voir {{ch:dicp-risque}}).

| Critère | Besoin estimé | Justification |
|---|---|---|
| Disponibilité | Moyen à élevé | Relais attendu sous 24 à 48 h ; au-delà, risque de rupture de suivi |
| Intégrité | Élevé | Traitement erroné ou attribué à une autre personne |
| Confidentialité | Très élevé | Informations psychiatriques, destinataires multiples |
| Preuve | Élevé | Savoir qui a envoyé, reçu, consulté ou corrigé |

Le cadrage fixe aussi les rôles qui ne se délèguent pas : l'établissement, représenté par son directeur, est responsable de traitement ; un responsable médical est propriétaire métier de l'échange ; chaque décision de sécurité est consignée dans le registre des risques avec le nom de la personne qui l'accepte.

### Découvrir le parcours et le travail réel

Un atelier réunit des professionnels de l'unité et des CMP, l'encadrement, la DSI, la qualité, le DIM, le DPO et le RSSI ; les partenaires médico-sociaux ne sont associés que si leur rôle dans le périmètre est confirmé. Suivent trois semaines d'observation : douze sorties sont suivies de la décision au premier contact ambulatoire, et une journée est passée à l'accueil de chaque CMP. Chaque événement est examiné avec une question de vérification et le point de sécurité qu'il soulève.

| Événement | Question de vérification | Point de sécurité |
|---|---|---|
| Décision de relais | Qui décide, où est-ce enregistré ? | Imputabilité de la décision |
| Préparation du document | Qui rédige, qui valide, quel contenu ? | Profil autorisé à valider |
| Confirmation d'identité | Quelle source, quel circuit en cas de doute ? | INS qualifiée, pas de fusion automatique |
| Choix du destinataire | Comment vérifier rôle, équipe, adresse ? | Annuaire à jour, équipe de soins |
| Transmission | Quel canal, quel accusé ? | Canal chiffré et authentifié |
| Prise en compte | Comment le destinataire le signale-t-il ? | Trace de consultation |
| Correction ou annulation | Comment éviter deux versions ? | Version périmée signalée |
| Indisponibilité | Que fait-on, comment rapproche-t-on ? | Supports papier maîtrisés |

#### Ce que l'observation révèle

Les constats sont classés en faits vérifiés, variantes, inquiétudes et hypothèses, comme le recommande le {{ch:parcours-travail-reel}}. Faits vérifiés : sur les douze sorties, cinq relais partent par une messagerie électronique ordinaire depuis une boîte de service, trois par télécopie, deux sont remis en main propre à la personne et deux n'ont aucun support écrit avant le premier rendez-vous ; à l'accueil d'un CMP, une session ouverte sous un compte générique permet de consulter le dossier hospitalier « pour gagner du temps » ; un document de sortie a été modifié après envoi sans que le CMP en soit averti. Variante : les deux CMP n'ont pas la même organisation de secrétariat. Inquiétude : les équipes ambulatoires craignent de recevoir beaucoup d'informations inutiles. Hypothèse à vérifier : le délai tient davantage à la validation médicale du document, souvent reportée au lendemain, qu'à sa transmission.

Trois constats relèvent de la sécurité alors que personne n'en avait parlé : le canal non protégé, le compte générique et la version périmée. Les entretiens restituent le travail prescrit ; l'observation montre les contournements qui le rendent possible, et ces contournements sont presque toujours des failles. Ils compensent un outil inadapté : le projet doit leur substituer une pratique au moins aussi commode.

### Définir les données, le partage et l'analyse d'impact

#### Une liste minimale justifiée

Le groupe refuse la copie intégrale du dossier par défaut et établit une liste minimale, chaque élément étant justifié par un usage au CMP. Les responsables cliniques définissent le contenu professionnel pertinent ; le DPO aide le responsable de traitement à préciser finalité, destinataires et information des personnes.

| Information | Usage au CMP | Décision |
|---|---|---|
| Traits d'identité, INS et IPP | Rattacher au bon dossier | Transmise |
| Date et modalités de sortie | Planifier le premier contact | Transmise |
| Traitement de sortie | Continuité et renouvellement | Transmise |
| Synthèse de séjour | Comprendre l'évolution | Transmise après validation |
| Personne à prévenir | Joindre en cas d'absence | Selon l'accord de la personne |
| Notes d'entretien détaillées | Aucun usage au relais | Exclues |
| Modalité de soins sans consentement | Obligations de suivi éventuelles | Statut seul, si nécessaire |

Le partage obéit au cadre de l'article L1110-4 du Code de la santé publique. Au sein de l'équipe de soins, les professionnels peuvent partager les informations strictement nécessaires à la continuité des soins, la personne étant dûment informée de son droit de s'y opposer ; hors de l'équipe de soins, le partage suppose en principe son consentement préalable. Les situations particulières — mineurs, majeurs protégés, soins sans consentement, partenaires médico-sociaux — sont tranchées avec les responsables médicaux et le DPO, textes en vigueur à l'appui, et non par le paramétrage d'un logiciel.

#### Identité et versions

Le rattachement à la bonne personne repose sur l'identité nationale de santé qualifiée selon le référentiel national d'identitovigilance. Une identité provisoire ou douteuse ne déclenche jamais d'intégration automatique : le message rejoint une file traitée par la cellule d'identitovigilance, qui rapproche, corrige ou rejette (voir {{ch:identite-admissions}}). Chaque document porte auteur, validateur, date, statut et provenance. Une version corrigée remplace la précédente et la signale comme périmée chez le destinataire : une version ancienne ne doit jamais rester consultable sans avertissement.

#### Conduire l'analyse d'impact

L'article 35 du RGPD impose une analyse d'impact relative à la protection des données (AIPD) lorsqu'un traitement est susceptible d'engendrer un risque élevé pour les droits et libertés. Les lignes directrices européennes retiennent qu'un traitement réunissant au moins deux critères de risque — ici, données sensibles et personnes vulnérables — en requiert en principe une ; la liste publiée par la CNIL vise par ailleurs les traitements de données de santé des établissements pour la prise en charge des personnes (à vérifier dans sa version en vigueur). Le dossier patient faisant normalement déjà l'objet d'une AIPD, le projet met à jour l'analyse existante plutôt que de créer un document isolé.

L'AIPD décrit le traitement et ses flux, apprécie nécessité et proportionnalité (minimisation, durées, information, droits), évalue les risques pour les personnes et arrête les mesures. Le chef de projet assemble, le RSSI apporte l'analyse des menaces, le DPO rend un avis écrit, le responsable de traitement décide. Un risque résiduel élevé conduirait à la consultation préalable de la CNIL prévue par l'article 36. L'analyse précède la mise en production ; elle ne régularise pas un pilote déjà lancé.

| Risque pour la personne | Scénario typique | Mesures retenues |
|---|---|---|
| Accès illégitime | Agent hors équipe, courriel mal adressé | Profils, annuaire, canal chiffré, revue des traces |
| Modification non désirée | Traitement modifié sans signalement | Versions, validation nominative, alerte |
| Disparition | Relais perdu, rejet silencieux | Accusés, file de rejets, mode dégradé |

> **ASTUCE** — Conduisez l'AIPD et l'analyse de risques de sécurité dans un même atelier, avec un seul jeu de scénarios : l'AIPD regarde les conséquences pour la personne, l'analyse de sécurité les conséquences pour l'établissement, mais les sources de risque et les mesures sont largement communes. L'outil libre de la CNIL pour les AIPD et une démarche de type EBIOS Risk Manager s'articulent sans difficulté (voir {{ch:appreciation-risques}}).

### Comparer les options de solution

Le groupe examine quatre familles d'options, de la plus légère à la plus lourde, et les évalue selon le gain pour les équipes, le risque clinique, la sécurité et la conformité, la charge de saisie, le coût complet, la continuité, la maintenance et la réversibilité.

| Option | Gain attendu | Risques et limites | Coût indicatif |
|---|---|---|---|
| Procédure et rôles | Rapide, sans dépendance | Pas de preuve de prise en compte | Temps interne |
| Configuration et droits | Supprime le compte générique | Dépend du paramétrage éditeur | Faible |
| Échange standardisé | Accusés, traçabilité, intégration | Interface à maintenir | 30 à 80 k€ |
| Nouvel outil | Fonctions dédiées | Double saisie, nouvelle application | Élevé |

Les montants sont des ordres de grandeur sur trois ans, maintenance comprise, à recaler sur devis. La décision fictive combine les deux premières options immédiatement et la troisième en seconde phase, après mesure ; la quatrième est écartée. La sécurité pèse dans l'arbitrage : la procédure seule laisserait subsister la messagerie ordinaire. Dans l'attente de l'échange standardisé, le relais transite donc par la messagerie sécurisée de santé (MSSanté), avec des adresses vérifiées dans l'annuaire, et la télécopie est abandonnée. La correction des droits supprime la session générique de l'accueil et donne aux professionnels du CMP un accès nominatif au seul document de relais. Une interface ne corrige ni l'absence de responsable, ni des droits incohérents : c'est pourquoi les deux premières options passent en tête.

### Spécifier le flux, les habilitations et les traces

#### Le contrat de flux

La seconde phase est spécifiée dans un contrat de flux validé par le propriétaire métier, l'équipe d'intégration et le RSSI. Il décrit l'événement déclencheur, les données, l'identifiant, le destinataire, le format, le canal, les accusés, le traitement des rejets, la reprise et la journalisation. Il distingue trois accusés qui n'ont pas le même sens : l'accusé de transport prouve que le message est parti, l'accusé d'intégration qu'il a été accepté par l'application destinataire, l'accusé de prise en compte qu'un professionnel l'a ouvert. Seul le troisième répond à la question posée au cadrage. Les formats et profils retenus suivent le cadre d'interopérabilité des systèmes d'information de santé publié par l'ANS.

```yaml
flux: relais-sortie-hospitalisation-vers-cmp
proprietaire_metier: responsable médical désigné (pôle fictif)
declencheur: validation du document de sortie par le médecin
emetteur: dossier patient de l'hospitalisation complète
destinataire: dossier ambulatoire du CMP de rattachement
identifiant: INS qualifiée et IPP local
contenu: document de relais structuré (profil conforme au CI-SIS)
canal: échange authentifié et chiffré (TLS mutuel)
accuses:
  transport: immédiat
  integration: sous 15 minutes
  prise_en_compte: sous 48 heures ouvrées
rejets:
  file: supervision du moteur d'intégration
  alerte: propriétaire du flux et secrétariat du CMP
reprise: rejeu après correction, sans doublon
journalisation: création, validation, envoi, accusés, consultation, correction
```

#### Les habilitations

Les droits découlent du rôle et de l'appartenance à l'équipe de soins, et non d'une appartenance administrative approximative. Ils sont attribués par l'annuaire, alimenté par les mouvements RH et les affaires médicales ; les accès des intérimaires et étudiants portent une date de fin. Le compte générique de l'accueil est remplacé par un changement rapide d'utilisateur au badge, qui conserve la fluidité recherchée. Un accès d'urgence (bris de glace) reste possible pour un professionnel hors équipe, sur motif saisi et avec contrôle a posteriori. Les cadres recertifient les droits tous les six mois. Le {{ch:iam}} détaille ces mécanismes.

| Profil | Autorisé | Non autorisé |
|---|---|---|
| Médecin de l'unité | Rédiger, valider, corriger, annuler | Consulter le dossier ambulatoire |
| Infirmier de l'unité | Préparer, consulter | Valider le contenu médical |
| Professionnel du CMP | Consulter, accuser la prise en compte | Modifier le document hospitalier |
| Secrétariat du CMP | Voir l'arrivée, planifier | Lire la synthèse clinique |
| Administrateur d'interface | Superviser, rejouer | Lire le contenu hors incident |

#### Les traces

Chaque action sur le relais est journalisée : création, validation, envoi, accusés, consultation, correction, annulation, bris de glace et refus d'accès. Une trace utile dit qui a fait quoi, sur quelle personne, quand, depuis quel poste et avec quel résultat, sur une horloge synchronisée. Les journaux sont stockés hors de l'application, protégés en intégrité et accessibles à peu de personnes. Leur durée de conservation est fixée et justifiée, en cohérence avec la recommandation de la CNIL qui situe en principe la conservation des journaux entre six mois et un an. Les agents sont informés de l'existence des contrôles par la charte et une note de service. Une personne peut par ailleurs demander à connaître les dates et finalités des consultations de ses données, comme l'a rappelé la Cour de justice de l'Union européenne en 2023 ; la procédure de réponse est préparée dès maintenant (voir {{ch:traces-journalisation}}).

> **ATTENTION** — Un journal que personne ne relit ne protège personne et coûte quand même. Avant la mise en service, nommez qui examine les bris de glace, à quelle fréquence, avec quels critères de signalement, et qui traite un accès injustifié. Faute de ces réponses, la journalisation n'est qu'un dispositif de façade.

#### Qui fait quoi

| Activité | Responsable | Décideur | Consultés |
|---|---|---|---|
| Contenu clinique | Équipe métier | Responsable médical | DIM, qualité |
| Règles d'identité | Identitovigilance | Référent désigné | Admissions, DSI |
| Conception du flux | Équipe d'intégration | Propriétaire métier | Éditeurs, RSSI |
| AIPD | Chef de projet | Responsable de traitement | DPO, RSSI |
| Habilitations | Cadres, DSI | Responsable de service | RSSI |
| Revue des traces | Référent désigné | Direction | DPO, RSSI |
| Mode dégradé | Cadres | Direction des soins | DSI, qualité |

### Recetter les cas nominaux, les défauts et la sécurité

La recette utilise des cas fictifs ou des données de test approuvées ; aucune donnée réelle n'est copiée en environnement de test sans décision formelle et pseudonymisation. Elle couvre les cas nominaux, les défauts d'identité, de document, de destinataire et de transport, les mouvements de personnel et le mode dégradé. Les tests de sécurité appartiennent à la même campagne, avec le même formalisme.

| Cas de test | Résultat attendu | Preuve |
|---|---|---|
| Secrétariat ouvre la synthèse | Refus tracé | Journal d'accès |
| Bris de glace hors équipe | Accès motivé, alerte | Alerte reçue |
| Compte d'un agent parti | Connexion impossible | Journal d'annuaire |
| Message altéré en transit | Rejet et alerte | File de rejets |
| Document corrigé après envoi | Ancienne version signalée | Bandeau au CMP |
| Identité provisoire | Mise en file, pas d'intégration | File d'identitovigilance |
| Coupure pendant l'envoi | Rejeu sans doublon | Compteurs émis et reçus |
| Restauration du moteur | Reprise sous 4 h | Procès-verbal |

Chaque fiche de test précise résultat attendu, preuve, responsable, gravité d'un échec et seuil d'acceptation. Le test doit démontrer qu'une anomalie est visible et attribuée à quelqu'un : une interface qui perd silencieusement ses rejets n'est pas acceptable, même si presque tous les messages arrivent. L'équipe écrit donc un contrôle de réconciliation quotidien, exécuté sur l'export de supervision, qui ne contient que des identifiants techniques.

```python
from dataclasses import dataclass
from datetime import datetime, timedelta

DELAI_INTEGRATION = timedelta(minutes=15)
DELAI_PRISE_EN_COMPTE = timedelta(hours=48)


@dataclass(frozen=True)
class Relais:
    message_id: str
    document_version: str
    envoye: datetime
    integre: datetime | None
    pris_en_compte: datetime | None


def anomalies(relais: list[Relais], maintenant: datetime) -> list[str]:
    alertes: list[str] = []
    vus: dict[str, str] = {}
    for r in sorted(relais, key=lambda r: r.envoye):
        attente = maintenant - r.envoye
        if r.document_version in vus:
            alertes.append(f"{r.message_id} : doublon de {vus[r.document_version]}")
        elif r.integre is None and attente > DELAI_INTEGRATION:
            alertes.append(f"{r.message_id} : non intégré, voir la file de rejets")
        elif r.pris_en_compte is None and attente > DELAI_PRISE_EN_COMPTE:
            alertes.append(f"{r.message_id} : intégré mais non pris en compte")
        vus.setdefault(r.document_version, r.message_id)
    return alertes


if __name__ == "__main__":
    t0 = datetime(2026, 3, 2, 9, 0)
    lot = [
        Relais("M1", "D1-v1", t0, t0 + timedelta(minutes=2), t0 + timedelta(hours=20)),
        Relais("M2", "D2-v1", t0, None, None),
        Relais("M3", "D3-v1", t0, t0 + timedelta(minutes=1), None),
        Relais("M4", "D1-v1", t0 + timedelta(hours=1), None, None),
    ]
    print("\n".join(anomalies(lot, t0 + timedelta(hours=72))))
```

Une même version reçue deux fois est un doublon, alors qu'une correction légitime produit une nouvelle version. Les alertes vont au propriétaire du flux et au secrétariat concerné, pas à une boîte collective que personne ne relève ; les délais sont ceux du contrat de flux.

### Préparer et exercer le mode dégradé

Le relais doit continuer quand l'outil s'arrête. Le groupe distingue quatre situations, chacune avec son déclencheur, sa conduite à tenir et son rattrapage, en cohérence avec le plan de continuité de l'établissement (voir {{ch:pca-pra}}).

| Situation | Déclencheur | Conduite à tenir | Rattrapage |
|---|---|---|---|
| Interface arrêtée | Rejets depuis plus d'1 h | Envoi par MSSanté | Rejeu, contrôle des doublons |
| Dossier patient indisponible | Procédure d'établissement | Fiche papier, appel au CMP | Saisie différée validée |
| Liaison inter-sites coupée | Perte de réseau | Fiche remise ou dictée | Rapprochement à J+1 |
| Vigilance cyclonique | Plan de l'établissement | Relais anticipés | Revue des sorties de la période |

La fiche papier reprend la liste minimale, est préimprimée, numérotée et stockée sous clé dans chaque unité ; elle est détruite selon un circuit défini une fois la saisie différée validée. La transmission par téléphone suit une règle simple : le destinataire rappelle l'émetteur sur un numéro tiré de l'annuaire, jamais sur celui qui s'affiche. Le rattrapage a un responsable nommé, faute de quoi des relais saisis sur papier ne rejoignent jamais le dossier. La saison cyclonique, de juin à novembre, impose une règle propre au territoire : lorsqu'une vigilance est annoncée, les relais des sorties prévues sont anticipés, car routes et liaisons peuvent être coupées pendant plusieurs jours.

**Scénario fictif — Mangot-Vulcin.** Trois mois après le lancement, un exercice sur table de deux heures simule une indisponibilité du dossier patient pendant trente-six heures, avec deux sorties programmées. L'exercice révèle que l'un des CMP ne retrouve pas ses fiches papier, rangées lors d'un déménagement de bureau, et que la liste des numéros de rappel comporte deux numéros obsolètes. Aucun de ces écarts n'aurait été découvert avant une vraie panne. Les deux actions correctives sont clôturées en dix jours, avec un contrôle de leur réalisation par le cadre de santé.

### Déployer, mesurer et décider

Le pilote démarre dans un seul CMP, choisi par les responsables locaux pour sa disponibilité et non parce qu'il serait le « meilleur » service. La mise en service est conditionnée par une liste de prérequis, sur le modèle du feu vert présenté au {{ch:conduite-projet-adoption}}, dont les items de sécurité ont le même poids que les autres.

- [ ] AIPD mise à jour, avis du DPO consigné, mesures planifiées.
- [ ] Profils paramétrés et recettés ; session générique de l'accueil supprimée.
- [ ] Journalisation active, revue mensuelle planifiée, agents informés.
- [ ] Mode dégradé décrit, fiches papier en place, exercice réalisé.
- [ ] Supervision des rejets avec un destinataire nommé et une astreinte connue.
- [ ] Formation par rôle réalisée et voie de signalement sans donnée sensible.
- [ ] Mesures de référence prises avant la mise en service.
- [ ] Critères de suspension et plan de retour arrière approuvés.

| Indicateur | Référence | Après 4 mois | Commentaire |
|---|---|---|---|
| Délai décision-réception utile | 3 jours | 6 heures | Médiane, relais du pilote |
| Relais suivis d'un appel | 40 % | 12 % | Cahier du CMP |
| Rejets d'intégration | Non mesuré | 3 % | Un tiers liés à l'identité |
| Canal non sécurisé | 5 sur 12 | 0 | Contrôle par échantillon |
| Accès injustifiés détectés | Non mesuré | 1 | Traité par l'encadrement |

Ces valeurs fictives appellent la prudence : quelques dizaines de relais ne font pas une tendance, et l'amélioration doit beaucoup à la clarification de la procédure, antérieure à l'interface. Le seul accès injustifié détecté — un professionnel d'un autre service, curieux de la situation d'un voisin — a été traité par l'encadrement et rappelé, anonymisé, en réunion d'équipe ; il valide la revue des traces autant qu'il en montre la nécessité.

La décision de généraliser est consignée en comité avec ses conditions : second CMP après correction des rejets d'identité, puis équipe mobile après adaptation au travail en mobilité. Les risques résiduels — un seul moteur d'intégration, une revue des traces reposant sur une seule personne — sont acceptés nommément par le propriétaire métier et la direction, sur avis du RSSI. La sortie du pilote ferme les accès temporaires, supprime les jeux de test et conserve les preuves de recette.

### Erreurs fréquentes et leçons transférables

- **Commander la solution avant le problème** — la demande d'« interface » aurait produit un flux supplémentaire sans corriger la validation tardive ni le compte générique.
- **Associer le DPO et le RSSI à la fin** — leurs remarques arrivent alors sous forme de réserves bloquantes, au lieu d'orienter la conception à moindre coût.
- **Traiter l'AIPD comme un formulaire** — une analyse rédigée après le pilote régularise sans protéger ; ses mesures doivent figurer dans le plan de projet.
- **Confondre accusé technique et prise en compte** — un message intégré mais jamais ouvert reste une rupture de suivi.
- **Tolérer un compte générique « provisoire »** — il supprime l'imputabilité et survit toujours au projet qui l'a créé.
- **Oublier le rattrapage** — un mode dégradé sans responsable du retour à la normale crée des informations orphelines.
- **Généraliser sans mesure de référence** — sans point de départ, aucun bénéfice ne peut être démontré.

Les principes valent pour tout projet du SIH : partir d'un problème mesurable, observer le travail réel, limiter le contenu échangé, distinguer réception technique et effet métier, attribuer le suivi des erreurs, tester l'indisponibilité, mesurer avant de généraliser. Les mesures de sécurité les plus efficaces ont d'ailleurs été décidées en atelier, par les métiers, au même titre que le contenu du relais.

### En résumé

- Une demande de solution (« une interface ») se reformule en question vérifiable, avec des critères de disponibilité, de preuve de prise en compte et de limitation des copies.
- L'observation du travail réel fait apparaître les contournements — messagerie ordinaire, compte générique, version périmée — qui sont autant de failles de sécurité.
- La liste minimale de données, le cadre de partage de l'équipe de soins et l'identité qualifiée sont définis par les métiers avec le DPO, avant toute spécification technique.
- L'AIPD met à jour l'analyse du dossier patient, est conduite avec l'analyse de risques de sécurité et précède la mise en production.
- Le contrat de flux distingue accusés de transport, d'intégration et de prise en compte ; les habilitations découlent du rôle et de l'équipe, avec bris de glace contrôlé.
- Les traces n'ont de valeur que si leur revue est organisée, connue des agents et suivie d'actions.
- Le mode dégradé couvre plusieurs situations, dont la vigilance cyclonique, et n'existe vraiment qu'après un exercice et avec un responsable du rattrapage.
- La généralisation se décide sur mesures comparées, avec des risques résiduels acceptés nommément et une sortie de pilote nettoyée.
