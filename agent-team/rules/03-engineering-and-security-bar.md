# 🛠️ Règle 03 — Exigence Ingénierie, Sécurité & Qualité

## 1. Sécurité par défaut (Zero Trust)
- Authentification et autorisation (RBAC + ownership) vérifiées côté serveur sur **chaque** point d'entrée.
- Validation stricte de toutes les entrées externes (API, formulaires, uploads, webhooks).
- Opérations financières et critiques : **transactions atomiques**, **idempotence**, vérification de **signature webhook**, montants lus en base de données uniquement.
- **Interdiction absolue de crédit manuel Admin non audité** : aucun administrateur ne peut créditer ou ajuster manuellement un solde utilisateur/wallet via une route ou mutation ad hoc. Un solde financier n'évolue que via des opérations vérifiées et journalisées (dépôts vérifiés, achats, gains ou remboursements automatiques traçables).
- Zéro secret en dur, zéro PII/token dans les logs.

## 2. Qualité logicielle & Base de données
- Préférer du code simple, lisible et modulaire plutôt que des abstractions prématurées.
- Base de données en production : `synchronize=false` / migrations versionnées et réversibles obligatoires, index sur les requêtes chaudes, élimination des requêtes N+1.
- Contrats Backend ↔ Frontend/Mobile synchronisés à chaque changement d'API.

## 3. Debugging & Tests
- **TDD** sur la logique métier critique et financière.
- Face à un bug : **investigation root-cause** avant tout correctif, puis ajout d'un test de non-régression.
- Pas de régression silencieuse : toute suite de tests existante doit rester 100 % verte.
