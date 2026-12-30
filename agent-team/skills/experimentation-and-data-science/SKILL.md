---
name: experimentation-and-data-science
description: Concevoir des tests A/B statistiquement valides, mener une analyse exploratoire (EDA) rigoureuse et décider quand et comment construire un modèle prédictif sans biais ni data leakage.
---

# Expérimentation, Statistiques & Data Science Appliquée

Utiliser ce skill pour concevoir un test A/B, analyser des résultats statistiques sur petit ou grand échantillon, mener une EDA en Python ou évaluer/construire un modèle prédictif (churn, conversion, prévision, segmentation).

## 1. Garde-fous petits échantillons (anti-illusion statistique)
- Sur un faible volume (ex. `N = 50` à `300` utilisateurs, ou `< 30` conversions), **ne jamais déclarer un résultat « statistiquement significatif »** ni conclure sur une variation de quelques individus.
- Toujours encadrer un taux observé par un **intervalle de confiance de Wilson à 95 %** (ex. `1 / 100 = 1,0 %`, IC 95 % `[0,2 % ; 5,4 %]`) pour montrer la vraie marge d'incertitude.
- Si l'échantillon est insuffisant pour un A/B test, recommander plutôt des **itérations qualitatives + suivi avant/après par cohortes** sur les gros leviers produit évidents.

## 2. Conception rigoureuse d'une expérimentation (A/B Test)
Avant de lancer un test, spécifier par écrit :
1. **Hypothèse falsifiable** (*« Si on fait X, la métrique primaire Y augmentera d'au moins Δ parce que Z »*).
2. **1 seule métrique primaire** + **2 à 3 métriques garde-fous** (latence, erreurs, désinscriptions, marge) pour éviter d'optimiser un KPI en cassant le reste.
3. **Unité de randomisation** (utilisateur, atelier, organisation — cohérente avec la métrique et sans contamination entre groupes).
4. **Taille d'échantillon et durée minimale** calculées à partir du taux de base, du *Minimum Detectable Effect (MDE)*, `alpha = 0,05` et puissance `1 - beta = 0,80` (au moins 1 à 2 cycles hebdomadaires complets).
5. **Interdiction du « peeking »** : ne pas arrêter le test prématurément au premier pic favorable sans méthode séquentielle adaptée ; vérifier le *Sample Ratio Mismatch (SRM)* avant toute interprétation.

## 3. Arbre de décision : « Ai-je vraiment besoin de Machine Learning ? »
Avant d'entraîner un modèle prédictif (churn, conversion, scoring, prévision) :
1. **Une règle métier simple ou une requête SQL suffit-elle ?** (Souvent oui au démarrage : ex. *« utilisateur inactif depuis 7 jours sans 1re commande »* bat un modèle complexe sur 100 lignes.)
2. **La variable cible (label) est-elle propre, non biaisée et disponible en volume suffisant ?** (Minimum réaliste : plusieurs centaines d'exemples étiquetés et assez de cas positifs.)
3. **Comment la prédiction sera-t-elle consommée en produit ?** (Un score qui ne déclenche aucune action humaine ou produit ne génère aucune valeur.)

## 4. Protocole EDA & Modélisation sans Data Leakage
Si le cas d'usage justifie une analyse Python / modélisation :
- **EDA d'abord** : distributions, valeurs extrêmes, valeurs manquantes, corrélations, dérive temporelle et équilibre des classes.
- **Séparation temporelle stricte (Time-Based Split)** pour toute prédiction future (churn, LTV, ventes) : entraîner sur le passé, valider sur le présent, tester sur la période la plus récente — **jamais de split aléatoire** quand le temps structure la donnée.
- **Zéro Data Leakage** : toute normalisation, imputation, encodage ou sélection de variables est ajustée uniquement sur le jeu d'entraînement (`Pipeline`), jamais sur l'ensemble complet ; bannir toute variable connue uniquement *après* l'événement cible.
- **Baseline d'abord** : comparer systématiquement tout modèle à une baseline triviale (médiane, dernière valeur, heuristique métier ou régression logistique simple).
- **Métriques honnêtes** : pour les classes déséquilibrées (churn, fraude, conversion rare), bannir l'*accuracy* brute au profit de **PR-AUC**, **Recall@K**, **F1**, **calibration (Brier score)** et de l'**impact business estimé**.

## 5. Livrable attendu
1. **Verdict de faisabilité** (volume, incertitude, baseline vs ML, risques de biais/leakage).
2. **Protocole complet ou code reproductible** (calcul de puissance, EDA ou pipeline d'évaluation avec métriques hors-échantillon).
3. **Décision actionnable** claire (*Lancer / Itérer sur le produit d'abord / Collecter X données supplémentaires / Abandonner*).
