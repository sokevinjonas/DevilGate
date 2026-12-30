---
name: sql-and-data-quality-audit
description: Auditer la qualité d'une base SQL ou d'exports CSV/Excel/JSON et écrire des requêtes analytiques lecture seule fiables, reproductibles et sans PII.
---

# Audit Qualité des Données & Requêtage Analytique (SQL / Python)

Utiliser ce skill pour explorer une base de données (PostgreSQL, MySQL, SQLite, BigQuery) ou des fichiers (CSV, Excel, Parquet, JSON), vérifier l'intégrité des données avant analyse et produire des requêtes propres et reproductibles.

## 1. Garde-fous d'accès et de confidentialité
- **Lecture seule stricte** : utiliser exclusivement `SELECT` / `WITH ... SELECT` / `EXPLAIN`. Ne jamais exécuter d'écriture (`INSERT`, `UPDATE`, `DELETE`, `ALTER`, `DROP`, `TRUNCATE`) sur une base applicative pendant une analyse.
- **Protection de la production** : limiter les scans lourds (`WHERE created_at >= ...`, filtres sur colonnes indexées, `LIMIT` lors de l'exploration) ; privilégier un réplica, un snapshot ou un export si disponible.
- **Zéro PII dans les sorties** : ne jamais afficher emails, noms complets, téléphones, adresses ou jetons en clair dans les tableaux de résultats ou rapports. Agréger ou utiliser des identifiants techniques / hashés.

## 2. Évaluation des sources (Grille ROCCC) & Checklist Qualité
Avant d'agréger ou de calculer le moindre KPI, qualifier la source selon **ROCCC** :
- **Reliable** (fiable, exacte, peu bruitée), **Original** (source primaire serveur plutôt que copie transformée), **Comprehensive** (contient toutes les variables critiques), **Current** (à jour pour la fenêtre étudiée), **Cited** (origine, requête et date d'extraction tracées).

Contrôler ensuite systématiquement ces 7 dimensions et consigner toute correction dans un **journal de nettoyage (*cleaning changelog*)** :
1. **Complétude** : taux de `NULL`, chaînes vides ou valeurs sentinelles (`"N/A"`, `0`, `1970-01-01`) sur les colonnes clés (`user_id`, `created_at`, `status`, `amount`, `country`).
2. **Unicité & doublons** : comptes dupliqués, événements rejoués, webhooks comptés deux fois, transactions sans clé d'idempotence.
3. **Intégrité référentielle** : lignes orphelines (commandes sans utilisateur, abonnements sans facture, événements sans compte associé).
4. **Cohérence temporelle & fuseaux horaires** : timestamps UTC vs heure locale, dates futures ou incohérentes (`updated_at < created_at`, action antérieure à l'inscription).
5. **Cohérence unités & devises** : centimes vs unités majeures, mélanges de devises (ex. XOF / GHS / EUR / USD) additionnés sans conversion.
6. **Bruit & pollution** : comptes internes/fondateurs, données de seed/staging, bots, tests QA automatisés qui faussent les taux.
7. **Réconciliation multi-sources** : écart entre événements analytics client (bloqués par adblockers/offline) et table transactionnelle serveur.

## 3. Bonnes pratiques SQL & Python analytiques
- Structurer les requêtes complexes en **CTE nommées et lisibles** (`clean_users`, `first_actions`, `funnel_steps`, `summary`) plutôt qu'en sous-requêtes imbriquées opaques.
- Toujours expliciter la **grain** d'une table ou d'une jointure (1 ligne = 1 utilisateur ? 1 session ? 1 commande ?) pour éviter la multiplication silencieuse des lignes lors d'un `LEFT JOIN`.
- En Python (`pandas` / `duckdb`), fixer les types explicites (`parse_dates`, `dtype`), conserver la séparation entre fichier brut immuable et jeu nettoyé, et rendre le script exécutable de bout en bout sans état caché.

## 4. Motifs de requêtes standards
- **Entonnoir basé sur événements/tables** : 1 CTE `eligible_users` (filtrée des comptes test et bornée sur une fenêtre complète) + agrégations `MIN(created_at)` par jalon métier + `COUNT(DISTINCT user_id)` par étape.
- **Rétention par cohorte** : attribuer chaque utilisateur à sa cohorte d'inscription (`DATE_TRUNC('week', signup_at)`), calculer l'âge en jours/semaines de chaque activité ultérieure et exclure les périodes non encore écoulées (cohortes immatures).
- **Contrôle d'anomalies** : séries quotidiennes (`COUNT(*)`, `SUM(amount)`) avec comparaison à la médiane glissante sur 14/28 jours pour repérer ruptures de collecte ou pics anormaux.

## 5. Gouvernance du cycle de vie (Manage · Archive · Destroy)
Lors de tout audit de base ou de jeu de données, vérifier aussi l'aval du cycle de vie :
- **Gérer (*Manage*)** : dictionnaire de données à jour, contraintes d'intégrité (`NOT NULL`, clés étrangères, index), contrôle d'accès moindre privilège et sauvegardes testées.
- **Archiver (*Archive*)** : politique de séparation données chaudes (production active) vs données froides (historique archivé ou exports versionnés).
- **Détruire (*Destroy*)** : durée de conservation définie, purge automatique des données temporaires/expirées (logs, médias temporaires, comptes supprimés) et anonymisation irréversible avant suppression.

## 6. Livrable attendu
1. **Fiche santé & ROCCC des données** : périmètre inspecté, volume de lignes, anomalies P0/P1/P2 détectées, *cleaning changelog* et règles d'exclusion appliquées.
2. **Requêtes SQL ou scripts Python prêts à exécuter** (commentés, lecture seule, reproductibles).
3. **Résultats chiffrés vérifiés** avec date d'extraction, risques d'archivage/rétention et mises en garde sur les biais restants.
