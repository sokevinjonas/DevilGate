# 🚀 Workflow — De l'Idée au Déploiement (`idea-to-launch`)

Processus complet de l'équipe startup pour créer ou faire évoluer un produit de A à Z.

## Phase 1 — Challenge Business & Rentabilité (`@cfo` + `@growth` + `@pm`)
- [ ] Analyser le problème, la cible, les concurrents et le consentement à payer.
- [ ] Stress-tester la rentabilité : unit economics (Pessimiste / Réaliste / Optimiste), coûts cachés, marges, point mort (`startup-unit-economics-redteam`).
- [ ] Concevoir le packaging, le pricing et les boucles de rétention (`pricing`, `paywalls`, `churn-prevention`).
- [ ] Découper le MVP minimal rentable et les User Stories critiques.

## Phase 2 — Architecture & Contrats (`@architect` + `@security`)
- [ ] Choisir une architecture pragmatique + rédiger les ADR avec estimation FinOps (`system-architecture-and-deployment`).
- [ ] Modéliser la DB et spécifier les contrats API + règles d'auth/RBAC.
- [ ] Cartographier la surface d'attaque et les risques financiers (`nestjs-graphql` pour NestJS, `sharp-edges`).

## Phase 3 — Maquettes UI/UX Validées (`@ux` + `@frontend`)
- [ ] Suivre impérativement `agent-team/workflows/ui-screen-delivery.md`.
- [ ] Faire valider la maquette complète ou écran par écran **avant tout code Frontend/Mobile**.

## Phase 4 — 🚦 Porte GO & Implémentation (`@cto` → `@backend` + `@frontend`)
- [ ] Présenter le plan d'exécution précis et obtenir le **GO explicite** de l'utilisateur.
- [ ] Implémenter en TDD (`test-driven-development`), contrat API synchronisé (`api-contract-sync.md`).

## Phase 5 — Audit QA, Sécurité & Production (`@qa` + `@security` + `@devops`)
- [ ] Vérifier builds, tests unitaires/intégration/E2E (`verification-before-completion`, `webapp-testing`).
- [ ] Exécuter un audit différentiel de sécurité (`differential-review`, `spec-to-code-compliance`).
- [ ] Dérouler `agent-team/workflows/production-release.md` + plan de lancement (`launch`).
