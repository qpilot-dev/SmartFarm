# SmartFarm

SmartFarm est un projet pilote d’intelligence artificielle appliqué à l’analyse de données agricoles.

Le projet part d’un système de **Machine Learning** permettant d’estimer le risque de stress hydrique à partir de données issues de capteurs agricoles, avec un tableau de bord permettant de visualiser les résultats.

Il a ensuite été étendu avec un **chatbot en langage naturel**, permettant d’interroger les données sans avoir à connaître leur structure ni le langage SQL.

## Données et Machine Learning

Les données utilisées proviennent de capteurs agricoles et comprennent notamment la température, l’humidité ambiante, l’humidité du sol, le secteur ainsi que la date et l’heure des mesures.

Les données sont préparées puis enrichies avec une indication de stress hydrique et un risque prédit par un modèle de Machine Learning.

Un tableau de bord permet de consulter les données traitées et les prédictions obtenues.

## Chatbot

Le chatbot permet de poser des questions directement en langage naturel.

Le traitement repose sur deux étapes principales :

- **Question → Query** : compréhension de la question et génération d'une requête permettant d'interroger les données.
- **Query → Réponse** : exécution de la requête et génération d'une réponse naturelle en français à partir du résultat obtenu.

Une couche de sécurité et d’audit accompagne également le chatbot afin de contrôler les requêtes et de conserver un historique minimal des interactions.

## Intelligence artificielle

La compréhension des questions utilise actuellement des **embeddings** et un **retrieval sémantique** afin d’identifier les éléments du schéma de données les plus pertinents.

Cette approche constitue une première base de **RAG**, dans laquelle le modèle reçoit un contexte pertinent récupéré à partir de la question avant de générer le Query Plan.

Le projet utilise volontairement des modèles locaux relativement légers, notamment **Qwen**, car il s’agit d’un cas d’usage pilote. L’objectif est dans un premier temps de valider le concept et l’architecture avec des ressources limitées.

## Évolution du projet

Les interactions et les Query Plans générés sont conservés afin de pouvoir progressivement constituer des données de référence et améliorer le système.

À terme, ces données pourront servir à réaliser du **fine-tuning** des modèles utilisés pour les deux étapes principales du chatbot :

- Question → Query
- Query → Réponse

L’objectif serait ainsi d’adapter progressivement les modèles au vocabulaire, aux données et aux besoins spécifiques de SmartFarm.

À plus long terme, le projet pourrait évoluer vers une architecture **agentique**, dans laquelle une IA coordonnerait les différentes briques de la partie générative : récupération du contexte, génération, validation, constitution des données d’entraînement et amélioration progressive des modèles.

Une évolution possible serait également de faire évoluer le schéma actuel vers une **ontologie métier agricole**, afin de représenter plus précisément les concepts et relations propres au domaine.

## Vision

SmartFarm constitue donc une première expérimentation combinant **Machine Learning, IA générative, embeddings et retrieval sémantique** autour d’un cas d’usage agricole concret.

Le projet est volontairement conçu comme une base évolutive : le chatbot actuel permet de valider le concept, tandis que les données produites par son utilisation pourront servir à construire progressivement une IA plus spécialisée et, à terme, à mettre en place une orchestration agentique des différents composants.


## Captures d'écran

![entry](screenshots/entry.png)

![utilisateur](screenshots/utilisateur.png)

![moduleA](screenshots/moduleA.png)

![moduleB1](screenshots/moduleB1.png)

![moduleB2](screenshots/moduleB2.png)

![programmeur](screenshots/programmeur.png)

![programmeurA](screenshots/programmeurA.png)

![programmeurB](screenshots/programmeurB.png)

![moduleB3](screenshots/moduleB3.png)

![moduleC](screenshots/moduleC.png)
