# 🔥 DevilGate

**DevilGate** est une équipe portable et modulaire de **16 agents IA spécialisés**, **35 skills**, **4 workflows** et **4 lois d'airain** conçue pour concevoir, challenger, sécuriser, monétiser, référencer (SEO/GEO) et déployer **n'importe quel produit tech de A à Z**.

Conçue pour s'intégrer en quelques secondes dans n'importe quel dépôt (web, mobile, SaaS, fintech, API).

---

## ⚡ Installation rapide dans un nouveau projet

### Option 1 — En une commande (dépôt public)
Depuis la racine de ton nouveau projet :

```bash
curl -fsSL https://raw.githubusercontent.com/sokevinjonas/DevilGate/main/install.sh | bash
```

Ou en ciblant un dossier précis :

```bash
curl -fsSL https://raw.githubusercontent.com/sokevinjonas/DevilGate/main/install.sh | bash -s -- /chemin/vers/mon-projet
```

### Option 2 — Depuis ton clone local (marche en public et en privé)
Si tu gardes DevilGate cloné sur ta machine (par ex. `/home/jonas-dev/Bureau/DevilGate`) :

```bash
/home/jonas-dev/Bureau/DevilGate/install.sh /chemin/vers/mon-projet
```

### Option 3 — Clone SSH rapide (idéal si le dépôt est privé)
```bash
git clone --depth 1 git@github.com:sokevinjonas/DevilGate.git /tmp/DevilGate \
  && /tmp/DevilGate/install.sh . \
  && rm -rf /tmp/DevilGate
```

### Mettre à jour DevilGate dans un projet existant
```bash
./install.sh /chemin/vers/mon-projet --force
```

> L'installateur copie `agent-team/`, crée `.agents/skills.json` + le lien relatif `.agents/skills -> ../agent-team/skills`, ajoute ou met à jour proprement le bloc DevilGate dans `AGENTS.md` (sans écraser tes instructions projet), puis exécute `python3 agent-team/check.py`.

---

## 🚦 Les 4 Lois d'Airain (Iron Gates)

1. **Zéro code sans GO explicite** — Lire le contexte réel, proposer un plan court et vérifiable, puis attendre le GO.
2. **Maquette validée avant tout code UI** — `@ux` et `@frontend` proposent la maquette (complète ou écran par écran) ; aucun code UI avant validation explicite.
3. **Critique business sans complaisance** — `@cfo` et `@growth` challengent activement la rentabilité, le pricing, les coûts cachés et les risques Go / Pivot / Kill.
4. **Zéro « Terminé » sans preuve fraîche** — Typecheck, lint, tests et builds exécutés et verts avant toute validation.

---

## 🧠 Les 16 rôles de DevilGate

| Alias | Rôle | Spécialité |
| :--- | :--- | :--- |
| `@cto` | **CTO & Lead Orchestrator** | Stratégie tech, découpage, arbitrages, gouvernance des portes GO |
| `@cfo` | **Strategist & CFO** | Red-team rentabilité, unit economics (CAC/LTV), marges, coûts cachés |
| `@pm` | **Head of Product** | Vision → MVP → Roadmap, User Stories, critères d'acceptation |
| `@architect` | **System Architect** | Architecture, DB, contrats API, ADR, scalabilité & FinOps |
| `@ux` | **Product Designer** | Design systems distinctifs, maquettes avant code, onboarding, CRO |
| `@backend` | **Backend & Data** | APIs, SQL/NoSQL, transactions atomiques, paiements/webhooks, workers |
| `@frontend` | **Frontend & Mobile** | Web & Mobile (React, Compose Multiplatform…), maquette-first, perf |
| `@security` | **AppSec & Fraud** | Audit OWASP, RBAC, failles paiement/logique métier, diffs critiques |
| `@qa` | **QA & Reliability** | TDD strict, debugging root-cause, tests E2E, vérification par preuves |
| `@devops` | **DevOps / SRE** | Docker, CI/CD, migrations zero-downtime, observabilité, FinOps cloud |
| `@growth` | **Growth & Monetization** | Pricing, paywalls CRO, rétention/anti-churn, lancement GTM |
| `@fintech` | **Fintech & Payments** | Paiements, wallets, rapprochement comptable et intégrité des soldes |
| `@compliance` | **Compliance** | Conformité réglementaire, pays et plateformes (stores, paiements, données) |
| `@data` | **Data & Analytics** | Événements serveur, cohortes, activation, rétention et unit economics |
| `@reviewer` | **Independent Reviewer** | Revue indépendante, contre-exemples, diffs critiques et preuves |
| `@seo` | **SEO, GEO & ASO** | Search Console, Bing AI Performance, SEO technique, `llms.txt`, JSON-LD, ASO |

Voir le détail complet des 35 skills, des 4 workflows et des routes dans [agent-team/README.md](./agent-team/README.md) et [agent-team/team-config.yaml](./agent-team/team-config.yaml).

---

## 🛠️ Vérification & Routage

Depuis la racine d'un projet équipé de DevilGate (avec Python 3 et PyYAML) :

```bash
# Valider l'intégrité complète du catalogue (rôles, skills, liens, routes)
python3 agent-team/check.py

# Résoudre une route précise (ex: discovery, discrepancies, economics, margin, design, review, seo...)
python3 agent-team/check.py seo
```

---

## 💬 Exemples d'invocation

- `« @cto lance discovery sur ce dépôt et propose un plan avant tout code »`
- `« @cfo + @growth auditez la rentabilité et le pricing de ce produit sans filtre »`
- `« @ux + @frontend proposez la maquette de l'écran d'accueil avant de coder »`
- `« @security + @fintech auditez les flux de paiement et le ledger »`
- `« @seo audite le SEO technique, llms.txt et les données structurées JSON-LD »`
- `« @cto + @qa + @devops déroulez la checklist production-release »`
