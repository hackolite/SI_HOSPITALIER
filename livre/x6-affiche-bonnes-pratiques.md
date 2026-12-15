## Affiche des bonnes pratiques au quotidien

Cette annexe propose le contenu d'une affiche destinée à tous les professionnels de l'établissement : soignants, médecins, secrétaires, agents administratifs et techniques, internes, étudiants et intérimaires. Elle tient en dix gestes, formulés à la première personne, que l'on peut afficher en format A3 dans les salles de soins, les offices, les secrétariats médicaux et les locaux techniques. La version courte se lit en moins d'une minute ; la seconde partie explique chaque geste pour les cadres, les référents et les formateurs qui la présentent en réunion de service. Les gestes retenus couvrent les causes les plus fréquentes d'incidents observées dans les établissements de santé : session laissée ouverte, identifiants partagés, hameçonnage, supports amovibles, outils non autorisés et signalements tardifs. Le contenu est à adapter avec la direction des soins et le service communication, et à mettre en regard de la charte informatique de l'établissement.

### Version courte de l'affiche

```text
PROTÉGER LES PATIENTS, C'EST AUSSI PROTÉGER LEURS DONNÉES
Dix gestes pour chaque jour

 1. Je verrouille ma session dès que je m'éloigne du poste.
 2. Ma carte, mon badge et mon mot de passe sont personnels : je ne les prête jamais.
 3. Je n'ouvre que les dossiers des patients que je prends en charge.
 4. Je me méfie des messages urgents, inattendus ou trop beaux pour être vrais.
 5. J'envoie les données de santé par les seules messageries sécurisées autorisées.
 6. Je ne branche ni clé USB ni appareil personnel sur les postes et les équipements.
 7. Je n'utilise ni service en ligne ni IA non autorisés avec des données de patients.
 8. Je récupère mes impressions et je jette les papiers sensibles dans les bacs dédiés.
 9. Je sais où trouver la procédure dégradée de mon unité si l'informatique s'arrête.
10. Au moindre doute, je signale tout de suite au support : poste XXXX, 24 h/24.

Signaler vite, ce n'est jamais une faute : c'est ce qui limite les dégâts.
```

Le numéro du support doit être réel, joignable jour et nuit et testé avant l'impression : une affiche qui renvoie vers un numéro erroné ou une messagerie non relevée la nuit décrédibilise toute la démarche. La phrase finale n'est pas décorative ; elle engage la direction à ne pas sanctionner un signalement de bonne foi, condition d'une culture juste.

> **ASTUCE** — Ajoutez au bas de l'affiche un code court ou une adresse intranet menant aux fiches réflexes et au formulaire de signalement, ainsi que le pictogramme utilisé dans les campagnes de sensibilisation, pour que les professionnels reconnaissent immédiatement les messages officiels.

### Pourquoi ces dix gestes

- **Verrouiller sa session** — Un poste resté ouvert en salle de soins permet à n'importe qui de consulter ou de modifier un dossier sous l'identité de l'utilisateur absent, qui en portera la responsabilité dans les traces. Le verrouillage par la combinaison de touches dédiée ou par le retrait de la carte prend une seconde ; l'établissement doit en contrepartie offrir une reconnexion rapide, par badge ou authentification unique, faute de quoi les équipes contourneront la règle (voir {{ch:authentification-mots-de-passe}}).
- **Garder ses moyens d'accès personnels** — Prêter sa carte ou son mot de passe à un collègue « pour dépanner » rend les traces inexploitables et fait endosser à son titulaire les actions d'autrui. Lorsque les profils ne permettent pas de travailler, la réponse est une demande d'habilitation adaptée, pas un partage d'identifiants ; les comptes génériques doivent disparaître des unités de soins (voir {{ch:iam}}).
- **Ne consulter que les dossiers utiles** — Le secret professionnel s'applique à l'intérieur de l'établissement : l'accès est réservé aux professionnels qui participent à la prise en charge. Les consultations sont tracées et contrôlées a posteriori, en particulier pour les personnalités et les collègues hospitalisés ; la curiosité, même sans divulgation, constitue un manquement (voir {{ch:traces-journalisation}}).
- **Se méfier des messages piégés** — L'hameçonnage reste la première porte d'entrée des attaquants. Un message qui presse, menace, promet ou imite un service interne, un fournisseur ou la direction doit éveiller la vigilance : on vérifie l'expéditeur, on ne clique pas, on ne saisit aucun identifiant et on signale le message au support plutôt que de le supprimer.
- **Utiliser les messageries autorisées** — Les données de santé ne transitent ni par une messagerie personnelle, ni par une application de messagerie instantanée grand public, ni par un service de partage de fichiers non validé. Les messageries sécurisées de santé (MSSanté) et les outils fournis par l'établissement garantissent le chiffrement, l'identification des destinataires et la traçabilité des échanges.
- **Refuser les supports et appareils non maîtrisés** — Une clé USB trouvée, prêtée ou personnelle peut introduire un code malveillant ; un téléphone branché pour être rechargé sur un poste peut servir de passerelle. Les dispositifs médicaux et leurs postes de pilotage sont particulièrement fragiles, car ils sont souvent impossibles à mettre à jour rapidement (voir {{ch:securisation-parc}}).
- **Écarter les outils et l'IA non autorisés** — Copier un compte rendu dans un traducteur en ligne ou un assistant conversationnel grand public revient à transmettre des données de santé à un tiers, hors de tout cadre contractuel et souvent hors de l'Union européenne. Les usages d'intelligence artificielle sont possibles, mais avec les outils validés par l'établissement (voir {{ch:ia-innovation}}).
- **Maîtriser le papier** — Une prescription oubliée sur l'imprimante partagée ou une liste de patients jetée à la corbeille ordinaire est une fuite de données au même titre qu'un fichier envoyé par erreur. L'impression sécurisée, libérée au badge, et les bacs de destruction réduisent fortement ce risque.
- **Connaître le mode dégradé** — Lorsque le dossier patient ou le réseau s'arrête, les soins continuent : chaque unité doit savoir où trouver les formulaires papier, la liste des patients présents et les consignes de transmission. Une affiche qui rappelle l'emplacement du classeur dégradé vaut mieux qu'une procédure parfaite que personne ne retrouve (voir {{ch:pca-pra}}).
- **Signaler sans attendre** — Un comportement anormal du poste, un message suspect ouvert par erreur, un dossier consulté par méprise ou une perte de matériel se signalent immédiatement. Les premières minutes conditionnent la capacité à contenir un incident ; un signalement tardif par crainte d'être blâmé aggrave toujours la situation (voir {{ch:incidents-crise}}).

### Diffuser et faire vivre l'affiche

Une affiche seule ne change pas les pratiques ; elle rappelle un message porté par l'encadrement et répété par d'autres canaux. Le tableau suivant propose un dispositif minimal, à ajuster selon les moyens de l'établissement et du GHT.

| Public | Support | Moment |
|---|---|---|
| Nouveaux arrivants, internes, intérimaires | Affiche remise avec le livret d'accueil | Accueil et remise des accès |
| Équipes de soins | Présentation de cinq minutes par le cadre | Réunion de service, deux fois par an |
| Secrétariats et administration | Affiche et exercice d'hameçonnage | Campagne annuelle |
| Prestataires et télémainteneurs | Version adaptée annexée au contrat | Signature et intervention |
| Patients et visiteurs | Version simplifiée sur les espaces d'accueil | Permanente |

L'efficacité se mesure avec quelques indicateurs simples : taux de clic lors des campagnes d'hameçonnage simulé, nombre de messages suspects signalés, nombre de sessions trouvées ouvertes lors des visites de sécurité, délai entre l'incident et son signalement. Leur évolution figure au tableau de bord de sécurité (voir {{ch:tableau-de-bord-securite}}). L'affiche est révisée chaque année, et après tout incident marquant, pour rester alignée sur les menaces du moment et sur les outils réellement disponibles.

> **ATTENTION** — Ne prescrivez pas un geste que l'établissement ne rend pas possible. Exiger le verrouillage sans reconnexion rapide, interdire les clés USB sans solution d'échange de fichiers, ou proscrire l'IA grand public sans offrir d'outil validé, c'est fabriquer des contournements.
