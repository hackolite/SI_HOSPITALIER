## Dossier patient, prescription et circuit du médicament

Le dossier patient informatisé (DPI) est l'application que les soignants ouvrent le plus souvent et celle dont l'indisponibilité se ressent le plus vite. Il porte la continuité des soins, la coordination entre professionnels et la preuve de ce qui a été décidé et fait. Le circuit du médicament, qui va de la prescription à l'administration, en est la partie la plus exigeante : chaque étape engage un professionnel différent, et une erreur peut nuire directement au patient. Ce chapitre décrit le rôle du DPI, les spécificités du dossier en psychiatrie, le circuit du médicament et la conciliation des traitements, puis les droits d'accès, les droits des personnes, les tests en situation réelle et le cycle de vie des applications cliniques.

### Le rôle du dossier patient informatisé

Le DPI rassemble ou rend accessibles les informations nécessaires à la prise en charge : observations médicales et paramédicales, prescriptions, résultats, comptes rendus, transmissions, courriers. Il ne se confond ni avec le dossier administratif, ni avec un simple stockage de documents, ni avec le dossier médical partagé national, qui ne reçoit qu'une partie des documents et obéit à ses propres règles. Le Code de la santé publique fixe le contenu minimal du dossier médical constitué dans les établissements de santé (article R1112-2, à consulter dans sa version en vigueur) ; le logiciel doit permettre de le constituer sans que la conformité dépende de la mémoire de chacun.

Un dossier utile présente la bonne information au bon professionnel, au bon moment, dans le bon contexte. Cela suppose de conserver pour chaque élément son auteur, sa date, sa provenance et son statut. Une note en cours de rédaction, une prescription active, un compte rendu validé et un résultat corrigé n'ont pas la même valeur opérationnelle, et l'interface doit le montrer sans ambiguïté.

| Statut | Signification | Règle de gestion |
|---|---|---|
| Brouillon | En cours de rédaction | Visible de l'auteur seul ou signalé |
| Validé ou signé | Engage son auteur | Non modifiable en place |
| Corrigé | Remplace une version | Ancienne version conservée, liée |
| Annulé | Erreur de saisie ou de dossier | Retiré de l'affichage, tracé |
| Importé | Provenant d'un tiers | Source et date d'origine visibles |

La structuration permet les contrôles, les calculs, les alertes et les échanges ; le texte libre reste indispensable au raisonnement clinique et à la nuance. Des champs obligatoires mal conçus produisent des valeurs fictives et du copier-coller, qui finit par présenter une observation ancienne comme nouvelle. La qualité clinique du contenu reste une responsabilité des professionnels : le logiciel facilite la complétude, il ne décide pas de la pertinence.

> **NOTE** — Le DPI, le DMP et Mon espace santé ne sont pas des copies l'un de l'autre. Le DPI est l'outil de travail de l'établissement ; le DMP reçoit les documents utiles à la coordination, référencés par une INS qualifiée (voir {{ch:identite-admissions}}) ; leurs règles d'alimentation et de masquage sont décrites au {{ch:interoperabilite}}.

### Familles applicatives et choix de conception

Autour du DPI gravitent la gestion administrative, la prescription et la pharmacie, le laboratoire et l'imagerie, les urgences et le bloc lorsqu'ils existent, le codage de l'activité, la gestion des lits et les outils de coordination. Selon les établissements, ces fonctions sont couvertes par une suite intégrée ou par des applications spécialisées reliées par des interfaces ; la première réduit les flux mais accroît la dépendance à un éditeur, les secondes offrent la profondeur fonctionnelle au prix d'une intégration exigeante. Un établissement de santé mentale n'a pas les mêmes besoins qu'un MCO : agenda multiprofessionnel, suivi ambulatoire sur des années, actes juridiques des soins sans consentement, activités de groupe et visites à domicile y pèsent plus que la programmation de bloc.

Lorsque le logiciel ne correspond pas à une pratique, il faut d'abord qualifier l'écart : exigence légale, pratique clinique essentielle, préférence locale ou habitude historique. L'écart se traite alors par paramétrage, évolution du processus, formation, interface ou, en dernier recours, développement spécifique. Ce dernier renchérit chaque montée de version et complique la réversibilité ; il ne se justifie que pour un besoin durable et documenté. Les démonstrations d'éditeurs se conduisent sur les scénarios du terrain, cas d'erreur compris (voir {{ch:achats-exploitation}}).

### Le dossier en psychiatrie

#### Un dossier qui porte des actes juridiques

En psychiatrie, certaines prises en charge relèvent des soins sans consentement. Pour paramétrer le dossier, il faut notamment distinguer trois situations : l'admission à la demande d'un tiers, y compris selon la procédure d'urgence ; l'admission en cas de péril imminent pour la santé de la personne lorsqu'il est impossible d'obtenir une telle demande ; et les soins sur décision du représentant de l'État. Imposer une demande de tiers dans le deuxième cas bloquerait précisément la procédure prévue pour son absence (articles L3212-1, L3212-3 et L3213-1 du Code de la santé publique).

Les pièces et les échéances dépendent du régime et de l'évolution de la mesure : demande du tiers lorsqu'elle est requise, certificats médicaux initiaux puis à 24 heures et 72 heures, décisions du directeur ou arrêtés préfectoraux, avis motivés, notifications des droits au patient, saisine du juge judiciaire, ordonnances, programmes de soins en cas de prise en charge ambulatoire. Le dossier doit relier ces pièces au patient et à la mesure, calculer et afficher les échéances, alerter avant leur dépassement et conserver la preuve de chaque notification. Un certificat produit en retard ou une notification non tracée peut conduire le juge à ordonner la mainlevée : l'enjeu n'est pas seulement documentaire. Avant de dématérialiser le registre légal des soins sans consentement, vérifier les conditions applicables avec le service juridique et les autorités de contrôle, notamment pour l'intégrité et l'horodatage des inscriptions.

#### Isolement et contention

L'isolement et la contention sont des pratiques de dernier recours, encadrées par l'article L3222-5-1 du Code de la santé publique, réécrit à plusieurs reprises depuis 2016, notamment en 2020 et en 2022 à la suite de décisions du Conseil constitutionnel ; les durées maximales, les modalités de renouvellement et les cas d'information ou de saisine du juge sont à vérifier dans la version en vigueur. Le texte impose un registre, tenu dans chaque établissement, qui mentionne pour chaque mesure le psychiatre qui l'a décidée, sa date et son heure, sa durée et les professionnels qui ont assuré la surveillance ; un rapport annuel en est tiré. Le SI doit donc enregistrer chaque décision et chaque renouvellement comme un acte horodaté et signé, produire le registre sans ressaisie, et calculer des indicateurs (nombre de mesures, durées, patients concernés) qui alimentent aussi le recueil d'information médicalisé en psychiatrie (RIM-P). Un registre reconstitué a posteriori à partir de notes libres ne permet ni le contrôle ni l'amélioration des pratiques.

| Pièce ou donnée | Produite par | Exigence pour le SI |
|---|---|---|
| Certificats médicaux | Psychiatres | Échéances calculées, signature |
| Décision d'admission | Directeur ou préfet | Lien à la mesure, horodatage |
| Notification des droits | Équipe soignante | Preuve de remise, date |
| Saisine et décision du juge | Établissement, juge | Suivi des délais, archivage |
| Mesure d'isolement ou de contention | Psychiatre | Registre automatique, surveillance |

#### Partager juste ce qu'il faut

Le dossier de santé mentale contient des éléments d'une sensibilité particulière : histoire familiale, propos rapportés de tiers, éléments judiciaires, addictions. Le partage avec les partenaires du secteur (centres médico-psychologiques, médecins traitants, structures médico-sociales) repose sur la notion d'équipe de soins et sur l'information de la personne ; il doit rester proportionné. Le DPI doit permettre de distinguer ce qui sert la coordination de ce qui relève du suivi spécialisé, sans pour autant fragmenter le dossier au point que l'information vitale (traitement en cours, risque suicidaire évalué) ne circule plus.

**Scénario fictif — Mangot-Vulcin.** L'établissement tient le registre d'isolement et de contention sur un tableur partagé, alimenté en fin de poste à partir des transmissions. Lors d'une revue, la direction des soins constate des mesures sans heure de fin et des renouvellements absents. Le projet retenu intègre au DPI un formulaire de décision horodaté, signé par le psychiatre, des rappels de réévaluation affichés à l'équipe et une surveillance tracée au fil de l'eau ; le registre et le rapport annuel sont produits par requête. La recette, menée avec des soignants de nuit, révèle qu'aucun poste n'est disponible dans la zone d'isolement : une tablette dédiée, rattachée au réseau sécurisé, est ajoutée. Six mois plus tard, la complétude du registre est mesurée chaque mois et présentée en commission des usagers sous forme agrégée.

### Le circuit du médicament : prescrire, dispenser, administrer

Le circuit du médicament comprend la prescription, l'analyse pharmaceutique, la dispensation, la préparation, l'administration et la surveillance. L'arrêté du 6 avril 2011 relatif au management de la qualité de la prise en charge médicamenteuse et aux médicaments dans les établissements de santé en fixe le cadre organisationnel. Chaque étape a ses acteurs, ses données et ses statuts, et le SI doit rendre visible ce qui s'est réellement passé, pas seulement ce qui était prévu.

| Étape | Acteur | Statut tracé | Risque typique |
|---|---|---|---|
| Prescription | Médecin, sage-femme | Prescrit, modifié, arrêté | Dose, unité, mauvais patient |
| Analyse | Pharmacien | Validé, avis émis | Analyse sans contexte clinique |
| Dispensation | Pharmacie, préparateur | Délivré | Confusion de présentation |
| Administration | Infirmier | Administré, refusé, non fait | Omission, horaire, double dose |
| Surveillance | Équipe de soins | Effet, événement | Signal non relié au traitement |

#### Prescription

La prescription informatisée supprime les problèmes de lisibilité et permet des contrôles automatiques, mais introduit ses propres erreurs : sélection du mauvais produit dans une liste, unité par défaut inadaptée, prescription dans le dossier ouvert d'un autre patient. Elle doit préciser médicament, dose, voie, rythme, durée et conditions particulières. En psychiatrie, les prescriptions conditionnelles (« si besoin », en cas d'agitation ou d'anxiété) sont fréquentes : le logiciel doit imposer la condition, l'intervalle minimal et la dose maximale par 24 heures, faute de quoi l'administration repose sur l'interprétation de chacun. Les traitements nécessitant une surveillance biologique, comme la clozapine ou le lithium, appellent un lien avec les résultats du laboratoire.

#### Analyse pharmaceutique et dispensation

Le pharmacien analyse les prescriptions avec un accès suffisant au contexte (fonction rénale, poids, allergies, traitements antérieurs) ; une analyse sur la seule liste des produits manque les contre-indications. La dispensation peut être globale, pour une dotation de service, ou nominative, jusqu'à la dispensation journalière individuelle, éventuellement automatisée ; elle s'appuie sur un livret thérapeutique, des équivalences et des substitutions qu'il faut maintenir dans le référentiel. Les logiciels d'aide à la prescription s'appuient sur une base de données sur les médicaments agréée ; leur paramétrage (alertes actives, seuils, interactions retenues) relève d'une décision collégiale entre pharmacie, prescripteurs et DSI.

#### Administration et traçabilité

Un statut « prescrit » ne signifie pas « dispensé », et un médicament dispensé n'est pas forcément administré. Le plan de soins doit permettre d'enregistrer au lit du patient, au moment de l'acte, l'administration, le refus, le report ou l'omission, avec un motif. La règle des « 5 B » (bon patient, bon médicament, bonne dose, bonne voie, bon moment) se traduit techniquement par le contrôle du bracelet et du conditionnement unitaire lorsque l'établissement s'en équipe. Les injectables d'action prolongée administrés en centre médico-psychologique doivent apparaître dans le même dossier que les traitements hospitaliers, sans quoi la continuité se perd à chaque transition.

> **ASTUCE** — Mesurez la fatigue d'alerte : part des alertes passées outre, par type et par service. Lorsqu'un type d'alerte est ignoré presque systématiquement (par exemple plus de neuf fois sur dix), le paramétrage produit du bruit et masque les alertes utiles ; le comité du médicament doit le revoir.

### Conciliation médicamenteuse et transitions

Les erreurs médicamenteuses se concentrent aux transitions : entrée, transfert, sortie. La conciliation des traitements consiste à établir, à partir d'au moins trois sources, la liste exhaustive des médicaments pris avant l'admission (bilan médicamenteux), puis à la comparer à la prescription hospitalière. Les écarts sont classés en divergences intentionnelles, documentées ou non, et divergences non intentionnelles, qui sont des erreurs à corriger. La HAS a publié un guide de mise en œuvre de cette démarche, qui distingue la conciliation proactive, réalisée avant la première prescription, de la conciliation rétroactive.

Le SI soutient la conciliation de trois manières. Il agrège les sources : entretien avec le patient ou son entourage, ordonnances, courrier du médecin traitant, appel au pharmacien d'officine, dossier pharmaceutique et historique de remboursements accessible par le DMP. Il présente côte à côte la liste d'entrée et la prescription, avec les différences mises en évidence, sans décider seul du traitement approprié. Il produit enfin à la sortie un document structuré qui explique les changements au patient et aux professionnels de ville, transmis par messagerie sécurisée. En santé mentale, où les patients sont souvent suivis à la fois par le secteur et par un généraliste, la conciliation de sortie conditionne la reprise du traitement en ambulatoire.

**Scénario fictif.** Au CHA, la pharmacie mène une conciliation d'entrée pour les patients de plus de 65 ans admis en médecine. L'outil importe l'historique de remboursements, mais l'équipe découvre qu'un anticoagulant prescrit récemment par un spécialiste n'y figure pas encore. Le circuit est corrigé : l'historique devient une source parmi d'autres, et l'entretien avec le patient reste obligatoire.

### Droits d'accès et traçabilité

Le secret professionnel et les conditions du partage d'informations entre professionnels sont posés par l'article L1110-4 du Code de la santé publique, complété en 2016 par la notion d'équipe de soins. Les habilitations au DPI reposent donc sur le rôle, la participation à la prise en charge et le besoin d'en connaître, pas sur la simple appartenance à l'établissement. Un infirmier de psychiatrie n'a pas à consulter le dossier d'un patient d'une autre unité ; un secrétaire médical a besoin des courriers, pas des observations détaillées. Les accès en dehors de l'équipe de soins, nécessaires en urgence, passent par une procédure de « bris de glace » qui demande un motif, alerte et fait l'objet d'une revue.

Les journaux d'accès doivent permettre de reconstituer qui a consulté ou modifié quoi, quand et depuis quel poste, et faire l'objet de contrôles a posteriori ciblés (dossiers de personnels hospitalisés, personnalités, patients du même nom que l'utilisateur). Les administrateurs techniques et les équipes d'exploitation n'ont pas besoin de lire les contenus cliniques pour administrer le système ; les droits de support doivent être distincts des droits de consultation. Les principes et outils sont développés au {{ch:iam}} et au {{ch:traces-journalisation}}.

> **ATTENTION** — Un compte générique partagé au poste de soins rend la traçabilité illusoire : les journaux désignent un service, pas une personne. L'authentification individuelle rapide (badge, carte de professionnel, changement d'utilisateur en quelques secondes) est un prérequis de toute politique d'accès au DPI.

### Droits des personnes : accès, information, traces

Les personnes soignées disposent de droits d'information et d'accès que l'établissement doit traduire en processus. Une même demande, formulée dans un langage non juridique, peut relever de plusieurs régimes : l'accès au dossier médical régi par le Code de la santé publique, les droits relatifs aux données personnelles issus du RGPD, ou les choix offerts par les services numériques nationaux.

| Demande | Fondement | Délai ou règle | Acteur principal |
|---|---|---|---|
| Accès au dossier médical | Art. L1111-7 CSP | Après 48 h de réflexion, sous 8 jours en principe | Direction, médecin |
| Accès aux données personnelles | Art. 12 et 15 RGPD | 1 mois, prolongeable sous conditions | Responsable du traitement, avec le DPO |
| Information sur les consultations | Art. 15 RGPD, CJUE 2023 | Dates et finalités | DPO, RSSI |
| Accès des ayants droit | Art. L1110-4 CSP | Motifs limités par la loi | Direction |
| Rectification | Art. 16 RGPD | Correction tracée, version gardée | Médecin, DPO |

Le délai maximal de communication du dossier médical passe à deux mois lorsque les informations datent de plus de cinq ans ou lorsque la commission départementale des soins psychiatriques est saisie dans les conditions de l'article L1111-7. Dans les cas de soins sans consentement visés par cet article, la consultation peut exceptionnellement être subordonnée à la présence d'un médecin désigné par le demandeur, en cas de risque d'une gravité particulière. Si le demandeur refuse, la commission est saisie. Les demandes concernant des mineurs, des personnes protégées ou des personnes décédées appellent une analyse au cas par cas, que l'interface ne doit pas trancher par une règle générale.

La capacité à répondre dépend de l'architecture. Lorsque les informations d'un patient sont réparties entre le DPI, le système d'imagerie et celui du laboratoire, l'établissement doit savoir inventorier les sources, extraire un dossier lisible, vérifier l'identité du demandeur et tracer l'envoi sans créer de copie non maîtrisée. Un registre des demandes (date, demandeur vérifié, objet, échéance, réponse) permet de tenir les délais ; il ne recopie pas le contenu du dossier. Les demandes portant sur les traces de consultation, admises par la Cour de justice de l'Union européenne en 2023 pour les dates et finalités, supposent des journaux exploitables.

### Tester l'outil en situation réelle

Une recette fonctionnelle conduite par l'éditeur et la DSI vérifie que le logiciel fait ce qui est écrit ; elle ne dit pas s'il est sûr au milieu d'une nuit chargée. La recette métier rejoue des scénarios réalistes avec les professionnels concernés, sur des données fictives ou dans un environnement validé, y compris les cas d'erreur.

```text
Scénario R-MED-07 : arrêt d'un traitement pendant un transfert
Préalable : patient fictif hospitalisé en unité A, traitement actif
1. Le médecin arrête le traitement à 14 h 05
2. Le patient est muté en unité B à 14 h 10
3. L'infirmier de B ouvre le plan de soins à 14 h 30
Attendu : le traitement apparaît arrêté, aucune administration proposée
Vérifier aussi : pharmacie notifiée, trace de l'arrêt, document de sortie
```

La liste des scénarios couvre la prescription initiale, la modification et l'arrêt, le patient homonyme, le mauvais dossier ouvert, l'unité incohérente, la modification simultanée par deux utilisateurs, l'administration non réalisée, l'indisponibilité du DPI et la reprise après coupure. La procédure dégradée elle-même se teste : un export périodique des plans de soins actifs, consultable hors réseau, ne sert à rien si personne ne sait où il se trouve (voir {{ch:pca-pra}}). Après la mise en service, les incidents du SI qui contribuent à un événement indésirable associé aux soins (résultat mal attribué, écran ambigu) sont analysés avec la qualité : un incident qualifié d'« erreur utilisateur » révèle souvent un défaut de conception.

### Le cycle de vie des applications cliniques

Une application clinique passe par la qualification du besoin, l'achat, le paramétrage, l'intégration, la recette, la mise en service, l'exploitation, les évolutions, puis la sortie. Chaque montée de version rejoue un jeu de tests de non-régression, et les référentiels (livret thérapeutique, modèles de documents, profils d'habilitation) ont un propriétaire qui les tient à jour. La sortie d'une application comprend un export exploitable des données et des pièces jointes, la correspondance des identifiants, la conservation légale des dossiers pendant les durées fixées par le Code de la santé publique, une consultation en lecture seule ou un archivage, puis la destruction vérifiée des copies (voir {{ch:archivage}}). La réversibilité se négocie avant la signature du contrat, pas lors du litige.

### Erreurs fréquentes

- **Confondre prévu et réalisé** — Afficher une administration planifiée comme effectuée, ou un médicament dispensé comme administré.
- **Laisser les alertes en l'état** — Activer toutes les alertes d'interaction par défaut et former les prescripteurs à les ignorer.
- **Reconstituer les registres** — Tenir le registre d'isolement et de contention ou celui des soins sans consentement hors du dossier, par ressaisie.
- **Ouvrir le dossier à tous** — Accorder un accès global au DPI faute de profils métiers, puis renoncer à contrôler les journaux.
- **Tester sans le terrain** — Recetter la prescription sans infirmiers de nuit ni scénario de transfert, d'homonymie ou de panne.

### En résumé

- Le DPI rend l'information disponible avec son auteur, sa date, sa provenance et son statut ; il ne se confond ni avec le dossier administratif ni avec le DMP.
- Les écarts entre logiciel et pratique se qualifient avant d'être traités ; le développement spécifique reste le dernier recours.
- En psychiatrie, le dossier porte des actes juridiques : échéances des soins sans consentement, notifications et registre d'isolement et de contention doivent être produits nativement.
- Le circuit du médicament distingue prescrit, validé, dispensé, administré et refusé ; les prescriptions « si besoin » exigent condition, intervalle et dose maximale.
- La conciliation aux transitions croise plusieurs sources et laisse la décision aux professionnels.
- Les accès reposent sur l'équipe de soins, le bris de glace motivé et les contrôles a posteriori, avec des droits de support distincts des droits de consultation.
- Les droits d'accès au dossier, au titre du Code de la santé publique comme du RGPD, se traduisent en processus, en registre et en architecture.
- La recette rejoue le travail réel, erreurs et pannes comprises, et la réversibilité se prépare dès le contrat.
