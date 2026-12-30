<div align="center">

<img src="./assets/devilgate-logo.png" alt="DevilGate Logo" width="112" height="112" />

# DevilGate

**Système d'IA Agentique open-source — 16 subagents natifs, serveur MCP, Control Panel live et 4 Portes d'Airain.**<br/>
*Orchestrer, challenger, analyser, maquetter, sécuriser, référencer et livrer n'importe quel produit tech de A à Z.*

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-E11D48?style=flat-square&labelColor=0B0F17" alt="License MIT" /></a>
  <img src="https://img.shields.io/badge/Version-4.0_Agentic-F8FAFC?style=flat-square&labelColor=0B0F17" alt="Version 4.0 Agentic" />
  <img src="https://img.shields.io/badge/Subagents-16_Natifs-E11D48?style=flat-square&labelColor=0B0F17" alt="16 Native Subagents" />
  <img src="https://img.shields.io/badge/MCP-Control_Panel-10B981?style=flat-square&labelColor=0B0F17" alt="MCP Control Panel" />
  <img src="https://img.shields.io/badge/Skills-38_Modules-1E293B?style=flat-square&labelColor=0B0F17" alt="38 Skills" />
  <img src="https://img.shields.io/badge/Routes-16_Parcours-1E293B?style=flat-square&labelColor=0B0F17" alt="16 Routes" />
</p>

<p>
  <a href="#-control-panel-mcp--orchestration-agentique">Control Panel MCP</a> &nbsp;·&nbsp;
  <a href="#-les-4-portes-dairain--protocole-agentique">Portes d'Airain</a> &nbsp;·&nbsp;
  <a href="#-architecture--les-16-subagents">Les 16 Subagents</a> &nbsp;·&nbsp;
  <a href="#-installation">Installation</a> &nbsp;·&nbsp;
  <a href="#-skills-workflows--routes">Skills &amp; Routes</a> &nbsp;·&nbsp;
  <a href="#-exemples-dinvocation">Exemples</a>
</p>

<br/>

<img src="./assets/devilgate-banner.jpg" alt="DevilGate — Open-Source Agentic AI System Banner" width="100%" />

</div>

---

## Pourquoi DevilGate est une vraie IA Agentique ?

Un simple assistant IA répond à un prompt et code trop vite — sans challenger la rentabilité, sans poser de questions, sans maquette, sans mémoire d'équipe et sans prouver que tout compile.

**DevilGate v4.0** fonctionne comme un **système d'IA Agentique orchestré** (**16 subagents natifs**, **38 skills**, **6 règles strictes**, **4 workflows**, un **serveur MCP `devilgate-control`** à sorties structurées JSON et un **Control Panel interactif** intégré dans Antigravity) :

- **Orchestration multi-agents réelle** — Délégation et exécution en parallèle de **16 vrais subagents** aux outils cloisonnés (lecture seule + recherche web pour `@data`, `@cfo`, `@security`, `@reviewer` ; outils d'édition pour les bâtisseurs).
- **Serveur MCP & mémoire persistante** — Chaque mission, statut d'agent, décision **GO**, passage de relais (*handoff*) et preuve de test est persisté atomiquement en JSON (`devilgate_mcp.py`, zéro dépendance externe).
- **Agents proactifs, pas devins** — Chaque agent lit le repo d'abord, **pose 2 à 5 questions ciblées avec recommandation**, **consulte avec options sur les choix structurants** et **vérifie sur le web / docs officielles** avant d'affirmer ([Règle 05](./agent-team/rules/05-intelligence-clarification-and-research.md)).
- **Boucle d'auto-correction bornée** — En cas d'échec QA/Sécurité, les agents se renvoient un *handoff* ciblé (max 2 tentatives) avant escalade humaine ([Règle 06](./agent-team/rules/06-agentic-orchestration.md)).
- **Double mode** — Plugin natif **Antigravity (`agy`)** avec Control Panel live **et** installation portable multi-IDE (`install.sh` + `check.py`).

---

## 🖥️ Control Panel MCP & Orchestration Agentique

Le serveur MCP `devilgate-control` expose des outils structurés (`devilgate_start_mission`, `devilgate_update_agent`, `devilgate_update_gate`, `devilgate_record_handoff`, `devilgate_log_proof`, `devilgate_open_panel`) et une **MCP App** embarquée qui s'ouvre dans le **panneau latéral**, la **barre latérale gauche** ou **inline** dans le chat Antigravity :

<div align="center">
  <img src="./assets/devilgate-control-panel.png" alt="DevilGate Live MCP Control Panel" width="100%" />
</div>

- Suivi en direct des **4 Portes d'Airain** avec validation **GO / Ajuster** directement depuis le panneau.
- Grille filtrable des **16 subagents** (`Enquête`, `En cours`, `Attente GO`, `Revue`, `Bloqué`, `Terminé`, `Prêt`).
- Onglets **Handoffs structurés** (*Faits vérifiés / Hypothèses / Actions suivantes*), **Preuves Gate 4**, **Décisions** et invocation directe d'un agent dans le chat.

---

## 🚦 Les 4 Portes d'Airain & Protocole Agentique

<div align="center">
  <img src="./assets/devilgate-pipeline.jpg" alt="DevilGate Execution Pipeline — 4 Iron Gates" width="100%" />
</div>

<br/>

| Règle / Porte | Exigence non négociable | Référence |
| :--- | :--- | :--- |
| **Gate 01 — Red-Team Business** | `@cfo`, `@growth` et `@pm` challengent rentabilité, CAC/LTV, coûts cachés et scénario pessimiste avant d'investir en dev. | [02-business-and-monetization-rigor.md](./agent-team/rules/02-business-and-monetization-rigor.md) |
| **Gate 02 — Maquette-First** | `@ux` + `@frontend` proposent une maquette concrète (complète ou écran par écran) ; **zéro code UI avant validation explicite**. | [01-execution-gates.md](./agent-team/rules/01-execution-gates.md) · [04-ui-strict-prohibitions.md](./agent-team/rules/04-ui-strict-prohibitions.md) |
| **Gate 03 — GO Explicite** | Lire le contexte réel, présenter un plan vérifiable (fichiers, risques, tests) et **attendre un GO explicite** avant la moindre ligne de code. | [01-execution-gates.md](./agent-team/rules/01-execution-gates.md) |
| **Gate 04 — Preuve Fraîche** | Zéro « Terminé » sans exécution fraîche et verte des vérifications (typecheck, lint, tests, build, sécurité). | [03-engineering-and-security-bar.md](./agent-team/rules/03-engineering-and-security-bar.md) |
| **Règle 05 — Intelligence & Web** | Lire le repo d'abord, poser 2 à 5 questions ciblées (avec recommandation), consulter avec options et vérifier sur le web / docs officielles en citant les sources. | [05-intelligence-clarification-and-research.md](./agent-team/rules/05-intelligence-clarification-and-research.md) |
| **Règle 06 — IA Agentique MCP** | Déléguer aux subagents natifs (en parallèle si indépendants), tracer statuts, handoffs et preuves dans le Control Panel, et borner l'auto-correction à 2 boucles. | [06-agentic-orchestration.md](./agent-team/rules/06-agentic-orchestration.md) |

---

## 🧠 Architecture & Les 16 Subagents

<div align="center">
  <img src="./assets/devilgate-squad-map.svg" alt="DevilGate Squad Architecture — 16 Specialized Roles" width="100%" />
</div>

<br/>

### Orchestration & Stratégie Business

| Alias | Subagent natif (`agy`) | Spécialité | Fiche |
| :--- | :--- | :--- | :--- |
| `@cto` | `devilgate-cto` | Cadrage, découpage, délégation subagents et gouvernance des portes GO | [00-cto.md](./agent-team/agents/00-cto.md) |
| `@cfo` | `devilgate-cfo` | Red-team rentabilité, unit economics (CAC/LTV), marges, Go/Pivot/Kill | [01-cfo-strategist.md](./agent-team/agents/01-cfo-strategist.md) |
| `@growth` | `devilgate-growth` | Pricing, paywalls CRO, rétention/anti-churn, boucles virales, GTM | [10-growth.md](./agent-team/agents/10-growth.md) |
| `@data` | `devilgate-data` | Funnels, activation/churn, audit SQL/ROCCC, cycle de vie des données, A/B tests & data science | [13-data.md](./agent-team/agents/13-data.md) |
| `@seo` | `devilgate-seo` | Search Console, Bing AI Performance, SEO technique, `llms.txt`, JSON-LD, ASO | [15-seo-geo.md](./agent-team/agents/15-seo-geo.md) |

### Produit, Design & Interfaces

| Alias | Subagent natif (`agy`) | Spécialité | Fiche |
| :--- | :--- | :--- | :--- |
| `@pm` | `devilgate-pm` | Vision → MVP → Roadmap, User Stories, cohérence specs-code | [02-pm.md](./agent-team/agents/02-pm.md) |
| `@ux` | `devilgate-ux` | Design systems distinctifs, **maquettes avant code**, onboarding, UX | [04-ux-designer.md](./agent-team/agents/04-ux-designer.md) |
| `@frontend` | `devilgate-frontend` | Web & Mobile (React, Compose Multiplatform…), maquette-first, perf | [06-frontend-mobile.md](./agent-team/agents/06-frontend-mobile.md) |

### Ingénierie, Fintech & Conformité

| Alias | Subagent natif (`agy`) | Spécialité | Fiche |
| :--- | :--- | :--- | :--- |
| `@architect` | `devilgate-architect` | Architecture globale, DB, contrats API, ADR, scalabilité & FinOps | [03-architect.md](./agent-team/agents/03-architect.md) |
| `@backend` | `devilgate-backend` | APIs, SQL/NoSQL, transactions atomiques, paiements/webhooks, workers | [05-backend.md](./agent-team/agents/05-backend.md) |
| `@fintech` | `devilgate-fintech` | Paiements, wallets, rapprochement comptable et intégrité des soldes | [11-fintech.md](./agent-team/agents/11-fintech.md) |
| `@compliance` | `devilgate-compliance` | Conformité réglementaire, pays et plateformes (stores, paiements, données) | [12-compliance.md](./agent-team/agents/12-compliance.md) |

### Sécurité, Qualité & Production

| Alias | Subagent natif (`agy`) | Spécialité | Fiche |
| :--- | :--- | :--- | :--- |
| `@security` | `devilgate-security` | Audit OWASP, RBAC, failles paiement/logique métier, diffs critiques | [07-security.md](./agent-team/agents/07-security.md) |
| `@qa` | `devilgate-qa` | TDD strict, debugging root-cause, tests E2E, vérification par preuves | [08-qa-reliability.md](./agent-team/agents/08-qa-reliability.md) |
| `@reviewer` | `devilgate-reviewer` | Revue indépendante, contre-exemples, audit différentiel et preuves | [14-reviewer.md](./agent-team/agents/14-reviewer.md) |
| `@devops` | `devilgate-devops` | Docker, CI/CD, migrations zero-downtime, observabilité, FinOps cloud | [09-devops-sre.md](./agent-team/agents/09-devops-sre.md) |

---

## ⚡ Installation

### Mode 1 — Plugin Natif Antigravity (`agy`) + Control Panel MCP *(Recommandé — IA Agentique complète)*

Installe globalement les **16 subagents**, les **38 skills**, les **6 règles** et le **Control Panel MCP** dans `~/.gemini/config/plugins/devilgate` (disponible dans tous tes projets via ton abonnement Antigravity / Gemini Pro, **0 € d'API supplémentaire**) :

```bash
git clone https://github.com/sokevinjonas/DevilGate.git
cd DevilGate
cd mcp-server/ui && npm install && npm run build && cd ../..
python3 scripts/sync_plugin.py --install-local
agy plugin validate plugins/devilgate --strict
```

### Mode 2 — Installation portable dans un dépôt (tous IDE / agents)

Depuis la racine de n'importe quel projet :

```bash
curl -fsSL https://raw.githubusercontent.com/sokevinjonas/DevilGate/main/install.sh | bash
```

Mettre à jour un projet existant :

```bash
curl -fsSL https://raw.githubusercontent.com/sokevinjonas/DevilGate/main/install.sh | bash -s -- . --force
```

### Architecture du dépôt

```text
DevilGate/
├── agent-team/               # Source de vérité unique (16 agents, 38 skills, 6 règles, 4 workflows, check.py)
├── mcp-server/               # Serveur MCP Python (devilgate_mcp.py) + Control Panel MCP App (ui/)
├── plugins/devilgate/        # Bundle plugin natif Antigravity généré (validé par agy plugin validate --strict)
├── scripts/sync_plugin.py    # Synchronise agent-team/ + mcp-server/ vers plugins/devilgate/ et ~/.gemini/config/plugins/
├── install.sh                # Installateur portable multi-IDE
└── assets/                   # Logo, bannière, pipeline, carte SVG et capture du Control Panel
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

### Vérifications locales

```bash
# 1. Valider l'intégrité du catalogue (rôles, skills, liens, routes)
python3 agent-team/check.py

# 2. Tester le serveur MCP et la persistance des missions
python3 -m unittest discover -s mcp-server -p 'test_*.py' -v

# 3. Valider le plugin Antigravity en mode strict
agy plugin validate plugins/devilgate --strict
```

---

## 💬 Exemples d'invocation

```text
Ouvre le DevilGate Control Panel et lance une mission avec devilgate-data pour diagnostiquer pourquoi nos nouveaux inscrits n'activent pas.
```

```text
Lance une mission DevilGate avec devilgate-cto : cartographie le projet, pose-moi tes questions de clarification et propose un plan vérifiable avant tout code.
```

```text
Lance un Red-Team sans filtre avec devilgate-cfo et devilgate-growth sur la rentabilité et le pricing.
```

```text
Avec devilgate-ux et devilgate-frontend, propose la maquette complète de l'écran d'accueil avant la moindre ligne de code.
```

```text
# Ou directement en CLI avec agy :
agy --agent devilgate-data "Fais un audit funnel et qualité de données lecture seule sur nos inscriptions"
```

---

## 🤝 Contribuer & Licence

- Les contributions (nouveaux agents, skills portables, outils MCP, améliorations du Control Panel) sont les bienvenues : consulter [CONTRIBUTING.md](./CONTRIBUTING.md).
- Distribué sous licence **MIT** — voir [LICENSE](./LICENSE).

<br/>

<div align="center">
  <img src="./assets/devilgate-logo.png" alt="DevilGate" width="44" height="44" />
  <br/>
  <sub><strong>DevilGate</strong> — Construit par <a href="https://github.com/sokevinjonas">@sokevinjonas</a> · IA Agentique · Zéro code sans GO · Zéro « Terminé » sans preuve.</sub>
</div>
