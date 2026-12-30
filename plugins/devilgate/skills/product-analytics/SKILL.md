---
name: product-analytics
description: Définir la North Star Metric, le plan d'événements sans PII, les cohortes d'activation/rétention et les seuils de décision produit.
---

# Définir Événements, Cohortes, Activation et Rétention

Utiliser ce skill pour cadrer la mesure produit d'une application web, mobile ou SaaS : choix des KPIs structurants, taxonomie d'événements, suivi de cohortes et réconciliation serveur.

## 1. Hiérarchie de métriques (zéro vanity metric)
- Définir **1 North Star Metric** qui capture la valeur réellement délivrée à l'utilisateur (ex. actions métier abouties par semaine, jamais de simples pages vues ou téléchargements bruts).
- La décomposer en **3 à 5 métriques d'entrée actionnables** : Acquisition qualifiée, Activation (1re valeur), Engagement récurrent, Rétention, Monétisation.

## 2. Spécification d'événements fiables et sans PII
- Pour chaque événement critique, spécifier : **nom normalisé** (`objet_action`), **source de vérité** (serveur prioritaire pour création, transaction, paiement), **identifiant pseudonyme**, **clé de déduplication**, **horodatage UTC** et **propriétés minimales** (jamais d'email, nom ou téléphone en clair).
- Séparer strictement **tentative**, **succès**, **échec**, **annulation** et **remboursement**.
- Exclure comptes de test, utilisateurs internes, bots et événements rejoués.

## 3. Rigueur de calcul des cohortes et de la rétention
- Toujours formuler la question d'analyse au format **SMART** (*Specific, Measurable, Action-oriented, Relevant, Time-bound*) avant d'extraire les chiffres.
- Toujours afficher **numérateur**, **dénominateur**, **fenêtre temporelle** et **couverture** (ex. pourcentage d'événements client réconciliés avec la base serveur).
- Pour la rétention (J+1 / J+7 / J+30 ou retour périodique/saisonnier), compter uniquement les utilisateurs ayant eu une période suivante **complètement écoulée et accessible** ; marquer toute cohorte immature comme **indéterminée**.
- Rapporter séparément les segments sans offre disponible ou bloqués par une contrainte externe, et fixer le **seuil de décision** avant de regarder le résultat.

## 4. Partage, Visualisation & Data Storytelling (*Share → Act*)
- **Adapter le choix de graphique à la question** : courbe temporelle pour une tendance, barres horizontales triées pour une comparaison ou un entonnoir, heatmap pour une matrice de cohortes, nuage de points pour une relation entre deux variables — éviter les camemberts surchargés et les doubles axes trompeurs.
- **Honnêteté visuelle** : axes commençant à zéro pour les barres, unités et période visibles dans le titre, titre formulé comme un **enseignement clé** (*« 68 % des inscrits décrochent avant la création du 1er client »*) plutôt qu'un intitulé passif (*« Graphique d'activation »*).
- **Vérification anti-biais** : rappeler explicitement la différence entre **corrélation et causalité**, et signaler tout biais d'échantillonnage, de confirmation ou d'interprétation avant de recommander une action.
