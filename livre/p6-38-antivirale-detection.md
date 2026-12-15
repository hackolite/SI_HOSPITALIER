## Antivirus, détection et réponse sur les terminaux

Les outils de protection des terminaux réduisent le risque d'exécution de code malveillant et donnent des signaux utiles aux équipes de sécurité. Ils ne remplacent ni les mises à jour, ni le cloisonnement, ni les sauvegardes, ni la capacité de réponse. Ce chapitre distingue antivirus, EDR, détection réseau et supervision centralisée, puis décrit leur déploiement dans un environnement hospitalier où l'isolement d'un équipement peut lui-même avoir des conséquences sur les soins.

### Prévenir avant de détecter

Les contrôles les plus efficaces diminuent les occasions d'incident : authentification robuste, correctifs prioritaires, droits minimaux, filtrage des courriels et du Web, contrôle des applications, restriction des accès distants, segmentation, sauvegardes protégées et sensibilisation. Un outil de détection ne compense pas un compte administrateur partagé ou un système exposé dont le support est expiré.

L'antivirus classique compare notamment des fichiers à des signatures connues et applique des règles de réputation ou d'analyse. L'EDR (*Endpoint Detection and Response*) collecte des événements du poste, repère certains comportements suspects et peut aider à investiguer ou à contenir un incident. Les outils de détection réseau observent des communications et écarts de comportement ; une plateforme SIEM centralise et corrèle des événements. Ces capacités sont complémentaires et leur nom commercial ne garantit ni couverture ni réponse effective.

| Capacité | Rôle principal | Limite à connaître |
|---|---|---|
| Antivirus / antimalware | Bloquer ou mettre en quarantaine des éléments connus ou suspects | Peut manquer un comportement inédit ou légitime détourné |
| EDR | Observer, investiguer et parfois contenir un terminal | Dépend de l'agent, de sa configuration et de la réponse humaine |
| Détection réseau | Repérer des communications ou écarts inhabituels | Chiffrement et visibilité partielle limitent l'analyse |
| SIEM / SOC | Corréler, qualifier et escalader les événements | Une alerte sans propriétaire ou procédure reste sans effet |

### Concevoir la couverture

L'inventaire sert de dénominateur : postes, serveurs, terminaux mobiles et systèmes spécialisés sont recensés par catégorie, site, criticité, propriétaire et niveau de support. Le tableau de bord distingue les équipements couverts, hors ligne, en erreur, non compatibles et en dérogation. Un taux de couverture élevé sur un inventaire incomplet n'est pas une preuve de protection.

Les règles sont adaptées aux populations. Les postes bureautiques peuvent utiliser un socle standard ; les serveurs et équipements cliniques nécessitent des tests et fenêtres spécifiques ; les dispositifs médicaux dont l'agent n'est pas supporté sont compensés par une segmentation et une surveillance adaptées. Les exclusions sont rares, limitées à un périmètre précis, approuvées, révisées et assorties d'une échéance.

La configuration est gérée centralement et protégée contre les désactivations non autorisées. Les mises à jour des moteurs et règles sont vérifiées ; les alertes sur agents absents, signatures anciennes ou communication interrompue sont traitées comme des événements de sécurité. Les procédures distinguent panne de l'agent et incident sur le terminal.

### Organiser l'investigation et le confinement

Le contrat d'exploitation ou le dispositif interne précise qui surveille, qui qualifie, qui contacte l'établissement et qui peut isoler un système. L'analyste peut recommander un confinement ; l'autorité habilitée tient compte des conséquences cliniques, de la sécurité des personnes, de la continuité et des risques de propagation. Les systèmes critiques ne sont pas déconnectés automatiquement sans évaluation et procédure approuvée, sauf mécanisme explicitement validé pour le contexte.

**Scénario fictif.** Un EDR signale une activité inhabituelle sur un poste de consultation. Le SOC contacte l'astreinte, qui confirme le service, l'utilisateur, les dossiers potentiellement concernés et les dépendances. Le responsable clinique et la DSI déterminent si le poste peut être isolé sans interrompre une activité urgente ; un poste de remplacement et un canal de communication sont préparés. Les journaux sont préservés, les comptes potentiellement exposés sont examinés et la direction est informée selon le niveau d'incident.

Les équipes évitent de supprimer les preuves ou de réinstaller trop tôt le poste. Elles appliquent la procédure de réponse, identifient l'étendue, préservent les éléments utiles, contiennent le risque, rétablissent depuis une source maîtrisée et surveillent les récurrences. Les décisions et heures sont consignées. La gestion de crise est décrite au chapitre incidents.

### Tester la capacité de réponse

La recette vérifie le déploiement, la remontée d'alertes, l'accès du SOC, les contacts hors heures ouvrées, le déclenchement d'une procédure et le rétablissement d'un terminal. Les tests sont autorisés, non destructifs et réalisés dans un environnement adapté ; aucun code malveillant réel n'est nécessaire pour vérifier les circuits d'alerte. L'établissement s'assure que les simulations et fichiers de test sont préalablement convenus avec l'équipe de surveillance.

Les exercices de table permettent de tester les décisions sans toucher à la production : un terminal suspect, un serveur clinique, un fournisseur inaccessible ou une alerte en pleine nuit. Ils vérifient les responsabilités et la continuité autant que la performance des outils.

| Indicateur | Interprétation utile |
|---|---|
| Couverture de l'inventaire par catégorie | Repère les actifs non protégés ou non connus |
| Agents en erreur ou silencieux | Mesure la capacité de détection réelle |
| Délai de qualification et d'escalade | Évalue la chaîne de réponse |
| Alertes récurrentes et causes | Oriente les corrections de fond |
| Exercices réussis et actions clôturées | Vérifie la capacité opérationnelle |

### Choisir une capacité soutenable

Comparer les offres sur les systèmes compatibles, la qualité des alertes, l'administration, les mises à jour, la localisation et l'accès aux données, l'intégration avec le SIEM, les horaires de surveillance, les délais de notification, les modalités d'isolement, les coûts récurrents et la réversibilité. Le marché précise qui peut prendre des mesures, quelles informations le fournisseur reçoit et comment l'établissement récupère les événements en fin de contrat.

> **NOTE** — Un fournisseur de SOC n'accepte pas le risque de l'établissement. Il apporte une capacité de surveillance et de conseil selon un contrat ; l'organisation conserve la décision de confinement, de communication et de reprise.

### À retenir / à faire

- Maintenir un inventaire fiable et mesurer la couverture par population, pas par un pourcentage isolé.
- Adapter les protections et exclusions aux contraintes des terminaux et dispositifs médicaux.
- Préétablir qui qualifie, contacte et peut autoriser un isolement, notamment en contexte de soin.
- Exercer les alertes, l'escalade et le rétablissement avec les équipes internes et les prestataires.

**En résumé.** La détection n'a de valeur que si elle couvre les actifs, produit des alertes exploitables et déclenche une réponse sûre. La capacité humaine, la préparation métier et la continuité sont aussi importantes que l'agent installé.
