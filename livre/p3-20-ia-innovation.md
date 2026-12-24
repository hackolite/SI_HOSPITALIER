## Intelligence artificielle et innovation avec discernement

L'intelligence artificielle est entrée à l'hôpital par plusieurs portes à la fois : logiciels d'imagerie marqués CE, modules de transcription proposés par les éditeurs, outils de prévision des flux et, depuis 2023, assistants conversationnels que les professionnels utilisent parfois sans en parler à personne. Ce chapitre propose une méthode pour trier ces usages sans enthousiasme naïf ni refus de principe. Il distingue les familles d'usage et leurs niveaux de risque, étudie de près trois cas — détection en imagerie, prévision des flux, rédaction assistée —, résume le cadre juridique — règlement européen sur l'IA, dispositifs médicaux, RGPD —, examine les spécificités de la santé mentale, décrit comment évaluer, surveiller et arrêter un système, puis traite les risques de sécurité propres à l'IA, l'IA générative non déclarée, la télésanté et la télémédecine, et la gouvernance de l'innovation. Le fil conducteur est simple : une innovation est une hypothèse à vérifier, et tout projet doit pouvoir être refusé ou arrêté.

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

### Trois cas d'usage examinés de près

Les familles d'usage restent abstraites tant qu'on ne les confronte pas à un service réel. Trois cas, parmi les plus proposés aux établissements, montrent les questions à poser avant, pendant et après un déploiement : la détection d'anomalies en imagerie, la prévision des flux de patients, la rédaction assistée de comptes rendus et de courriers. Aucune solution du marché n'est citée : seule la méthode importe, et elle vaut au-delà de ces trois exemples.

#### Aide au diagnostic en imagerie

Les logiciels qui repèrent des fractures sur des radiographies standard ou des nodules pulmonaires au scanner sont parmi les plus diffusés. Leur finalité étant diagnostique, ce sont des dispositifs médicaux, en général de classe IIa ou supérieure, et des systèmes à haut risque au sens du règlement sur l'IA (voir la section suivante). Leur notice fixe une finalité et des limites — âge des patients, régions anatomiques, types d'examens, présence de plâtre ou de matériel — qu'il faut connaître avant de choisir les examens à analyser : un logiciel validé chez l'adulte n'a rien à dire d'une radiographie d'enfant.

L'intégration conditionne l'usage. Les examens partent de l'appareil ou du système d'archivage et de transmission d'images (PACS, pour *picture archiving and communication system*) vers le logiciel, sur site ou chez un hébergeur, au format DICOM (*Digital Imaging and Communications in Medicine*) ; les résultats reviennent sous forme d'objets DICOM — images annotées, rapports structurés — et parfois d'un signal dans la liste de travail du système d'information radiologique (RIS). Des profils d'IHE (*Integrating the Healthcare Enterprise*) consacrés aux résultats d'IA, encore récents, normalisent ces échanges (état à vérifier) ; les bases figurent au {{ch:plateaux-techniques-urgences}}. La recette vérifie trois points : le résultat porte sur le bon examen du bon patient, il arrive avant la lecture, et son absence se voit. Un examen sans marque ne doit jamais être lu comme négatif : il n'a peut-être pas été analysé.

La place du logiciel dans la décision se choisit et s'écrit. En second lecteur, le radiologue interprète puis consulte le résultat ; en lecture concurrente, il le voit d'emblée, au risque de s'y ancrer ; en tri, le logiciel réordonne la liste de travail pour faire lire d'abord les examens suspects ; la nuit aux urgences, il éclaire l'urgentiste en attendant l'interprétation du radiologue, qui reste due. Chaque mode a son risque propre : le tri retarde les examens jugés normaux, la lecture concurrente nourrit le biais d'automatisation, l'aide à l'urgentiste peut faire sortir un patient sur la foi d'un résultat négatif.

Les performances annoncées proviennent d'études menées ailleurs, sur d'autres appareils et d'autres populations. L'évaluation locale commence par une analyse rétrospective de quelques centaines d'examens relus, se poursuit par une phase silencieuse où le logiciel tourne sans que ses résultats soient affichés, puis par un déploiement limité. Sensibilité et spécificité se mesurent par sous-groupe — âge, appareil, région anatomique —, mais l'utilisateur vit surtout la valeur prédictive positive (VPP), part des alertes fondées, et la valeur prédictive négative (VPN), part des résultats négatifs exacts. Toutes deux dépendent de la prévalence de l'anomalie dans la population examinée. L'extrait suivant les calcule par le théorème de Bayes pour un logiciel annoncé à 95 % de sensibilité et 90 % de spécificité.

```python
def valeurs_predictives(
    sensibilite: float, specificite: float, prevalence: float
) -> tuple[float, float]:
    """Valeurs prédictives positive et négative (théorème de Bayes)."""
    vrais_positifs = sensibilite * prevalence
    faux_positifs = (1 - specificite) * (1 - prevalence)
    vrais_negatifs = specificite * (1 - prevalence)
    faux_negatifs = (1 - sensibilite) * prevalence
    vpp = vrais_positifs / (vrais_positifs + faux_positifs)
    vpn = vrais_negatifs / (vrais_negatifs + faux_negatifs)
    return vpp, vpn


def pourcent(valeur: float) -> str:
    return f"{100 * valeur:.1f} %".replace(".", ",")


SENSIBILITE, SPECIFICITE = 0.95, 0.90  # performances annoncées (fictives)
LIGNE = "{:<10}  {:>6}  {:>6}  {:>7}  {:>7}  {:>7}"

print(LIGNE.format("Prévalence", "VPP", "VPN", "Alertes", "Fausses", "Manqués"))
for prevalence in (0.02, 0.10, 0.30):
    vpp, vpn = valeurs_predictives(SENSIBILITE, SPECIFICITE, prevalence)
    vraies = round(1000 * SENSIBILITE * prevalence)  # pour 1 000 examens
    fausses = round(1000 * (1 - SPECIFICITE) * (1 - prevalence))
    manques = round(1000 * (1 - SENSIBILITE) * prevalence)
    taux = [pourcent(prevalence), pourcent(vpp), pourcent(vpn)]
    print(LIGNE.format(*taux, vraies + fausses, fausses, manques))
```

L'exécution produit le résultat suivant.

```text
Prévalence     VPP     VPN  Alertes  Fausses  Manqués
2,0 %       16,2 %  99,9 %      117       98        1
10,0 %      51,4 %  99,4 %      185       90        5
30,0 %      80,3 %  97,7 %      355       70       15
```

Le même logiciel émet, pour 1 000 examens, 117 alertes dont 98 fausses lorsque l'anomalie touche 2 % des patients — plus de cinq fausses alertes pour une vraie —, alors qu'à 30 % de prévalence quatre alertes sur cinq sont fondées. La VPN reste élevée, mais une à quinze lésions pour 1 000 examens échappent au logiciel : un résultat négatif ne dispense pas de lecture. Or une radiographie de cheville prescrite largement aux urgences n'a pas la prévalence d'un examen demandé par un chirurgien orthopédiste. Le seuil de détection, lorsqu'il est réglable, se fixe avec les radiologues au vu des chiffres locaux, non de ceux de la brochure.

En production, la surveillance suit la part d'examens signalés, les discordances entre logiciel et radiologue — un champ structuré « concordant » ou « discordant » dans le compte rendu les rend mesurables — et un audit périodique d'examens négatifs relus ; elle requalifie le système sur un jeu de cas locaux à chaque nouvelle version et à chaque changement d'appareil. Une dérive de la part d'alertes signale souvent un changement en amont : nouveau capteur, nouveau protocole, nouvelle population. Les incidents relèvent de la matériovigilance ; l'information du patient et la responsabilité des professionnels sont traitées au {{ch:cadre-juridique}}.

#### Prévoir les flux de patients

Prévoir les arrivées aux urgences, les besoins en lits ou les sorties du lendemain sert l'organisation : renforts, ouverture de lits, programmation. Ces outils ne visent aucun patient : ils relèvent en principe de la décision d'organisation plutôt que du dispositif médical (qualification à confirmer pour chaque produit). Ils s'alimentent de l'historique des passages et des séjours, du calendrier — jour de la semaine, vacances scolaires, jours fériés —, parfois de la météo ou de données de surveillance épidémiologique ; des comptages agrégés suffisent, sans donnée nominative. L'horizon commande l'usage : quelques heures pour la gestion des lits, quelques jours pour les plannings, quelques semaines pour préparer l'été ou une épidémie saisonnière.

Un modèle de prévision se compare obligatoirement à une méthode naïve de référence : la valeur du même jour de la semaine précédente, ou la moyenne des quatre mêmes jours précédents. L'erreur absolue moyenne, écart moyen entre prévu et réalisé exprimé en passages ou en lits, se calcule sur une période que le modèle n'a pas apprise, et aussi sur les jours de forte affluence, ceux qui comptent. Un modèle qui se trompe de 14 passages par jour quand la méthode naïve se trompe de 15 ne paie ni son contrat ni sa complexité. Le critère d'arrêt en découle, par exemple un gain inférieur à 10 % sur la méthode naïve pendant trois mois.

En cellule de gestion des lits, la prévision s'affiche avec une fourchette plutôt qu'un chiffre unique, à côté du réalisé de la veille, et nourrit une décision humaine prévue par le plan de gestion des tensions hospitalières ; elle ne déclenche rien seule. Ses limites sont connues : une épidémie nouvelle, un cyclone, une grève ou l'extension de la régulation préalable des urgences par le service d'aide médicale urgente (SAMU-centre 15) bouleversent les flux, et l'ouverture ou la fermeture d'un service rend l'historique trompeur. L'expérience de l'équipe reprend alors la main, et le modèle se réévalue une fois la situation stabilisée.

#### Rédiger des comptes rendus et des courriers

Les grands modèles de langage promettent de rendre du temps de rédaction : transcrire une consultation ou un entretien, synthétiser un séjour, préparer un brouillon de lettre de liaison à partir du dossier patient informatisé (DPI). La chaîne comporte cinq étapes, chacune avec son risque.

```text
Captation : micro, dictée ou documents du dossier, après information
  -> transcription : parole en texte, attribution des locuteurs
  -> génération : brouillon structuré selon un modèle de document
  -> relecture : l'auteur confronte le brouillon à la source et corrige
  -> signature : validation nominative, versement au DPI, envoi
```

Patients et professionnels sont informés de l'usage de l'outil, et le patient peut refuser l'enregistrement sans conséquence sur sa prise en charge ; les modalités d'information et les instances représentatives à consulter se vérifient avec le délégué à la protection des données (DPO) et la direction des ressources humaines. Audio, transcription et brouillon sont des données de santé : hébergement certifié pour l'hébergement de données de santé (HDS) lorsque le service est externalisé (voir {{ch:hebergement-hds-cloud}}), interdiction contractuelle de réutiliser les contenus pour entraîner les modèles du fournisseur, conservation brève de l'audio, liste des sous-traitants. Aucun brouillon n'entre au DPI ni ne quitte l'établissement avant signature.

| Type d'erreur | Exemple | Pourquoi elle échappe à la relecture |
|---|---|---|
| Omission | Allergie dite oralement, absente de la synthèse | Rien n'attire l'œil sur ce qui manque |
| Invention | Examen « normal » jamais réalisé | Le texte est fluide et plausible |
| Mauvaise attribution | Propos de l'aidant attribué au patient | La transcription mêle les voix |
| Négation inversée | « Pas de douleur thoracique » devenu « douleur thoracique » | Un seul mot change le sens |
| Confusion temporelle | Traitement arrêté présenté comme en cours | La chronologie se perd dans la synthèse |
| Chiffre, unité, côté | Dose, latéralité ou date erronée | Erreur ponctuelle dans un texte juste |

La relecture doit être réelle et non formelle : l'auteur confronte le brouillon à ce qu'il a entendu ou au dossier, il ne se contente pas de le trouver bien écrit. Elle se mesure : chaque mois, un pair relit contre la source un échantillon — par exemple vingt documents par service — et l'on compte, par type et par gravité, les erreurs restées après signature. Le temps gagné se mesure sur toute la chaîne, relecture comprise : un gain absorbé par une relecture minutieuse reste un résultat honnête, une relecture qui raccourcit trop vite est un signal d'alerte. La responsabilité du signataire et celle de l'établissement sont traitées au {{ch:cadre-juridique}}.

#### Synthèse des trois cas

| Cas | Bénéfice attendu | Risque principal | Indicateur d'évaluation | Condition d'arrêt |
|---|---|---|---|---|
| Détection en imagerie | Moins de lésions manquées, lecture priorisée | Fausses alertes à faible prévalence, examen non analysé lu comme négatif | VPP et VPN locales, discordances, délai de lecture | VPP ou VPN sous le seuil convenu, dérive inexpliquée |
| Prévision des flux | Renforts et lits anticipés | Fausse confiance lors d'une rupture | Erreur absolue moyenne comparée à la méthode naïve | Gain insuffisant sur la méthode naïve pendant la période convenue |
| Rédaction assistée | Temps de rédaction rendu aux soignants | Omission ou invention signée sans relecture réelle | Erreurs après signature sur échantillon, temps total | Une erreur grave signée, ou relecture devenue formelle |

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

La qualification d'un logiciel comme dispositif médical au sens du règlement (UE) 2017/745 dépend de la destination que lui assigne son fabricant. La règle 11 classe en principe les logiciels d'aide à la décision diagnostique ou thérapeutique au moins en classe IIa, avec intervention d'un organisme notifié. Une interface d'IA ne devient pas un dispositif médical parce qu'elle est utilisée à l'hôpital. Un usage hors de la destination déclarée peut engager la responsabilité de l'établissement ou du praticien, sans exonérer automatiquement le fabricant. Pour un développement interne, l'équipe examine la qualification et les conditions du régime particulier de fabrication interne avec l'ingénierie biomédicale et la direction juridique (voir {{ch:infrastructures-dm}} et {{ch:cadre-juridique}}).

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

### Télésanté et télémédecine : une innovation déjà installée

La télésanté rappelle qu'une innovation numérique peut devenir ordinaire. La téléconsultation est remboursée depuis 2018 et s'est généralisée pendant la crise sanitaire ; la téléexpertise permet à un professionnel de solliciter l'avis d'un confrère ; la télésurveillance médicale est entrée dans le droit commun en 2023 après une longue expérimentation ; le télésoin ouvre la pratique à distance aux auxiliaires médicaux et aux pharmaciens. En psychiatrie, la téléconsultation aide à maintenir le lien lorsque le déplacement est difficile, sans remplacer la rencontre lorsqu'elle est cliniquement nécessaire ; en territoire insulaire, elle rapproche les spécialistes des communes éloignées, au prix d'une dépendance accrue à la qualité des réseaux.

#### Cinq actes de télémédecine et le télésoin

Le Code de la santé publique définit la télémédecine à l'article L6316-1, issu de la loi n° 2009-879 du 21 juillet 2009 portant réforme de l'hôpital et relative aux patients, à la santé et aux territoires ; le décret n° 2010-1229 du 19 octobre 2010 en a précisé les actes à l'article R6316-1 (rédaction en vigueur à vérifier). La loi n° 2019-774 du 24 juillet 2019 a réuni télémédecine et télésoin sous la notion de télésanté, le télésoin étant précisé par un décret de 2021 (à vérifier).

| Acte | Définition | Acteurs | Exigences clés pour le système d'information |
|---|---|---|---|
| Téléconsultation | Consultation d'un patient à distance par un professionnel médical | Patient, éventuellement assisté ; médecin | Vidéotransmission sécurisée, identité nationale de santé (INS), compte rendu au dossier |
| Téléexpertise | Avis sollicité auprès d'un ou plusieurs confrères, hors présence du patient | Requérant, requis | Échange sécurisé de pièces, réponse tracée, délai convenu |
| Télésurveillance médicale | Interprétation à distance de données de suivi, suivie le cas échéant de décisions | Patient, opérateur de télésurveillance, fournisseur | Réception des données, alertes, escalade, traçabilité |
| Téléassistance médicale | Assistance à distance d'un professionnel pendant un acte | Professionnel sur place, médecin à distance | Liaison de qualité, disponibilité, consignes tracées |
| Régulation médicale | Réponse médicale apportée dans le cadre de la régulation | Appelant, médecin régulateur du SAMU-centre 15 | Enregistrement des appels, dossier de régulation, continuité |
| Télésoin | Soin à distance par un pharmacien ou un auxiliaire médical | Patient, pharmacien ou auxiliaire médical | Exigences de la téléconsultation, adaptées à l'acte |

#### Organiser une activité de télémédecine à l'hôpital

Une activité de télémédecine se construit comme toute activité de soins : un projet médical d'abord — avis spécialisés pour les établissements d'hébergement pour personnes âgées dépendantes (EHPAD), suivi de patients éloignés, consultations de psychiatrie dans les communes isolées —, une organisation ensuite. Pour la téléexpertise et la téléassistance, les partenaires gagnent à fixer par écrit spécialités, plages, délais de réponse, responsabilités et rémunération.

Côté hôpital, il faut réserver des plages, vérifier l'identité du patient sans confondre ce contrôle avec la qualification de l'INS (voir {{ch:identite-admissions}}), informer la personne et recueillir son consentement selon les règles de l'acte concerné. Le dossier conserve le compte rendu, les actes et prescriptions, l'identité des professionnels, la date, l'heure et les incidents techniques éventuels. La transmission aux correspondants habilités s'organise par un canal adapté, par exemple la messagerie sécurisée de santé (MSSanté). Les conditions de facturation sont à examiner dès la conception (voir {{ch:activite-facturation-supports}}) ; la part de responsabilité du requérant et du requis est traitée au {{ch:cadre-juridique}}.

Les groupements régionaux d'appui au développement de la e-santé (GRADeS), opérateurs des agences régionales de santé (ARS), proposent souvent une plateforme régionale de télémédecine — téléconsultation, téléexpertise, parfois télésurveillance —, avec authentification des professionnels et hébergement conforme. Elle épargne à chaque établissement l'achat de sa propre solution et facilite les échanges entre structures ; sa limite habituelle est l'intégration au DPI — identité, rendez-vous, comptes rendus —, sans laquelle tout se saisit deux fois. Le choix entre plateforme régionale et module du dossier patient se fait de préférence à l'échelle du groupement hospitalier de territoire (voir {{ch:ght}}).

#### Télésurveillance : organiser la réception des alertes

L'expérimentation évoquée plus haut, le programme ETAPES (Expérimentations de télémédecine pour l'amélioration des parcours en santé), a précédé l'entrée de la télésurveillance médicale dans le droit commun au 1er juillet 2023 (date à vérifier). L'Assurance maladie la prend désormais en charge pour des activités inscrites sur une liste fixée par arrêté après avis de la Haute Autorité de santé (HAS) — insuffisance cardiaque, rénale ou respiratoire, diabète, prothèses cardiaques implantables, par exemple —, au moyen de forfaits versés à l'opérateur de télésurveillance, médecin ou équipe qui interprète les données, et à l'exploitant du dispositif médical numérique, dont la conformité aux référentiels d'interopérabilité et de sécurité est vérifiée par l'Agence du numérique en santé (ANS) (liste, montants et modalités à vérifier).

Le point critique tient moins à la technique qu'à l'organisation des alertes. Il faut décider qui les reçoit, à quelles heures, dans quel délai elles sont traitées, comment elles remontent vers un médecin, ce qui se passe la nuit et le week-end, et dire clairement au patient que la télésurveillance n'est pas un service d'urgence : devant un symptôme grave, il appelle le 15. Les seuils se personnalisent, faute de quoi un flot d'alertes sans portée épuise l'équipe ; l'absence de données — capteur déchargé, patient qui ne transmet plus — est elle-même une alerte. Chaque alerte et sa suite se tracent dans le DPI. En saison cyclonique, la liste des patients à rappeler se prépare avant les coupures de réseau. Les objets connectés, leur sécurité et la chaîne technique de la télésurveillance sont traités au {{ch:infrastructures-dm}}.

#### Sécurité, confidentialité et mode dégradé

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
- [ ] Performances vérifiées localement : valeurs prédictives à la prévalence observée, ou gain mesuré sur une méthode naïve pour une prévision.
- [ ] Coût complet, formation des utilisateurs et propriétaire du service attribués.

### Erreurs fréquentes

- **Le pilote technique pris pour une validation** — Une démonstration réussie sur dix cas choisis ne dit rien des erreurs rares ni de la charge de vérification réelle.
- **La relecture devenue formelle** — Le contrôle humain inscrit dans la procédure s'érode avec l'habitude ; il doit être mesuré, pas présumé.
- **L'oubli de la qualification** — Déployer un outil d'aide à la décision sans se demander s'il s'agit d'un dispositif médical, ni sous quelle version du règlement IA il tombe.
- **L'interdiction sans alternative** — Proscrire les assistants publics sans offrir d'outil autorisé, et pousser ainsi les usages vers les téléphones personnels.
- **Le contrat muet sur les données** — Accepter des conditions qui autorisent le fournisseur à réutiliser les contenus ou à changer de modèle sans préavis.
- **L'absence de critère d'arrêt** — Lancer un projet que personne ne saura arrêter, faute de seuils fixés à l'avance.
- **La performance sans référence** — Juger un logiciel d'imagerie sur la sensibilité de la brochure sans calculer sa valeur prédictive positive à la prévalence locale, ou un modèle de prévision sans le comparer à une méthode naïve.
- **La télésurveillance sans organisation des alertes** — Équiper des patients sans avoir décidé qui reçoit les alertes, dans quel délai, la nuit et le week-end, ni ce que signifie l'absence de données.

### En résumé

- L'usage, et non la technique, détermine le risque : qui utilise le système, sur quelles données, avec quelle autonomie et quelles conséquences en cas d'erreur.
- Le règlement IA, le règlement sur les dispositifs médicaux et le RGPD se cumulent ; le calendrier du règlement IA doit être vérifié à la date de chaque projet.
- L'hôpital est généralement déployeur, mais devient fournisseur lorsqu'il développe ses propres systèmes ; l'entraînement sur données de patients est une réutilisation encadrée.
- La santé mentale appelle des précautions renforcées : texte libre sensible, tiers, enregistrement des entretiens, prédiction d'événements rares, consentement fragile.
- Un protocole d'évaluation locale, une surveillance continue et des critères d'arrêt écrits à l'avance conditionnent tout déploiement.
- Un détecteur performant multiplie les fausses alertes à faible prévalence ; une prévision ne vaut que par son gain sur une méthode naïve ; un compte rendu généré ne vaut que par une relecture réelle et mesurée.
- Les risques propres à l'IA — fuite vers des services externes, injection de prompt, agents trop puissants, dépendance fournisseur — s'ajoutent aux risques classiques.
- Le *shadow AI* se traite par une règle claire, une alternative autorisée, des mesures techniques proportionnées et la formation.
- La télésanté réunit la télémédecine, qui recouvre cinq actes, et le télésoin. Elle exige une identification fiable, une traçabilité au dossier et, pour la télésurveillance, une organisation explicite des alertes.
- Un registre des systèmes d'IA et une liste de feu vert partagée entre métier, DIM, DPO, RSSI et direction structurent la gouvernance de l'innovation.
