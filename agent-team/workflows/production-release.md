# ✅ Workflow — Checklist Production & Déploiement (`production-release`)

À valider par `@security`, `@qa` et `@devops` avant tout déploiement staging/production.

## 1. Sécurité & Conformité (`@security`)
- [ ] Aucun secret, token, `.env` ou clé privée dans le dépôt Git.
- [ ] Auth, RBAC, ownership et rate-limiting vérifiés sur tous les points d'entrée.
- [ ] Flux financiers : montants lus côté serveur, signatures webhooks vérifiées, idempotence active.
- [ ] Audit différentiel effectué sur les changements critiques (`differential-review`).

## 2. Qualité & Non-Régression (`@qa`)
- [ ] Typecheck + Linter + Tests unitaires/intégration/E2E fraîchement exécutés et 100 % verts.
- [ ] Builds de toutes les cibles (Backend, Web, Mobile) réussis sans erreur.

## 3. Infrastructure, DB & FinOps (`@devops`)
- [ ] `DATABASE_SYNC=false` / migrations testées et réversibles.
- [ ] Backup DB vérifié et plan de rollback < 5 min documenté.
- [ ] Healthcheck, logs structurés (sans PII) et alertes erreurs/coûts activés.

## 4. Lancement & Tracking (`@growth`)
- [ ] Tracking des événements clés (inscription, activation, paiement, churn) vérifié.
- [ ] Plan de lancement et support utilisateurs prêts (`launch`).
