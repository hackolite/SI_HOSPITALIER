## Intelligence artificielle et innovation avec discernement

L'intelligence artificielle est entrée à l'hôpital par plusieurs portes à la fois : logiciels d'imagerie marqués CE, modules de transcription proposés par les éditeurs, outils de prévision des flux et, depuis 2023, assistants conversationnels que les professionnels utilisent parfois sans en parler à personne. Ce chapitre propose une méthode pour trier ces usages sans enthousiasme naïf ni refus de principe. Il distingue les familles d'usage et leurs niveaux de risque, résume le cadre juridique — règlement européen sur l'IA, dispositifs médicaux, RGPD —, examine les spécificités de la santé mentale, décrit comment évaluer, surveiller et arrêter un système, puis traite les risques de sécurité propres à l'IA, l'IA générative non déclarée, la télésanté et la gouvernance de l'innovation. Le fil conducteur est simple : une innovation est une hypothèse à vérifier, et tout projet doit pouvoir être refusé ou arrêté.

### Familles d'usage : de quoi parle-t-on ?

Sous le mot « IA » se rangent des techniques très différentes : systèmes à base de règles expertes, apprentissage automatique sur données structurées, apprentissage profond appliqué aux images ou aux signaux, grands modèles de langage capables de produire du texte. Le règlement européen retient une définition large, centrée sur la capacité d'un système à inférer, à partir des entrées qu'il reçoit, des sorties telles que prédictions, contenus, recommandations ou décisions. Pour l'établissement, la question utile n'est pas la technique mais l'usage : qui utilise le système, sur quelles données, avec quel degré d'autonomie, et que se passe-t-il quand il se trompe ?

| Famille | Exemple | Risque principal | Contrôle humain |
|---|---|---|---|
| Documentation | Synthèse, brouillon de courrier | Omission, invention | Relecture avant validation |
| Transcription | Dictée, note d'entretien | Contresens, captation | Correction par l'auteur |
| Codage | Suggestion de codes PMSI | Surcodage, biais | Validation par le DIM |
| Prévision | Afflux aux urgences, lits | Fausse confiance | Décision d'organisation |
| Aide à la décision | Détection en imagerie, alertes | Erreur clinique | Décision médicale |
| Recherche documentaire | Questions sur les procédures | Réponse périmée | Renvoi à la source |

L'aide à la documentation et la transcription sont les usages les plus demandés, parce qu'elles promettent de rendre du temps aux soignants. Leur risque est insidieux : une synthèse fluide qui omet une allergie ou attribue une parole au mauvais interlocuteur passe inaperçue si la relecture devient formelle. L'aide au codage accélère le travail du DIM mais peut déplacer le codage vers ce qui est rémunérateur plutôt que vers ce qui est exact. La prévision des flux — arrivées aux urgences, besoins en lits, absentéisme — porte sur des décisions d'organisation et non sur un patient, ce qui la rend moins sensible, à condition de ne pas oublier qu'un modèle entraîné sur les années passées ignore l'épidémie ou le cyclone à venir. L'aide à la décision clinique, enfin, relève presque toujours du dispositif médical et de son régime propre.

### Le cadre juridique : règlement IA, dispositifs médicaux, RGPD

Trois corps de règles se superposent sans se remplacer ; le {{ch:cadre-juridique}} les replace dans l'ensemble des textes applicables.

#### Le règlement européen sur l'intelligence artificielle

Le règlement (UE) 2024/1689 classe les systèmes selon leur risque : pratiques interdites, systèmes à haut risque, systèmes soumis à des obligations de transparence, autres systèmes. Parmi les interdictions figure la reconnaissance des émotions sur le lieu de travail, sauf pour des raisons médicales ou de sécurité. Sont à haut risque, notamment, les systèmes qui constituent un dispositif médical soumis à l'intervention d'un organisme notifié, ainsi que certains usages listés par le texte, dont le tri des patients dans les soins d'urgence. Le règlement distingue le fournisseur, qui met le système sur le marché, du déployeur, qui l'utilise sous sa responsabilité : l'hôpital est le plus souvent déployeur, mais devient fournisseur s'il développe et met en service son propre système. Le déployeur d'un système à haut risque doit l'utiliser conformément à la notice, confier le contrôle humain à des personnes compétentes, surveiller son fonctionnement, conserver les journaux et signaler les incidents graves ; les organismes publics doivent en outre, pour certains systèmes, analyser l'impact sur les droits fondamentaux.

| Échéance | Dispositions applicables |
|---|---|
| 1er août 2024 | Entrée en vigueur |
| 2 février 2025 | Pratiques interdites, maîtrise de l'IA |
| 2 août 2025 | Modèles d'IA à usage général |
| 2 août 2026 | Majorité des obligations, haut risque « par usage » |
| 2 août 2027 | Haut risque lié aux produits réglementés (DM) |

Ce calendrier est celui du texte initial. Des propositions de simplification présentées par la Commission européenne fin 2025 envisagent de décaler certaines échéances relatives aux systèmes à haut risque : les dates applicables doivent être vérifiées à la date de chaque projet. L'obligation de maîtrise de l'IA, applicable depuis février 2025 dans la rédaction initiale du texte, demande de former les personnes qui utilisent ces systèmes à leurs capacités et à leurs limites ; c'est de toute façon une condition de sécurité.

#### Logiciels et dispositifs médicaux

Un logiciel est un dispositif médical au sens du règlement (UE) 2017/745 lorsque son fabricant lui assigne une finalité médicale : diagnostic, prévention, surveillance, prédiction, pronostic ou traitement. La règle de classification propre aux logiciels place la plupart des logiciels d'aide à la décision diagnostique ou thérapeutique au moins en classe IIa, donc sous le contrôle d'un organisme notifié. Une interface d'IA ne devient pas un dispositif médical parce qu'elle est utilisée à l'hôpital, et un outil généraliste ne le devient pas parce qu'un médecin lui pose une question clinique ; mais l'utiliser hors de sa finalité déclarée transfère à l'établissement et au praticien une responsabilité que le fabricant n'assume plus. Les développements internes destinés à un usage clinique relèvent d'une exemption encadrée par le règlement, aux conditions strictes ; ils se qualifient avec l'ingénierie biomédicale (voir {{ch:infrastructures-dm}}).

#### RGPD et IA

Le RGPD continue de s'appliquer à chaque étape. La finalité et la base légale se définissent pour l'usage en soins et, séparément, pour tout entraînement ou réentraînement sur des données de patients, qui constitue une réutilisation soumise au cadre de la recherche ou des entrepôts (voir {{ch:donnees-pilotage}}). La minimisation interdit d'envoyer au modèle plus que nécessaire ; une analyse d'impact (article 35) est presque toujours requise, puisque se cumulent données sensibles, technologie innovante et souvent grande échelle. L'article 22 encadre les décisions fondées exclusivement sur un traitement automatisé produisant des effets significatifs : la décision clinique doit rester celle d'une personne habilitée. Les contrats de sous-traitance précisent localisation, sous-traitants ultérieurs, durée de conservation et interdiction de réutiliser les données pour entraîner les modèles du fournisseur. La CNIL publie depuis 2024 des recommandations pratiques sur les systèmes d'IA, à consulter dans leur version en vigueur.

### Santé mentale : des précautions supplémentaires

La psychiatrie concentre plusieurs facteurs qui rendent l'IA plus délicate qu'ailleurs. Le dossier y est fait de texte libre, riche d'éléments sur la vie intime, la famille, l'entourage et des tiers qui n'ont rien consenti ; les outils de synthèse et de pseudonymisation automatique y sont moins fiables. L'enregistrement d'un entretien pour transcription n'est jamais neutre : il peut modifier ce que la personne accepte de dire et altérer l'alliance thérapeutique, surtout chez des patients méfiants ou persécutés. Les soins sans consentement créent une asymétrie qui fragilise la portée d'un accord donné sur le moment : l'information doit être adaptée et le refus réellement possible, sans conséquence sur la prise en charge.

Les modèles prédictifs de risque suicidaire ou de violence posent un problème statistique autant qu'éthique. Pour un événement rare, même un modèle de bonne sensibilité produit une majorité de fausses alertes, avec un risque d'étiquetage durable de personnes déjà stigmatisées, et une alerte manquée peut être lue à tort comme une absence de risque. Les agents conversationnels de soutien psychologique destinés aux patients soulèvent des questions de gestion de crise, de dépendance et de qualification réglementaire. Rien de cela n'interdit l'innovation, mais chaque projet exige une évaluation clinique solide, l'avis des représentants des usagers et une attention particulière aux mineurs et aux majeurs protégés.

**Scénario fictif — Mangot-Vulcin.** Un éditeur propose un module qui écoute l'entretien en CMP et produit un brouillon de note. Le comité d'innovation accepte un pilote de trois mois dans deux CMP volontaires, sur la base du volontariat des soignants et du consentement explicite des patients, avec refus possible sans justification. L'audio est supprimé après 24 heures, le brouillon n'est versé au dossier qu'après validation, et chaque soignant note les corrections apportées. Au bout de six semaines, le bilan est contrasté : 30 % de temps de rédaction gagné en moyenne, mais trois omissions jugées graves par les médecins (une idée suicidaire exprimée à mi-voix, une mention de traitement arrêté, un propos attribué au patient au lieu de sa mère), et un patient sur quatre qui refuse l'enregistrement. Le comité décide de poursuivre uniquement pour les entretiens de suivi programmés, d'exclure les premiers entretiens et les situations de crise, et de fixer un critère d'arrêt explicite sur les omissions graves non détectées.

### Évaluer, surveiller, arrêter

#### Une progression par paliers

L'établissement gagne à progresser par paliers, chacun supposant une qualification complète et non une autorisation automatique.

| Palier | Exemple | Conditions avant essai |
|---|---|---|
| 1 — Administratif | Structurer une procédure générique | Corpus autorisé, relecture, aucune donnée patient |
| 2 — Pilotage agrégé | Explorer des tendances d'activité | Réidentification, qualité, avis du DIM |
| 3 — Dossier, soins | Synthèse utile à la prise en charge | AIPD, validation clinique, surveillance, arrêt |

#### Un protocole avant le test

Le protocole d'évaluation se rédige avant l'essai : jeu de cas autorisé et représentatif, y compris des situations rares ; métriques adaptées — sensibilité, spécificité, valeur prédictive positive, qui dépend de la fréquence de l'événement dans la population locale, calibration des probabilités ; taux d'omissions et d'erreurs graves pour les usages documentaires ; performance par sous-groupe pour détecter les biais ; charge de vérification humaine ; comparaison avec la pratique sans IA. Les performances annoncées par un fournisseur, mesurées ailleurs, ne se transposent pas : une validation locale est indispensable. Il faut aussi mesurer le biais d'automatisation, cette tendance à valider une proposition sans l'examiner dès que le système a souvent raison.

#### Surveiller et savoir arrêter

En production, un système se dégrade sans bruit : la population change, les pratiques de saisie évoluent, le fournisseur remplace le modèle par une nouvelle version. La surveillance suit les indicateurs du protocole, les retours des utilisateurs, les incidents et la distribution des erreurs, avec une revue à date fixe. Les critères d'arrêt sont écrits avant le déploiement, de même que la procédure de retour au fonctionnement sans IA ; cette réversibilité suppose de préserver les compétences et les circuits antérieurs. La décision d'arrêter doit pouvoir être prise sans drame : un pilote interrompu sur des critères annoncés est un succès de méthode.

> **ATTENTION** — Une réponse plausible n'est pas une réponse fiable. Si la vérification d'une sortie contre la source est impossible ou trop coûteuse en pratique, l'usage n'est pas sûr, quel que soit le gain de temps affiché.

### Risques de sécurité propres aux systèmes d'IA

Un système d'IA hérite de tous les risques d'une application — comptes, correctifs, sauvegardes, journaux — et en ajoute d'autres, que les analyses de risques classiques ignorent si l'on n'y prend garde (voir {{ch:appreciation-risques}}). Des référentiels ouverts comme le Top 10 de l'OWASP pour les applications de grands modèles de langage, ou les recommandations de sécurité publiées par l'ANSSI en 2024 pour l'IA générative, aident à les inventorier.

| Menace | Exemple hospitalier | Mesures principales |
|---|---|---|
| Fuite vers un service externe | Compte rendu collé dans un outil public | Outil autorisé, filtrage, formation |
| Injection de prompt | Consigne cachée dans un courrier entrant | Séparer données et instructions |
| Agent trop puissant | Assistant autorisé à écrire au dossier | Moindre privilège, validation humaine |
| Empoisonnement | Corpus de procédures altéré | Contrôle des sources, intégrité |
| Inférence sur le modèle | Retrouver un patient d'entraînement | Pas d'entraînement sur données brutes |
| Chaîne d'approvisionnement | Modèle téléchargé piégé | Sources vérifiées, analyse avant usage |
| Dépendance fournisseur | Changement de modèle ou de prix | Clauses, réversibilité, tests |

L'injection de prompt mérite une attention particulière, car elle n'a pas d'équivalent dans les applications classiques. Un modèle de langage ne distingue pas fiablement les instructions de son opérateur et le contenu qu'il traite : un document entrant, un courriel ou une page web peut contenir une consigne que le modèle exécutera. Le risque devient grave lorsque le système dispose d'outils — envoyer un message, modifier un enregistrement, consulter d'autres dossiers. La règle est de considérer tout contenu traité comme non fiable, de limiter strictement les droits du système à ceux de l'utilisateur qui l'emploie, et d'exiger une validation humaine pour toute action qui écrit ou transmet. La dépendance au fournisseur, enfin, est un risque de disponibilité et de souveraineté : un service hébergé hors de l'Union, dont le modèle change sans préavis, peut cesser de fonctionner comme prévu du jour au lendemain (voir {{ch:hebergement-hds-cloud}}).

### IA générative et usages non déclarés

Les assistants conversationnels grand public sont gratuits, performants et accessibles depuis n'importe quel téléphone. Les professionnels s'en servent pour reformuler un courrier, traduire une consigne pour un patient non francophone, résumer un article ou préparer une transmission. Ce *shadow AI* prolonge le *shadow IT* décrit au {{ch:domaines-connexes}}, avec une différence majeure : la donnée sort de l'établissement au moment même de l'usage, vers un service sans contrat, sans hébergement certifié et dont les conditions peuvent autoriser la réutilisation des contenus.

L'interdiction seule ne fonctionne pas : elle déplace l'usage vers les téléphones personnels et le rend invisible. Une politique efficace combine quatre leviers. D'abord une règle claire, intégrée à la charte informatique : aucune donnée de patient, d'agent ou de l'établissement dans un outil non autorisé. Ensuite une alternative autorisée — un assistant contractualisé, hébergé dans des conditions compatibles avec les données traitées, sans réutilisation pour l'entraînement —, car la demande est légitime. Puis des mesures techniques proportionnées : filtrage des services non autorisés depuis le réseau de l'établissement, prévention des fuites sur les postes. Enfin la formation, qui relève aussi de l'obligation de maîtrise de l'IA, et un canal de déclaration sans sanction pour les usages passés.

**Scénario fictif.** Au Centre hospitalier des Alizés, un interne des urgences colle dans un assistant public le courrier de sortie d'un patient pour en obtenir une version en anglais destinée à un touriste. Une collègue s'en inquiète et le signale. Le DPO qualifie l'événement de violation de données potentielle, évalue le risque pour la personne et documente sa décision quant à une notification à la CNIL dans le délai de 72 heures. Le retour d'expérience conduit à ouvrir l'accès à un outil de traduction autorisé, déjà disponible mais méconnu, et à ajouter un module de quinze minutes à l'accueil des internes.

### Télésanté : une innovation déjà installée

La télésanté rappelle qu'une innovation numérique peut devenir ordinaire. La téléconsultation est remboursée depuis 2018 et s'est généralisée pendant la crise sanitaire ; la téléexpertise permet à un professionnel de solliciter l'avis d'un confrère ; la télésurveillance médicale est entrée dans le droit commun en 2023 après une longue expérimentation ; le télésoin ouvre la pratique à distance aux auxiliaires médicaux et aux pharmaciens. En psychiatrie, la téléconsultation aide à maintenir le lien lorsque le déplacement est difficile, sans remplacer la rencontre lorsqu'elle est cliniquement nécessaire ; en territoire insulaire, elle rapproche les spécialistes des communes éloignées, au prix d'une dépendance accrue à la qualité des réseaux.

Les exigences de sécurité sont celles d'un service numérique de santé : authentification forte des professionnels, par exemple via Pro Santé Connect, identification fiable du patient avec l'INS, plateforme hébergée dans des conditions conformes au régime HDS, chiffrement des échanges, pas d'enregistrement sans finalité ni information, traçabilité de l'acte dans le dossier. La confidentialité dépend aussi du lieu : un patient en téléconsultation depuis une pièce partagée ne parle pas librement, et le soignant doit s'en assurer. Un mode dégradé — rappel téléphonique, report organisé — se prévoit pour les coupures de réseau, fréquentes en saison cyclonique.

> **NOTE** — Les outils de visioconférence grand public ne sont pas conçus pour la téléconsultation : identité des participants, hébergement des métadonnées et enregistrement y échappent au contrôle de l'établissement. Réservez la télésanté aux solutions qualifiées pour cet usage.

### Gouverner l'innovation : registre, rôles et feu vert

Un établissement doit savoir quels systèmes d'IA il utilise, pour quoi et sous la responsabilité de qui. Le registre des systèmes d'IA, distinct du registre des traitements mais relié à lui, en donne la vue d'ensemble ; chaque entrée tient en une page.

```yaml
systeme: assistant_note_entretien_cmp
finalite: brouillon de note d'entretien, validé par le soignant
famille: transcription et aide à la documentation
fournisseur: éditeur de DPI, module optionnel
role_etablissement: déployeur
qualification:
  dispositif_medical: non, pas de finalité diagnostique ou thérapeutique
  reglement_ia: obligations de transparence, à revérifier à chaque version
donnees: audio supprimé après 24 h ; note texte versée au DPI après validation
hebergement: certifié HDS, Union européenne, sans réutilisation des données
aipd: réalisée en mai 2026, revue annuelle
indicateurs: [omissions graves, taux de correction, temps gagné, refus]
critere_arret: une omission grave non détectée avant validation
proprietaire: chef de pôle ; référents DSI, DPO, RSSI
```

La décision de lancer un projet associe le métier et la direction médicale, le DIM lorsque les données d'activité sont en jeu, le DPO, le RSSI, l'ingénierie biomédicale si la qualification de dispositif médical est possible, et la direction, qui arbitre et finance. Avant tout essai sur données réelles, une liste de feu vert est parcourue ; une case non cochée donne lieu à une action datée ou à un refus, jamais à une autorisation implicite.

- [ ] Problème métier, bénéficiaires et mesure de réussite définis ; alternative sans IA examinée.
- [ ] Qualification au regard du règlement IA et du régime des dispositifs médicaux documentée.
- [ ] Finalité, base légale, information des personnes et AIPD validées avec le DPO.
- [ ] Hébergement, sous-traitants, localisation et non-réutilisation des données vérifiés.
- [ ] Analyse de risques de sécurité, droits du système et journalisation validés avec le RSSI.
- [ ] Protocole d'évaluation, critères d'arrêt et retour au fonctionnement sans IA approuvés.
- [ ] Coût complet, formation des utilisateurs et propriétaire du service attribués.

### Erreurs fréquentes

- **Le pilote technique pris pour une validation** — Une démonstration réussie sur dix cas choisis ne dit rien des erreurs rares ni de la charge de vérification réelle.
- **La relecture devenue formelle** — Le contrôle humain inscrit dans la procédure s'érode avec l'habitude ; il doit être mesuré, pas présumé.
- **L'oubli de la qualification** — Déployer un outil d'aide à la décision sans se demander s'il s'agit d'un dispositif médical, ni sous quelle version du règlement IA il tombe.
- **L'interdiction sans alternative** — Proscrire les assistants publics sans offrir d'outil autorisé, et pousser ainsi les usages vers les téléphones personnels.
- **Le contrat muet sur les données** — Accepter des conditions qui autorisent le fournisseur à réutiliser les contenus ou à changer de modèle sans préavis.
- **L'absence de critère d'arrêt** — Lancer un projet que personne ne saura arrêter, faute de seuils fixés à l'avance.

### En résumé

- L'usage, et non la technique, détermine le risque : qui utilise le système, sur quelles données, avec quelle autonomie et quelles conséquences en cas d'erreur.
- Le règlement IA, le règlement sur les dispositifs médicaux et le RGPD se cumulent ; le calendrier du règlement IA doit être vérifié à la date de chaque projet.
- L'hôpital est généralement déployeur, mais devient fournisseur lorsqu'il développe ses propres systèmes ; l'entraînement sur données de patients est une réutilisation encadrée.
- La santé mentale appelle des précautions renforcées : texte libre sensible, tiers, enregistrement des entretiens, prédiction d'événements rares, consentement fragile.
- Un protocole d'évaluation locale, une surveillance continue et des critères d'arrêt écrits à l'avance conditionnent tout déploiement.
- Les risques propres à l'IA — fuite vers des services externes, injection de prompt, agents trop puissants, dépendance fournisseur — s'ajoutent aux risques classiques.
- Le *shadow AI* se traite par une règle claire, une alternative autorisée, des mesures techniques proportionnées et la formation.
- Un registre des systèmes d'IA et une liste de feu vert partagée entre métier, DIM, DPO, RSSI et direction structurent la gouvernance de l'innovation.
