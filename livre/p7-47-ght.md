## La sécurité à l'échelle des groupements hospitaliers de territoire

Le groupement hospitalier de territoire a changé l'échelle à laquelle se pose la question de la sécurité. Un dossier patient commun, un annuaire partagé et un réseau étendu entre plusieurs sites font de chaque établissement le voisin informatique des autres : la faiblesse d'un hôpital de proximité devient une porte vers l'établissement support, et la panne d'une salle serveur peut priver tout un territoire de son dossier patient. Ce chapitre traite d'abord la stratégie (textes, risques et bénéfices de la convergence, leviers, ordre des actions), puis la mise en œuvre (gouvernance, RSSI de groupement, annuaires, PSSI commune), trois chantiers concrets et deux spécificités qui pèsent lourd en Martinique : la place d'un établissement de santé mentale dans un groupement dominé par le MCO, et l'insularité. Les exemples s'appuient sur le GHT fictif des Alizés, qui réunit le CHA, un établissement de santé mentale et deux hôpitaux de proximité.

### Les textes, source de légitimité

La sécurité d'un groupement s'appuie sur deux couches de textes, l'organisation des GHT et la réglementation de cybersécurité, dont il faut connaître la portée autant que les limites.

#### Ce que la loi de 2016 organise

La loi n° 2016-41 du 26 janvier 2016 de modernisation de notre système de santé a rendu obligatoire, sauf dérogation, l'appartenance des établissements publics de santé à un GHT, et le décret n° 2016-524 du 27 avril 2016 en a précisé le fonctionnement. Le groupement n'a pas la personnalité morale : il repose sur une convention constitutive, un projet médical partagé et un établissement support qui exerce, pour le compte des autres, des fonctions mutualisées. Le système d'information hospitalier convergent figure parmi elles, aux côtés du département d'information médicale de territoire, de la fonction achats et de la coordination des instituts et écoles de formation paramédicale. Les textes visent à terme des applications identiques par domaine fonctionnel et un identifiant unique des patients, objectif dont le calendrier initial a été largement dépassé. Pour le RSSI, l'essentiel est ailleurs : dès lors que la fonction SI est mutualisée, sa sécurité l'est aussi, et l'établissement support dispose d'un titre juridique pour proposer des règles communes.

#### La couche cybersécurité

Un second étage est venu de la réglementation de cybersécurité. Le plan de renforcement annoncé en février 2021, après les attaques contre les hôpitaux de Dax et de Villefranche-sur-Saône, a conduit à désigner progressivement des GHT comme opérateurs de services essentiels au sens de la transposition de la directive NIS 1 (loi n° 2018-133 du 26 février 2018, décret n° 2018-384 du 23 mai 2018). Ce statut emporte des règles de sécurité applicables aux systèmes d'information essentiels déclarés, une déclaration des incidents à l'ANSSI et la possibilité de contrôles ; il s'ajoute au signalement des incidents graves à l'ARS et au CERT Santé prévu par le Code de la santé publique. La directive (UE) 2022/2555, dite NIS 2, élargit le champ des entités régulées et renforce la responsabilité des organes de direction ; sa transposition française, portée par un projet de loi relatif à la résilience des infrastructures critiques et au renforcement de la cybersécurité, et la manière dont elle qualifie établissements et groupements sont à vérifier dans leur état en vigueur. Le programme CaRE, lancé fin 2023, raisonne enfin largement à l'échelle territoriale : exercices de crise, sauvegardes et résilience se pilotent naturellement par le groupement, sous l'animation de l'ARS, selon des modalités de financement à vérifier phase par phase.

#### Ce que les textes ne règlent pas

Les textes donnent une légitimité ; ils ne créent pas d'autorité hiérarchique. Chaque établissement partie garde sa personnalité morale, son directeur, son budget, ses instances et sa responsabilité d'employeur. Le directeur d'un hôpital de proximité reste responsable de la sécurité de son établissement, même lorsque son dossier patient est hébergé par le support, et ne peut se voir imposer une mesure qui n'aurait pas été adoptée selon les règles de la convention. La qualification des acteurs au sens du RGPD n'est pas davantage automatique : selon l'organisation retenue, l'établissement support agit comme sous-traitant des autres parties ou comme responsable conjoint d'un traitement partagé, et chaque configuration appelle un accord écrit qui répartit les obligations. Le RSSI qui connaît ces limites s'en sert pour faire écrire, dans la convention ou ses avenants, ce que les textes laissent ouvert.

| Texte | Apport pour la sécurité | Limite |
|---|---|---|
| Loi de 2016 et décret | SI convergent confié au support | Aucune autorité hiérarchique |
| Convention constitutive | Gouvernance SI à définir | Souvent muette sur la sécurité |
| NIS 1 (OSE) | Règles, déclaration, contrôle | Limitée aux SI essentiels |
| NIS 2 | Responsabilité des dirigeants | Transposition à vérifier |
| Programme CaRE | Objectifs et moyens communs | Ponctuel, par phases |
| RGPD | DPO mutualisable, accords écrits | Rôles à qualifier au cas par cas |

### Catalyseur ou frein de la convergence

La convergence modifie la géométrie du risque. Tant que chaque établissement exploitait son propre SI, une compromission restait, sauf exception, locale ; un annuaire commun, un dossier patient unique, un réseau étendu maillé et des comptes d'administration valables partout créent au contraire un rayon d'impact territorial. Un rançongiciel qui obtient les droits d'administration du domaine commun chiffre les quatre établissements la même nuit ; une panne de la salle serveur du support prive le territoire de son dossier patient. La monoculture technique aggrave le phénomène : une vulnérabilité frappe partout à la fois. Ce constat nourrit deux discours symétriques et également trompeurs. Le premier invoque la sécurité pour retarder la convergence, parfois par prudence légitime, souvent pour protéger un périmètre ou un outil. Le second traite la sécurité comme une friction à minimiser pour tenir le calendrier et raccorde au cœur commun des établissements hétérogènes sans socle minimal.

Bien conduite, la convergence reste pourtant le meilleur levier de sécurité d'un petit établissement. Un hôpital de proximité ne financera jamais seul un EDR supervisé jour et nuit, un bastion d'administration, une sauvegarde immuable et un RSSI ; au sein du groupement, il en bénéficie pour une quote-part. Le décommissionnement des applications locales réduit la surface d'attaque et la standardisation des postes rend les correctifs gérables. La position tenable consiste à faire de la sécurité une condition d'entrée, un socle minimal à atteindre avant tout raccordement, et un critère de conception du cœur commun (cloisonnement, redondance, diversité là où elle compte), plutôt qu'un veto global ou une variable d'ajustement.

| Dimension | Catalyseur | Frein | Parade |
|---|---|---|---|
| Annuaire commun | Comptes uniques, départs traités | Compromission totale | Administration en tiers |
| Dossier patient unique | Moins d'applications à protéger | Panne territoriale | PRA testé, mode dégradé |
| Réseau étendu | Supervision centrale | Propagation latérale | Filtrage inter-sites |
| Budget commun | Outils hors de portée seuls | Clés contestées | Règle écrite et stable |
| Équipes | Compétences rares partagées | Éloignement du terrain | Correspondants locaux |

> **ATTENTION** — Le raccordement d'un établissement au domaine commun est, à court terme, un acte irréversible : une fois la migration ou les relations d'approbation en place, ses faiblesses deviennent celles du groupement. Exigez le socle minimal avant le raccordement, jamais après.

### Leviers stratégiques et tactique

La stratégie se joue sur deux plans : les leviers institutionnels qui donnent au groupement la capacité d'agir, et l'ordre dans lequel il agit.

#### Les leviers

Le RSSI de groupement ne commande pas ; il dispose de leviers qu'il doit activer dans le bon ordre, avec l'appui de la direction de l'établissement support.

- **Mandat écrit** — Un avenant à la convention constitutive, ou une délibération du comité stratégique, confie explicitement la sécurité du SI convergent à l'établissement support et définit ce qui reste local. Sans ce mandat, chaque mesure commune se renégocie établissement par établissement.
- **Budget commun** — Une ligne sécurité identifiée dans le budget de la fonction SI mutualisée, assortie d'une clé de répartition annoncée (postes, lits, budget d'exploitation ou combinaison), évite de rejouer le financement à chaque projet ; le {{ch:aspects-financiers-securite}} donne les ordres de grandeur.
- **RSSI de groupement** — Une fonction identifiée, rattachée à la direction de l'établissement support plutôt qu'au seul DSI de groupement, avec des correspondants dans chaque établissement.
- **PSSI commune** — Un document unique, adopté par chaque établissement selon ses propres instances, qui fixe des règles opposables à tous.
- **Socle minimal** — Une liste courte de mesures vérifiables, condition d'accès aux services communs et premier critère de priorisation budgétaire.
- **Achats groupés** — La fonction achats mutualisée impose les mêmes clauses de sécurité à tous les marchés et obtient de meilleures conditions.
- **Appui de l'ARS** — L'agence relaie les programmes nationaux et peut conditionner certains financements : une alliée, pas un substitut à la gouvernance du groupement.

Ces leviers se conditionnent : sans mandat, le budget commun est contesté ; sans budget, le RSSI n'est qu'un conseiller ; sans PSSI adoptée, le socle n'est pas opposable. Les obtenir prend souvent une à deux années, à mener en parallèle des premières actions concrètes plutôt qu'en préalable.

#### Tactique : séquencer

Trois principes guident l'ordre des actions. D'abord, commencer par ce qui protège tout le monde à faible coût marginal sans heurter aucun périmètre : veille et diffusion des alertes, annuaire de crise commun, contrat d'EDR et de supervision mutualisé, sauvegarde hors ligne dans chaque établissement, exercices de crise conjoints. Ensuite, traiter le maillon faible avant d'étendre le cœur commun : porter un hôpital de proximité au niveau du socle protège davantage le groupement qu'ajouter une couche de protection au support. Enfin, accrocher les chantiers de sécurité à ceux de la convergence applicative : la migration vers le dossier patient commun est le moment de refondre les habilitations, de supprimer les comptes génériques et d'écrire le PRA, parce que les équipes et le budget sont déjà mobilisés. Une alerte traitée la nuit pour un petit site par le service de détection commun convainc davantage qu'un schéma directeur impeccable que personne n'a lu.

| Horizon | Actions de sécurité | Livrable |
|---|---|---|
| 0 à 6 mois | Veille, contacts de crise, EDR commun | Annuaire de crise du GHT |
| 6 à 18 mois | Socle minimal, sauvegardes hors ligne | Tableau de couverture |
| 18 à 36 mois | Annuaire en tiers, bastion commun | PSSI commune adoptée |
| 3 à 5 ans | PRA territorial, supervision mutualisée | Exercice de bascule réussi |

> **ASTUCE** — Ouvrez chaque comité stratégique du GHT par un indicateur unique : la couverture du socle minimal dans l'établissement le moins avancé. Il oriente la discussion vers le maillon faible plutôt que vers une moyenne rassurante.

### Mise en œuvre

La mise en œuvre repose sur quatre piliers, la gouvernance, la fonction RSSI, l'annuaire et la PSSI, complétés par une mesure honnête du socle commun.

#### Gouvernance

La gouvernance de la sécurité du groupement s'emboîte dans celle de la fonction SI mutualisée. Le comité stratégique du GHT, ou une commission SI qui lui rend compte, valide la PSSI commune, le socle minimal, le budget et les risques résiduels acceptés à l'échelle du territoire. Un comité de sécurité de groupement, animé par le RSSI, réunit tous les mois ou tous les deux mois les correspondants locaux, le DSI de groupement, le DPO et, selon l'ordre du jour, le biomédical et les directions des soins, pour suivre vulnérabilités, incidents et plans d'action. Chaque établissement garde son niveau de décision : son directoire accepte les risques qui ne concernent que lui. La règle décisive est d'écrire qui décide de quoi dans l'urgence : qui peut isoler un site du réseau, couper un flux ou suspendre le compte d'un agent d'un autre établissement à trois heures du matin.

#### Le RSSI de groupement et ses correspondants

Le positionnement du RSSI, discuté au {{ch:rssi-organisation}}, prend une dimension particulière à l'échelle du groupement. Rattaché à la direction générale de l'établissement support, doté d'une lettre de mission validée par le comité stratégique, il doit avoir un accès direct aux directeurs des autres établissements. Chaque établissement désigne un correspondant sécurité, souvent un informaticien local à temps partiel, qui connaît les lieux, les personnes et les exceptions. Pour un groupement de la taille des Alizés, environ 3 350 postes de travail, deux à trois ETP au niveau du groupement et quatre correspondants à 20 ou 30 % de leur temps constituent un ordre de grandeur raisonnable, à moduler selon l'externalisation de la détection. Le DPO peut lui aussi être mutualisé : l'article 37, paragraphe 3, du RGPD autorise un délégué unique pour plusieurs autorités ou organismes publics, compte tenu de leur structure organisationnelle et de leur taille, à condition que chaque établissement le désigne formellement et lui donne accès à ses traitements.

> **NOTE** — Mutualiser le DPO ne mutualise pas la responsabilité : chaque établissement reste responsable des traitements qu'il met en œuvre, tient son propre registre, éventuellement dans un outil commun, et répond de ses violations de données.

#### Converger les annuaires

L'annuaire est à la fois le premier bénéfice de la convergence et son principal risque (voir {{ch:iam}}). Des annuaires séparés reliés par des relations d'approbation conservent une frontière entre établissements, mais des approbations mal filtrées laissent passer davantage que prévu. Une forêt unique, avec un domaine ou des unités d'organisation par établissement, simplifie l'authentification et le cycle de vie des comptes, mais concentre le risque : qui contrôle la forêt contrôle le territoire. Une voie intermédiaire conserve des domaines distincts pendant la transition tout en alimentant un référentiel d'identités unique à partir des sources RH et des affaires médicales. Quelle que soit l'option, le modèle d'administration en tiers est non négociable : les comptes qui administrent l'annuaire n'ouvrent jamais de session sur un poste ou un serveur ordinaire, passent par des postes d'administration dédiés et un bastion, et restent très peu nombreux. La migration impose enfin un nettoyage, faute duquel le cœur commun hérite des dettes de chaque site : comptes génériques, comptes d'agents partis, comptes de service aux droits excessifs.

#### Une PSSI commune, des déclinaisons locales

La PSSI de groupement s'organise en tronc commun et en déclinaisons. Le tronc commun fixe les principes, l'organisation (rôles du RSSI, des correspondants et des directeurs), les règles applicables à tous (authentification, gestion des comptes, sauvegarde, journalisation, accès des prestataires, gestion des incidents) et le socle minimal. Les déclinaisons locales précisent ce qui dépend du site : salles techniques, procédures de mode dégradé propres aux services, règles particulières à la psychiatrie ou à un plateau technique, contacts d'astreinte. Chaque établissement adopte la PSSI par ses propres instances, ce qui la rend opposable à ses agents et, par la charte annexée au règlement intérieur, à ses utilisateurs. La révision est commune et annuelle ; les exceptions au tronc commun sont formelles, motivées, datées et revues, faute de quoi la PSSI commune devient un texte d'apparat recouvrant quatre pratiques différentes.

#### Mesurer le socle commun

Le socle minimal ne vaut que s'il est mesuré établissement par établissement. Une moyenne pondérée par le nombre de postes flatte le groupement, parce que le support pèse lourd ; le plancher, c'est-à-dire la couverture de l'établissement le moins avancé, désigne la porte d'entrée probable. Le script suivant calcule les deux à partir des taux de couverture déclarés par les correspondants et vérifiés par sondage, et signale les mesures dont le plancher passe sous le seuil de 90 %.

```python
SOCLE = (
    "MFA administrateurs",
    "Sauvegarde hors ligne",
    "EDR supervisé",
    "Correctifs < 30 j",
)
Etab = tuple[int, tuple[float, ...]]
# Établissement : (nombre de postes, couverture de chaque mesure du socle, de 0 à 1)
GHT: dict[str, Etab] = {
    "CHA": (2400, (1.0, 1.0, 0.95, 0.85)),
    "EPSM": (600, (0.8, 1.0, 0.92, 0.60)),
    "Proximité Nord": (150, (0.5, 0.0, 0.90, 0.60)),
    "Proximité Sud": (200, (1.0, 1.0, 0.90, 0.45)),
}


def bilan(ght: dict[str, Etab], seuil: float = 0.9) -> None:
    """Compare la moyenne pondérée par les postes au plancher du groupement."""
    total = sum(postes for postes, _ in ght.values())
    print(f"{'Mesure':22}{'Moyenne':>8}{'Plancher':>10}  Maillon faible")
    for i, mesure in enumerate(SOCLE):
        taux = {nom: couv[i] for nom, (_, couv) in ght.items()}
        moyenne = sum(postes * couv[i] for postes, couv in ght.values()) / total
        faible = min(taux, key=taux.__getitem__)
        alerte = " (priorité)" if taux[faible] < seuil else ""
        print(f"{mesure:22}{moyenne:8.0%}{taux[faible]:10.0%}  {faible}{alerte}")


bilan(GHT)
```

```text
Mesure                 Moyenne  Plancher  Maillon faible
MFA administrateurs        94%       50%  Proximité Nord (priorité)
Sauvegarde hors ligne      96%        0%  Proximité Nord (priorité)
EDR supervisé              94%       90%  Proximité Nord
Correctifs < 30 j          77%       45%  Proximité Sud (priorité)
```

Sur ces données fictives, une couverture moyenne de 96 % pour la sauvegarde hors ligne masque un hôpital de proximité qui n'en dispose pas du tout : c'est là que doit aller le premier euro du budget commun, et non à l'amélioration d'un support déjà couvert. L'EDR, acheté et supervisé en commun, est la seule mesure dont le plancher atteint le seuil, illustration directe de ce qu'apporte la mutualisation.

### Trois chantiers à l'échelle du groupement

Trois chantiers montrent ce que la mutualisation apporte et ce qu'elle exige en retour : la continuité, le bloc d'accès et la détection.

#### Un PCA-PRA territorial

Le groupement offre ce qu'un établissement isolé obtient difficilement : un second site. Deux salles serveurs situées dans deux établissements distincts, reliées par des liens redondants, permettent un PRA réciproque, chaque salle hébergeant la réplique de l'autre, ou une architecture active-active pour les applications les plus critiques (voir {{ch:pca-pra}}). Encore faut-il traiter les modes communs : deux salles sur la même île subissent le même cyclone et le même séisme, un annuaire commun compromis les rend inutilisables à la fois, et une sauvegarde répliquée en ligne peut être chiffrée avec la production. Le PRA territorial combine donc trois briques : la réplication entre les deux salles contre les pannes physiques, une sauvegarde isolée et immuable contre la compromission logique, une copie hors de l'île contre la catastrophe régionale. Les besoins de continuité restent en revanche locaux : chaque établissement établit son bilan d'impact, ses durées maximales d'interruption admissibles et ses modes dégradés, que le groupement agrège pour fixer l'ordre de redémarrage. Cet ordre est un arbitrage institutionnel autant que technique (restaurer d'abord les urgences du support ou la pharmacie de l'établissement de santé mentale ?) et doit être décidé à froid.

#### Un bloc d'accès commun

Mutualiser le bloc d'accès (voir {{ch:bloc-acces}}) revient à faire passer les flux Internet, la messagerie, la télémaintenance des prestataires et le télétravail de tous les établissements par des points d'entrée communs, administrés par une équipe unique. Le gain est double : une seule politique de filtrage, un seul bastion, un seul relais de messagerie à surveiller, et des compétences rares concentrées au même endroit. Le prix est la dépendance au réseau étendu : si le lien entre un hôpital de proximité et le support tombe, le site perd Internet, la messagerie et parfois le dossier patient. La conception prévoit donc une sortie de secours locale, dimensionnée pour les flux vitaux et activable selon une procédure écrite, ainsi que deux opérateurs distincts pour les liens inter-sites lorsque l'offre locale le permet. La segmentation entre établissements reste nécessaire derrière le bloc commun (voir {{ch:securite-reseau}}) : un réseau étendu à plat transforme le premier poste compromis en tête de pont vers les quatre établissements.

#### Protection antivirale, détection et réponse

La protection des postes et des serveurs se prête particulièrement bien à la mutualisation (voir {{ch:antivirale-detection}}). Un marché unique d'EDR, une console commune et un service de détection et de réponse managé ou un SOC de groupement couvrent l'ensemble des postes avec les mêmes règles et la même vigilance, jour et nuit, ce qu'aucun petit établissement ne peut s'offrir seul. La difficulté n'est pas technique mais d'autorité : lorsque l'analyste détecte à deux heures du matin un comportement de rançongiciel sur un serveur de l'hôpital de proximité, qui l'autorise à isoler la machine ? La réponse figure dans une délégation écrite, signée par chaque directeur, qui distingue les actions que le service de détection engage sans appel préalable (isoler un poste, suspendre un compte, bloquer un fichier malveillant), celles qui exigent l'accord de l'astreinte de direction concernée (isoler un serveur métier, couper un site du réseau) et les modalités d'information du lendemain. Sans cette délégation, l'alerte attend l'ouverture des bureaux.

**Scénario fictif.** Une nuit de septembre, le service de détection managé du GHT des Alizés repère sur un poste de l'hôpital de proximité Nord un outil de découverte du réseau, puis des tentatives de connexion d'un compte de service vers les serveurs du CHA. Conformément à la délégation, l'analyste isole le poste et suspend le compte en quelques minutes, puis appelle l'astreinte informatique. Le RSSI, joint à 2 h 40, constate que ce compte, créé localement des années plus tôt pour une application de gestion des repas, a conservé des droits d'administration étendus lors de la migration de l'annuaire. Les astreintes de direction du CHA et de l'hôpital de proximité décident ensemble de couper temporairement les flux entre le site Nord et le cœur commun ; les urgences du site fonctionnent cinq heures en mode dégradé. L'accès initial provenait d'un poste de télémaintenance resté hors du bastion commun. Le retour d'expérience débouche sur trois décisions : revue des comptes de service hérités, interdiction de toute télémaintenance hors bastion, ajout au socle minimal d'un critère sur les comptes à privilèges.

### L'établissement de santé mentale dans le GHT

Un établissement de santé mentale occupe une place singulière dans un groupement construit autour d'un centre hospitalier MCO (voir {{ch:hopital-acteurs}}). Son activité est sectorisée et largement ambulatoire : centres médico-psychologiques, CATTP, hôpitaux de jour et équipes mobiles sont répartis sur le territoire, souvent dans des locaux modestes reliés par des liaisons de qualité inégale. Ses données comptent parmi les plus sensibles du système de santé (mesures de soins sans consentement et contrôle du juge, vie privée et familiale, mineurs et majeurs protégés) et leur divulgation stigmatise durablement. Son dossier, enfin, est un dossier de long cours, centré sur le projet de soins et les entretiens plus que sur les actes techniques.

Dans un SI convergent, ces spécificités deviennent des exigences précises. Le dossier patient commun doit permettre un cloisonnement réel : un urgentiste du CHA qui prend en charge un patient suivi en psychiatrie n'a pas nécessairement besoin des notes d'entretien, et le partage doit suivre les règles de l'équipe de soins fixées par le Code de la santé publique plutôt que le paramétrage par défaut de l'éditeur. Le contrôle a posteriori des accès devient indispensable et cible en priorité les dossiers d'agents du groupement ou de personnalités locales. Les sites ambulatoires appellent des postes durcis et chiffrés, un accès distant par le bloc commun et un mode dégradé praticable sans informaticien sur place. L'établissement doit enfin avoir une voix égale dans la gouvernance : son correspondant siège au comité de sécurité, et ses besoins de continuité, comme le suivi des mesures de soins sans consentement soumises à des délais légaux stricts, figurent dans l'ordre de redémarrage.

| Spécificité | Risque dans un SI convergent | Réponse |
|---|---|---|
| Données très sensibles | Consultations par curiosité | Cloisonnement, contrôles ciblés |
| Soins sans consentement | Délais légaux non tenus | Priorité dans le PRA |
| Sites ambulatoires dispersés | Postes isolés, liens fragiles | Postes durcis, mode dégradé |
| Dossier de long cours | Paramétrage MCO inadapté | Volet psychiatrie dédié |
| Poids minoritaire | Besoins relégués | Siège au comité, voix égale |

**Scénario fictif.** Lors de la migration de l'établissement de santé mentale du GHT des Alizés vers le dossier patient commun, le paramétrage proposé par l'éditeur ouvre à tout soignant du groupement disposant d'un profil médical la consultation de l'ensemble des documents d'un patient. Le correspondant sécurité de l'établissement, alerté par le médecin responsable de l'information médicale, obtient une revue en comité de sécurité. Les notes d'entretien et les documents relatifs aux mesures de soins sans consentement sont placés dans un volet dont l'accès suppose l'appartenance à l'équipe de soins ou un accès exceptionnel motivé et tracé. Le surcoût, de l'ordre de quelques jours de prestation, est imputé au budget de convergence, et un contrôle mensuel des accès exceptionnels est confié au DPO de groupement.

### L'insularité, contrainte de premier rang

En Martinique, le territoire du groupement est une île, ce que les référentiels nationaux, pensés pour la métropole, ne traitent pas. La saison cyclonique, de juin à novembre, impose de préparer chaque année l'arrêt ordonné, la protection et le redémarrage des salles techniques, en considérant que les deux salles du groupement peuvent être touchées le même jour. Le classement de l'île en zone de sismicité 5, la plus forte du zonage français, et la surveillance de la montagne Pelée relèvent de la même logique : le risque majeur est régional et frappe simultanément tous les sites, les opérateurs et les prestataires locaux. Le réseau électrique, non interconnecté à un réseau continental, connaît des coupures plus fréquentes qu'en métropole : onduleurs, groupes électrogènes et autonomie en carburant deviennent des sujets de sécurité du SI. Les liaisons avec l'extérieur reposent enfin sur un petit nombre de câbles sous-marins, dont la rupture isolerait l'île de ses hébergeurs, de ses services en nuage et de ses prestataires de détection.

Le décalage horaire avec la métropole, de cinq heures en hiver et de six heures en été, joue dans les deux sens. Un service de détection métropolitain dont les analystes travaillent de 8 h à 18 h, heure de Paris, couvre l'île de 3 h à 13 h en hiver ; combiné avec une équipe locale de jour, il réduit la plage non couverte à la soirée et au début de la nuit. À l'inverse, le support d'un éditeur métropolitain ferme au milieu de l'après-midi martiniquais, sauf contrat explicitement aligné sur l'heure locale. La logistique allonge tous les délais matériels : un disque ou un commutateur arrive par avion en plusieurs jours, par bateau en plusieurs semaines ; un stock de pièces critiques mutualisé sur l'île fait donc partie du PCA. L'air salin et, sur certains sites côtiers, les émanations d'hydrogène sulfuré liées aux échouements de sargasses accélèrent la corrosion des équipements, ce qui plaide pour des salles fermées et filtrées. La copie de sauvegarde hors de l'île, chez un hébergeur certifié HDS, est la seule protection contre un sinistre régional ; son temps de restauration complète à travers les câbles doit être mesuré plutôt que supposé. Les compétences, enfin, sont rares : former et fidéliser des profils locaux vaut mieux que dépendre de prestataires qui interviendront à distance ou après un vol transatlantique.

| Contrainte | Effet sur le SI | Réponse du groupement |
|---|---|---|
| Cyclones, juin à novembre | Sites touchés le même jour | Procédure saisonnière |
| Séisme, volcan | Sinistre régional | Copie et PRA hors de l'île |
| Réseau électrique insulaire | Coupures fréquentes | Onduleurs, groupes, carburant |
| Câbles sous-marins | Isolement numérique | Services vitaux sur l'île |
| Décalage de 5 à 6 h | Trous de couverture | Contrats en heure locale |
| Délais logistiques | Pièces en jours ou semaines | Stock mutualisé sur l'île |
| Compétences rares | Dépendance aux prestataires | Formation, astreinte partagée |

> **NOTE** — L'exercice qui révèle le mieux la dépendance d'un groupement insulaire consiste à simuler la perte des liaisons internationales pendant 48 heures : quelles applications, quelles authentifications et quelles licences vérifiées en ligne cessent alors de fonctionner ?

### Erreurs fréquentes

- **Confondre légitimité et autorité** — Imposer une mesure commune sans adoption par les instances de chaque établissement ; elle sera contestée ou ignorée.
- **Raccorder avant d'assainir** — Migrer l'annuaire ou ouvrir le réseau étendu à un établissement qui n'atteint pas le socle minimal.
- **Piloter par la moyenne** — Se satisfaire d'un taux de couverture global flatté par le poids de l'établissement support.
- **Ignorer les modes communs** — Deux salles sur la même île, un annuaire unique, une sauvegarde en ligne : le PRA territorial tombe à la première crise régionale.
- **Détecter sans délégation** — Le service de détection voit l'attaque, mais personne n'est autorisé à isoler une machine la nuit.
- **Reléguer la santé mentale** — Paramétrer le dossier commun pour le MCO et traiter la psychiatrie « dans un second temps ».
- **Raisonner en heure de Paris** — Signer contrats de service et astreintes sans les exprimer en heure locale.

### Liste de contrôle du groupement

- [ ] Un mandat écrit confie la sécurité du SI convergent à l'établissement support et précise ce qui reste local.
- [ ] Un RSSI de groupement est nommé, et chaque établissement a désigné un correspondant sécurité.
- [ ] La PSSI commune est adoptée par chaque établissement ; les rôles au sens du RGPD sont formalisés.
- [ ] Le socle minimal est mesuré par établissement et son plancher est présenté au comité stratégique.
- [ ] L'annuaire commun applique l'administration en tiers ; les comptes de service hérités ont été revus.
- [ ] Une délégation écrite permet au service de détection d'isoler un poste ou un compte la nuit.
- [ ] Le PRA territorial comprend une sauvegarde isolée et une copie hors de l'île, au temps de restauration mesuré.
- [ ] L'établissement de santé mentale siège au comité de sécurité ; ses volets sensibles sont cloisonnés.

### En résumé

- Les textes de 2016 confient le SI convergent à l'établissement support et légitiment des règles communes sans créer d'autorité hiérarchique ; NIS et CaRE ajoutent obligations et moyens.
- La convergence crée un rayon d'impact territorial : la sécurité doit en être une condition d'entrée et un critère de conception, ni un veto ni une variable d'ajustement.
- Mandat écrit, budget commun, RSSI de groupement, PSSI commune et socle minimal sont les leviers, et ils se conditionnent les uns les autres.
- La tactique commence par les mutualisations rapides et le maillon faible, puis accroche la sécurité aux chantiers de convergence applicative.
- L'annuaire commun impose l'administration en tiers, la PSSI s'organise en tronc commun et déclinaisons locales, et le socle se pilote par son plancher.
- PCA-PRA, bloc d'accès et détection gagnent à être mutualisés, à condition de traiter les modes communs, la redondance du réseau étendu et la délégation d'autorité.
- L'établissement de santé mentale exige cloisonnement, contrôles ciblés, solutions pour les sites dispersés et une voix égale dans la gouvernance.
- L'insularité impose une copie hors de l'île, des stocks locaux, une autonomie électrique et des contrats exprimés en heure locale.
