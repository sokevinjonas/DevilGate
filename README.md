<div align="center">

<img src="./assets/devilgate-logo.png" alt="DevilGate Logo" width="112" height="112" />

# DevilGate

**L'équipe d'agents IA open-source construite autour de 4 Portes d'Airain.**<br/>
*Concevoir, challenger, sécuriser, monétiser, référencer et déployer n'importe quel produit tech de A à Z.*

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-E11D48?style=flat-square&labelColor=0B0F17" alt="License MIT" /></a>
  <img src="https://img.shields.io/badge/Version-4.0-F8FAFC?style=flat-square&labelColor=0B0F17" alt="Version 4.0" />
  <img src="https://img.shields.io/badge/Agents-16_Rôles-E11D48?style=flat-square&labelColor=0B0F17" alt="16 Roles" />
  <img src="https://img.shields.io/badge/Skills-38_Modules-1E293B?style=flat-square&labelColor=0B0F17" alt="38 Skills" />
  <img src="https://img.shields.io/badge/Routes-16_Parcours-1E293B?style=flat-square&labelColor=0B0F17" alt="16 Routes" />
  <a href="./CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-Welcome-10B981?style=flat-square&labelColor=0B0F17" alt="PRs Welcome" /></a>
</p>

<p>
  <a href="#-installation-en-10-secondes">Installation</a> &nbsp;·&nbsp;
  <a href="#-les-4-portes-dairain">Les 4 Portes d'Airain</a> &nbsp;·&nbsp;
  <a href="#-architecture--les-16-rôles">L'Équipe (16 rôles)</a> &nbsp;·&nbsp;
  <a href="#-skills-workflows--routes">Skills &amp; Routes</a> &nbsp;·&nbsp;
  <a href="#-exemples-dinvocation">Exemples</a> &nbsp;·&nbsp;
  <a href="./CONTRIBUTING.md">Contribuer</a>
</p>

<br/>

<img src="./assets/devilgate-banner.jpg" alt="DevilGate — Open-Source AI Agent Team Banner" width="100%" />

</div>

---

## Pourquoi DevilGate ?

La plupart des assistants IA codent trop vite, sans challenger la rentabilité, sans valider l'interface et sans prouver que tout passe réellement au build.

**DevilGate** embarque dans n'importe quel dépôt une véritable équipe produit, data & ingénierie (**16 rôles**, **38 skills**, **4 workflows**, un validateur `check.py`) régie par une discipline non négociable : **rien ne passe en code ni en production sans franchir ses portes de contrôle**.

- **Tool-agnostic & 100 % portable** — Fonctionne par lecture directe (`AGENTS.md`, `team-config.yaml`, `.agents/skills`) sur n'importe quel projet Web, Mobile, SaaS, Fintech ou API.
- **Agents proactifs, pas devins** — Chaque agent lit le repo d'abord, **pose 2 à 5 questions ciblées avec recommandation** si le besoin est flou, **consulte sur les choix structurants** et **vérifie sur le web / docs officielles** avant d'affirmer ([Règle 05](./agent-team/rules/05-intelligence-clarification-and-research.md)).
- **Red-Team sans complaisance** — `@cfo`, `@growth` et `@reviewer` démontent les angles morts business, marges, sécurité et specs avant qu'ils ne coûtent cher.
- **Maquette-First obligatoire** — Aucune ligne de code Frontend/Mobile n'est écrite avant validation explicite de la maquette par l'utilisateur.
- **Catalogue vérifié par code** — `python3 agent-team/check.py` contrôle les fiches agents, les liens Markdown, le registre `.agents/skills.json` et toutes les routes.

---

## 🚦 Les 4 Portes d'Airain

<div align="center">
  <img src="./assets/devilgate-pipeline.jpg" alt="DevilGate Execution Pipeline — 4 Iron Gates" width="100%" />
</div>

<br/>

| Porte | Règle non négociable | Référence |
| :--- | :--- | :--- |
| **Gate 01 — Red-Team Business** | `@cfo`, `@growth` et `@pm` challengent rentabilité, CAC/LTV, coûts cachés et scénario pessimiste avant d'investir en dev. | [02-business-and-monetization-rigor.md](./agent-team/rules/02-business-and-monetization-rigor.md) |
| **Gate 02 — Maquette-First** | `@ux` + `@frontend` proposent une maquette concrète (complète ou écran par écran) ; **zéro code UI avant validation explicite**. | [01-execution-gates.md](./agent-team/rules/01-execution-gates.md) · [04-ui-strict-prohibitions.md](./agent-team/rules/04-ui-strict-prohibitions.md) |
| **Gate 03 — GO Explicite** | Lire le contexte réel, présenter un plan vérifiable (fichiers, risques, tests) et **attendre un GO explicite** avant la moindre ligne de code. | [01-execution-gates.md](./agent-team/rules/01-execution-gates.md) |
| **Gate 04 — Preuve Fraîche** | Zéro « Terminé » sans exécution fraîche et verte des vérifications (typecheck, lint, tests, build, sécurité). | [03-engineering-and-security-bar.md](./agent-team/rules/03-engineering-and-security-bar.md) |
| **Protocole Intelligence** | Lire le repo d'abord, poser des questions ciblées (avec recommandation), arbitrer/consulter avec options et vérifier sur le web / docs officielles en citant les sources. | [05-intelligence-clarification-and-research.md](./agent-team/rules/05-intelligence-clarification-and-research.md) |

---

## 🧠 Architecture & Les 16 Rôles

<div align="center">
  <img src="./assets/devilgate-squad-map.svg" alt="DevilGate Squad Architecture — 16 Specialized Roles" width="100%" />
</div>

<br/>

### Orchestration & Stratégie Business

| Alias | Rôle | Spécialité | Fiche |
| :--- | :--- | :--- | :--- |
| `@cto` | **CTO & Lead Orchestrator** | Cadrage, découpage, arbitrages tech et gouvernance des portes GO | [00-cto.md](./agent-team/agents/00-cto.md) |
| `@cfo` | **Strategist & CFO** | Red-team rentabilité, unit economics (CAC/LTV), marges, Go/Pivot/Kill | [01-cfo-strategist.md](./agent-team/agents/01-cfo-strategist.md) |
| `@growth` | **Growth & Monetization** | Pricing, paywalls CRO, rétention/anti-churn, boucles virales, GTM | [10-growth.md](./agent-team/agents/10-growth.md) |
| `@data` | **Data Analyst & Scientist** | Funnels, activation/churn, audit SQL/qualité, cohortes, A/B tests & data science | [13-data.md](./agent-team/agents/13-data.md) |
| `@seo` | **SEO, GEO & ASO** | Search Console, Bing AI Performance, SEO technique, `llms.txt`, JSON-LD, ASO | [15-seo-geo.md](./agent-team/agents/15-seo-geo.md) |

### Produit, Design & Interfaces

| Alias | Rôle | Spécialité | Fiche |
| :--- | :--- | :--- | :--- |
| `@pm` | **Head of Product** | Vision → MVP → Roadmap, User Stories, cohérence specs-code | [02-pm.md](./agent-team/agents/02-pm.md) |
| `@ux` | **Product Designer** | Design systems distinctifs, **maquettes avant code**, onboarding, UX | [04-ux-designer.md](./agent-team/agents/04-ux-designer.md) |
| `@frontend` | **Frontend & Mobile** | Web & Mobile (React, Compose Multiplatform…), maquette-first, perf | [06-frontend-mobile.md](./agent-team/agents/06-frontend-mobile.md) |

### Ingénierie, Fintech & Conformité

| Alias | Rôle | Spécialité | Fiche |
| :--- | :--- | :--- | :--- |
| `@architect` | **System Architect** | Architecture globale, DB, contrats API, ADR, scalabilité & FinOps | [03-architect.md](./agent-team/agents/03-architect.md) |
| `@backend` | **Backend & Data** | APIs, SQL/NoSQL, transactions atomiques, paiements/webhooks, workers | [05-backend.md](./agent-team/agents/05-backend.md) |
| `@fintech` | **Fintech & Payments** | Paiements, wallets, rapprochement comptable et intégrité des soldes | [11-fintech.md](./agent-team/agents/11-fintech.md) |
| `@compliance` | **Compliance** | Conformité réglementaire, pays et plateformes (stores, paiements, données) | [12-compliance.md](./agent-team/agents/12-compliance.md) |

### Sécurité, Qualité & Production

| Alias | Rôle | Spécialité | Fiche |
| :--- | :--- | :--- | :--- |
| `@security` | **AppSec & Fraud** | Audit OWASP, RBAC, failles paiement/logique métier, diffs critiques | [07-security.md](./agent-team/agents/07-security.md) |
| `@qa` | **QA & Reliability** | TDD strict, debugging root-cause, tests E2E, vérification par preuves | [08-qa-reliability.md](./agent-team/agents/08-qa-reliability.md) |
| `@reviewer` | **Independent Reviewer** | Revue indépendante, contre-exemples, audit différentiel et preuves | [14-reviewer.md](./agent-team/agents/14-reviewer.md) |
| `@devops` | **DevOps / SRE** | Docker, CI/CD, migrations zero-downtime, observabilité, FinOps cloud | [09-devops-sre.md](./agent-team/agents/09-devops-sre.md) |

---

## ⚡ Installation en 10 secondes

### Option 1 — En une ligne depuis GitHub *(recommandé)*

Depuis la racine de n'importe quel projet :

```bash
curl -fsSL https://raw.githubusercontent.com/sokevinjonas/DevilGate/main/install.sh | bash
```

Ou en précisant un dossier cible :

```bash
curl -fsSL https://raw.githubusercontent.com/sokevinjonas/DevilGate/main/install.sh | bash -s -- /chemin/vers/mon-projet
```

### Option 2 — Depuis un clone local

```bash
git clone https://github.com/sokevinjonas/DevilGate.git
./DevilGate/install.sh /chemin/vers/mon-projet
```

### Mettre à jour DevilGate dans un projet existant

```bash
curl -fsSL https://raw.githubusercontent.com/sokevinjonas/DevilGate/main/install.sh | bash -s -- . --force
```

### Ce que l'installateur ajoute dans ton projet

```text
mon-projet/
├── AGENTS.md                 # Bloc DevilGate ajouté ou mis à jour sans écraser tes notes
├── .agents/
│   ├── skills -> ../agent-team/skills
│   └── skills.json           # Registre local fusionné proprement
└── agent-team/
    ├── team-config.yaml      # Manifeste central (rôles, skills, routes)
    ├── check.py              # Validateur d'intégrité du catalogue
    ├── agents/               # 16 fiches rôles
    ├── rules/                # 6 règles strictes (4 lois d'airain + intelligence + orchestration agentique)
    ├── workflows/            # 4 workflows bout-en-bout
    └── skills/               # 38 skills spécialisés
```

### Option 3 — Plugin Natif Antigravity (`agy`) + Control Panel MCP *(Mode IA Agentique v4.0)*

DevilGate inclut un bundle plugin natif ([plugins/devilgate/](./plugins/devilgate/)) avec **16 vrais subagents exécutables** (`devilgate-cto` … `devilgate-seo`), les **38 skills**, les **6 règles** et un **serveur MCP `devilgate-control`** fournissant un **Control Panel interactif** directement dans le panneau latéral et la barre latérale d'Antigravity :

```bash
# Construire le Control Panel, synchroniser le plugin et l'installer dans ~/.gemini/config/plugins/devilgate
cd mcp-server/ui && npm install && npm run build && cd ../..
python3 scripts/sync_plugin.py --install-local
agy plugin validate plugins/devilgate --strict
```

---

## 🧰 Skills, Workflows & Routes

<details>
<summary><strong>Voir les 38 skills embarqués</strong></summary>

<br/>

- **Discipline d'ingénierie** : `brainstorming`, `writing-plans`, `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `requesting-code-review`, `project-context-discovery`, `agent-team-health-check`
- **Data Analytics & Data Science** : `product-analytics`, `funnel-and-activation-audit`, `sql-and-data-quality-audit`, `experimentation-and-data-science`
- **Design & Frontend / Mobile** : `ui-mockup-first`, `frontend-design`, `web-design-guidelines`, `design-system-audit`, `kotlin-compose-multiplatform`, `composition-patterns` *(React)*, `webapp-testing`
- **Backend & Base de données** : `system-architecture-and-deployment`, `supabase-postgres-best-practices`, `nestjs-graphql`, `wallet-ledger-integrity`
- **Sécurité, Specs & Audit** : `sharp-edges`, `differential-review`, `spec-to-code-compliance`, `spec-consistency-audit`, `entry-point-analyzer` *(contrats blockchain)*
- **Business, Fintech, Growth & SEO/GEO** : `startup-unit-economics-redteam`, `marketplace-unit-economics`, `competition-economics`, `pricing`, `paywalls`, `churn-prevention`, `launch`, `onboarding`, `competitor-profiling`, `seo-geo`

</details>

<details>
<summary><strong>Voir les 4 workflows bout-en-bout</strong></summary>

<br/>

| Workflow | Objectif | Fichier |
| :--- | :--- | :--- |
| `idea-to-launch` | De l'idée initiale au déploiement en production (5 phases) | [idea-to-launch.md](./agent-team/workflows/idea-to-launch.md) |
| `ui-screen-delivery` | Livraison UI Maquette-First (mode complet ou écran par écran) | [ui-screen-delivery.md](./agent-team/workflows/ui-screen-delivery.md) |
| `api-contract-sync` | Synchronisation stricte Backend ↔ Clients Web/Mobile | [api-contract-sync.md](./agent-team/workflows/api-contract-sync.md) |
| `production-release` | Checklist Sécurité, QA, DB/Infra et Lancement avant prod | [production-release.md](./agent-team/workflows/production-release.md) |

</details>

<details>
<summary><strong>Voir les 16 routes rapides (<code>python3 agent-team/check.py &lt;route&gt;</code>)</strong></summary>

<br/>

| Route | Agent principal | Skill associé |
| :--- | :--- | :--- |
| `team` | `@cto` | `agent-team-health-check` |
| `discovery` | `@cto` | `project-context-discovery` |
| `discrepancies` | `@pm` | `spec-consistency-audit` |
| `economics` | `@cfo` | `competition-economics` |
| `margin` | `@cfo` | `marketplace-unit-economics` |
| `reconciliation` | `@fintech` | `wallet-ledger-integrity` |
| `compliance` | `@compliance` | `spec-consistency-audit` |
| `analytics` | `@data` | `product-analytics` |
| `funnel` | `@data` | `funnel-and-activation-audit` |
| `data-quality` | `@data` | `sql-and-data-quality-audit` |
| `experiment` | `@data` | `experimentation-and-data-science` |
| `api` | `@backend` | `nestjs-graphql` |
| `compose` | `@frontend` | `kotlin-compose-multiplatform` |
| `design` | `@ux` | `design-system-audit` |
| `review` | `@reviewer` | `differential-review` |
| `seo` | `@seo` | `seo-geo` |

</details>

### Vérification locale

```bash
# Valider l'intégrité complète du catalogue (Python 3 + PyYAML)
python3 agent-team/check.py

# Résoudre la fiche et le skill d'une route précise
python3 agent-team/check.py seo
```

---

## 💬 Exemples d'invocation

```text
@cto lance la route discovery sur ce dépôt et propose un plan vérifiable avant tout code.
```

```text
@cfo + @growth auditez la rentabilité, les coûts cachés et le pricing de ce projet sans filtre.
```

```text
@ux + @frontend proposez la maquette complète de l'écran d'accueil avant d'écrire la moindre ligne de code.
```

```text
@security + @fintech auditez nos flux de paiement, webhooks et l'intégrité du ledger.
```

```text
@data lance la route funnel sur nos nouveaux inscrits sans action et identifie la marche de chute P0.
```

```text
@seo audite le SEO technique, llms.txt, robots.txt et nos données structurées JSON-LD.
```

```text
@cto + @qa + @devops déroulez la checklist production-release avant la mise en ligne.
```

---

## 🤝 Contribuer & Licence

- Les contributions (nouveaux agents, skills portables, workflows, améliorations de `install.sh` ou `check.py`) sont les bienvenues : consulter [CONTRIBUTING.md](./CONTRIBUTING.md).
- Distribué sous licence **MIT** — voir [LICENSE](./LICENSE).

<br/>

<div align="center">
  <img src="./assets/devilgate-logo.png" alt="DevilGate" width="44" height="44" />
  <br/>
  <sub><strong>DevilGate</strong> — Construit par <a href="https://github.com/sokevinjonas">@sokevinjonas</a> · Zéro code sans GO. Zéro « Terminé » sans preuve.</sub>
</div>
