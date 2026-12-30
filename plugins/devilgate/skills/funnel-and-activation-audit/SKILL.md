---
name: funnel-and-activation-audit
description: Diagnostiquer les fuites d'entonnoir (inscription sans action, faible activation, non-conversion payante), segmenter la qualité du trafic, détecter les frictions silencieuses et définir le Aha! Moment.
---

# Audit d'Entonnoir, Activation & Non-Conversion

Utiliser ce skill dès qu'un produit souffre d'inscriptions sans action, d'une faible rétention initiale ou d'un taux de conversion payant anormalement bas (ex. *« 100 nouveaux comptes créés, presque aucune action et < 1 % d'abonnés »*).

## 1. Ne jamais accuser le prix avant d'avoir vérifié l'activation
- Un utilisateur qui **ne réalise aucune action cœur** après inscription n'a pas encore perçu la valeur du produit : son non-abonnement est un symptôme d'**acquisition hors-cible**, de **friction d'onboarding** ou de **bug technique**, pas encore un problème de pricing.
- Séparer strictement 3 taux indépendants :
  1. **Taux d'activation** = `inscrits ayant accompli l'action cœur dans la fenêtre (24 h / 7 j)` ÷ `inscrits éligibles`
  2. **Taux d'exposition paywall** = `utilisateurs activés ayant vu l'offre` ÷ `utilisateurs activés`
  3. **Taux de conversion paywall** = `payeurs confirmés serveur` ÷ `utilisateurs ayant vu l'offre`

## 2. Reconstruire l'entonnoir exact (marche par marche)
Pour chaque étape observable dans la base de données (lecture seule) et/ou les logs/analytics, calculer effectif absolu, taux relatif à l'étape précédente et taux cumulé :
1. **Compte créé** (en excluant comptes internes/tests/bots).
2. **Identité vérifiée** (email / OTP / téléphone confirmé).
3. **Onboarding complété** (profil / espace / atelier configuré).
4. **Première action cœur** (ex. 1er client, 1re donnée métier, 1re commande ou 1re transaction).
5. **Seconde action / retour** (`J+1`, `J+3` ou `J+7` — preuve de valeur répétée).
6. **Intention d'achat** (visite page tarifs, clic CTA abonnement, ouverture checkout).
7. **Paiement confirmé serveur** (et analyse des échecs de paiement Mobile Money / carte / store).

Identifier la **plus grosse marche de chute** : c'est là que se concentre l'effort P0.

## 3. Segmenter pour débusquer les moyennes trompeuses
Croiser le taux d'activation selon les axes disponibles :
- **Canal d'acquisition / campagne / referrer** (distinguer utilisateurs cœur de cible vs curieux attirés par un message trop large).
- **Plateforme & appareil** (Android vs iOS vs Web, versions OS anciennes, connexions lentes / mode offline).
- **Géographie & langue** (pays, langue d'interface, devise locale).
- **Cohorte temporelle** (avant/après un déploiement ou un changement d'UI — utile pour repérer une régression).

## 4. Chasser les frictions et pannes silencieuses (comptes à 0 action)
Sur un échantillon pseudonymisé de comptes créés avec **0 action** :
- Vérifier les **erreurs API / serveur (`4xx`/`5xx`)**, échecs d'envoi OTP/email, timeouts ou crashes clients dans les 10 minutes suivant l'inscription.
- Inspecter le **premier écran post-inscription** (*empty state*, nombre de champs obligatoires avant de voir la valeur, jargon métier, temps de chargement).
- Comparer le **Time-to-First-Value (TTFV)** médian des rares utilisateurs actifs avec le temps passé avant abandon des inactifs.

## 5. Identifier le « Aha! Moment » et combler les trous de tracking
- Comparer les utilisateurs revenus à J+7 (ou payeurs) vs les décrocheurs pour isoler le comportement seuil le plus discriminant (ex. *≥ N objets métier créés dans les 48 h*).
- Si des étapes critiques ne sont pas observables aujourd'hui, proposer un **plan de tracking minimaliste (5 à 8 événements serveur/client sans PII)** avec nom d'événement, déclencheur exact et propriétés utiles.

## 6. Livrable attendu
1. **Tableau d'entonnoir chiffré** (`numérateur / dénominateur / % étape / % cumulé / période / exclusions`).
2. **Diagnostic des causes racines** classées par preuve observée vs hypothèse à vérifier.
3. **Plan d'action priorisé P0 / P1 / P2** (assigné à `@ux`, `@backend`, `@qa`, `@growth` ou `@cfo`) avec un **objectif mesurable** sur les prochains inscrits (ex. *sur les 50 ou 100 prochaines inscriptions*).
4. **Attendre un GO explicite** avant toute modification de code, tracking ou UI.
