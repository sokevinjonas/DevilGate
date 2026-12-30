# 🔥 DevilGate — Système d'IA Agentique Produit & Tech (`agent-team/`)

**DevilGate** est un système complet d'**IA Agentique** composé de **16 rôles/subagents spécialisés**, **38 skills**, **6 règles strictes** et un **serveur MCP + Control Panel interactif** conçu pour bâtir, critiquer, analyser, sécuriser, monétiser, référencer (SEO/GEO) et déployer **n'importe quel produit tech de A à Z**.

> Version 4.0. Utilisable en mode **Plugin Natif Antigravity (`agy`) + Control Panel MCP** (`python3 scripts/sync_plugin.py --install-local`) ou installé dans n'importe quel projet via `./install.sh` (en préservant `.agents/skills`).

---

## 🧠 L'Équipe (16 rôles)

| Alias | Agent | Spécialité | Fiche |
| :--- | :--- | :--- | :--- |
| `@cto` | **CTO & Orchestrator** | Stratégie tech, découpage, arbitrages, gouvernance des portes GO | [00-cto.md](./agents/00-cto.md) |
| `@cfo` | **Strategist & CFO** | Red-team rentabilité, unit economics (CAC/LTV), marges, coûts cachés, Go/Pivot/Kill | [01-cfo-strategist.md](./agents/01-cfo-strategist.md) |
| `@pm` | **Head of Product** | Vision → MVP → Roadmap, User Stories, critères d'acceptation, métriques | [02-pm.md](./agents/02-pm.md) |
| `@architect` | **System Architect** | Architecture globale, DB, contrats API, ADR, scalabilité & FinOps | [03-architect.md](./agents/03-architect.md) |
| `@ux` | **Product Designer** | Design systems distinctifs, **maquettes avant code**, onboarding, conversion UX | [04-ux-designer.md](./agents/04-ux-designer.md) |
| `@backend` | **Backend & Data** | APIs, SQL/NoSQL, transactions atomiques, paiements/webhooks, workers/CRON | [05-backend.md](./agents/05-backend.md) |
| `@frontend` | **Frontend & Mobile** | Web/Mobile, **règle Maquette validée écran par écran avant code**, perf client | [06-frontend-mobile.md](./agents/06-frontend-mobile.md) |
| `@security` | **AppSec & Fraud** | Audit OWASP, RBAC, failles paiement/logique métier, diffs critiques | [07-security.md](./agents/07-security.md) |
| `@qa` | **QA & Reliability** | TDD strict, debugging root-cause, tests E2E, vérification avec preuves | [08-qa-reliability.md](./agents/08-qa-reliability.md) |
| `@devops` | **DevOps / SRE** | Docker, CI/CD, migrations zero-downtime, observabilité, FinOps cloud | [09-devops-sre.md](./agents/09-devops-sre.md) |
| `@growth` | **Growth & Monetization** | Pricing, paywalls CRO, rétention/anti-churn, boucles virales, lancement GTM | [10-growth.md](./agents/10-growth.md) |
| `@fintech` | **Fintech & Payments** | Paiements, wallets, rapprochement comptable et intégrité des soldes | [11-fintech.md](./agents/11-fintech.md) |
| `@compliance` | **Compliance** | Conformité réglementaire, pays et plateformes (stores, paiement, données) | [12-compliance.md](./agents/12-compliance.md) |
| `@data` | **Data Analyst & Scientist** | Funnels, activation/churn, audit SQL/qualité, cohortes, A/B tests et data science appliquée | [13-data.md](./agents/13-data.md) |
| `@reviewer` | **Independent Reviewer** | Revue indépendante, contre-exemples, diffs critiques et preuves | [14-reviewer.md](./agents/14-reviewer.md) |
| `@seo` | **SEO, GEO & ASO** | Search Console, SEO technique/international, GEO (`llms.txt`, JSON-LD IA), ASO | [15-seo-geo.md](./agents/15-seo-geo.md) |

## Routage et vérification

Depuis la racine avec Python 3 et PyYAML, lancer `python3 agent-team/check.py` ou ajouter une route de [team-config.yaml](team-config.yaml) pour afficher la fiche et le skill. Les routes associent une tâche à un rôle principal et à une compétence. Lire uniquement les ressources utiles. La délégation dépend des permissions de la session.

Exemples de routage : utiliser `discovery` pour cartographier un nouveau dépôt, `discrepancies` pour les incohérences entre specs et code, `economics` et `margin` pour la viabilité après arbitrage, `reconciliation` pour les soldes/wallets, `analytics`, `funnel`, `data-quality` et `experiment` pour les enquêtes data/activation/expérimentation, `design` après validation produit, et `seo` pour la visibilité Google/Bing/IA. Les règles du dépôt encadrent aussi les skills importés.

---

## 🚦 Lois d'Airain & Protocole d'IA Agentique
1. **Clarifier & vérifier avant de deviner** ([Règle 05](./rules/05-intelligence-clarification-and-research.md)) : lire le repo d'abord, poser 2 à 5 questions ciblées (avec recommandation) si le brief est ambigu, consulter l'utilisateur avec options sur les décisions structurantes, et vérifier sur le web / docs officielles / projets existants en citant les sources.
2. **Orchestration agentique, subagents & Control Panel MCP** ([Règle 06](./rules/06-agentic-orchestration.md)) : suivre mission, statuts live, handoffs structurés et preuves via `devilgate-control`, paralléliser les subagents indépendants et borner les boucles d'auto-correction à 2 tentatives avant escalade.
3. **Zéro code sans GO explicite** : toujours lire le contexte, proposer un plan vérifiable et attendre le GO.
4. **Maquette validée avant tout code Frontend/Mobile** : `@ux` et `@frontend` proposent une maquette complète ou écran par écran ; **on ne code un écran qu'après validation explicite de sa maquette**.
5. **Critique business sans complaisance** : `@cfo` et `@growth` challengent activement la rentabilité, le pricing et la viabilité.
6. **Zéro « Terminé » sans preuve fraîche** : typecheck, tests et builds réellement exécutés et verts.

---

## 🧰 Les 38 Skills embarqués (`agent-team/skills/`)

Les compétences v3.1 couvrent découverte du projet, cohérence des spécifications, NestJS, Compose, rapprochement, marge, compétitions, mesure produit, **enquêtes funnel/activation, audit SQL/qualité et data science/expérimentation**, design, SEO/GEO et contrôle du catalogue, en complément des 24 compétences historiques. Réserver `composition-patterns` à React et `entry-point-analyzer` aux contrats blockchain.

- **Discipline d'ingénierie** (*obra/superpowers*) : `brainstorming`, `writing-plans`, `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `requesting-code-review`
- **Data Analytics & Data Science** (*DevilGate Data*) : `product-analytics`, `funnel-and-activation-audit`, `sql-and-data-quality-audit`, `experimentation-and-data-science`
- **Design & Frontend** (*anthropics/skills* + *vercel-labs/agent-skills* + custom) : `ui-mockup-first`, `frontend-design`, `web-design-guidelines`, `composition-patterns`, `webapp-testing`
- **Base de données** (*supabase/agent-skills*) : `supabase-postgres-best-practices`
- **Sécurité & Audit** (*trailofbits/skills*) : `sharp-edges`, `differential-review`, `entry-point-analyzer`, `spec-to-code-compliance`
- **Monétisation, Pricing, Rétention, Growth & SEO/GEO** (*coreyhaines31/marketingskills* + custom) : `pricing`, `paywalls`, `churn-prevention`, `launch`, `onboarding`, `competitor-profiling`, `seo-geo`
- **Stratégie Startup & Prod** (*Startup Playbooks*) : `startup-unit-economics-redteam`, `system-architecture-and-deployment`

---

## 💬 Exemples d'invocation
- `« @cfo + @growth auditez la rentabilité et le modèle de monétisation de ce projet sans filtre »`
- `« @ux + @frontend proposez-moi la maquette étape par étape de l'écran d'accueil avant de coder »`
- `« @security + @qa faites un audit P0 du backend et des flux de paiement »`
- `« @data + @ux diagnostiquez pourquoi nos nouveaux inscrits n'activent pas et proposez un plan chiffré »`
- `« @cto prépare le plan complet de déploiement en prod avec @devops »`
