#!/usr/bin/env python3
"""Generate the native Antigravity plugin bundle (plugins/devilgate/) from agent-team/ and mcp-server/."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import shutil
import stat
import yaml

ROOT = Path(__file__).resolve().parent.parent
TEAM_DIR = ROOT / "agent-team"
MCP_DIR = ROOT / "mcp-server"
DEFAULT_OUT = ROOT / "plugins" / "devilgate"

READ_ONLY_TOOLS = [
    "view_file",
    "grep_search",
    "find_by_name",
    "list_dir",
    "run_command",
    "search_web",
    "send_message",
]

BUILDER_TOOLS = [
    "view_file",
    "write_to_file",
    "replace_file_content",
    "grep_search",
    "find_by_name",
    "list_dir",
    "run_command",
    "search_web",
    "send_message",
]

BUILDER_ROLES = {"ux", "backend", "frontend", "qa", "devops", "cto"}

ROLE_DESCRIPTIONS: dict[str, str] = {
    "cto": "DevilGate CTO & Lead Orchestrator: cadrage du repo, clarification, découpage en plans vérifiables, délégation aux subagents et gouvernance des 4 Portes d'Airain.",
    "cfo": "DevilGate Strategist & CFO: red-team rentabilité sans filtre, unit economics (CAC/LTV), marges, coûts cachés et arbitrages Go/Pivot/Kill.",
    "pm": "DevilGate Head of Product: cadrage vision -> MVP -> roadmap, User Stories, critères d'acceptation et audit de cohérence specs-code.",
    "architect": "DevilGate Principal System Architect: architecture globale, base de données, contrats API, ADR, scalabilité et FinOps.",
    "ux": "DevilGate Staff Product Designer: design systems distinctifs, maquettes validées avant tout code UI, onboarding et optimisation conversion UX.",
    "backend": "DevilGate Staff Backend & Data Engineer: APIs, SQL/NoSQL, transactions atomiques, paiements/webhooks, workers et migrations propres.",
    "frontend": "DevilGate Staff Frontend & Mobile Engineer: Web & Mobile (React, Compose Multiplatform...), implémentation fidèle après validation maquette et perf client.",
    "security": "DevilGate Principal AppSec & Fraud Auditor: audit OWASP, RBAC, failles paiement/logique métier et revue différentielle de sécurité.",
    "qa": "DevilGate Principal QA & Reliability Engineer: TDD strict, debugging root-cause, tests E2E et vérification par preuves fraîches.",
    "devops": "DevilGate Staff DevOps / SRE & FinOps: Docker, CI/CD, migrations zero-downtime, observabilité, sauvegardes et maîtrise des coûts cloud.",
    "growth": "DevilGate Head of Growth & Monetization: pricing, paywalls CRO, rétention/anti-churn, boucles d'acquisition et lancement GTM.",
    "fintech": "DevilGate Fintech & Payments Specialist: paiements, wallets, rapprochement comptable, réservations et intégrité des soldes.",
    "compliance": "DevilGate Product Compliance Auditor: conformité réglementaire, pays, vie privée et politiques stores/plateformes.",
    "data": "DevilGate Principal Data Analyst & Applied Data Scientist: funnels d'activation, audit SQL/qualité ROCCC, cycle de vie des données, cohortes, A/B tests et data science appliquée.",
    "reviewer": "DevilGate Independent Reviewer: revue de code indépendante, recherche de contre-exemples, diffs critiques et contrôle des preuves.",
    "seo": "DevilGate Principal SEO, GEO & ASO Strategist: Search Console, Bing AI Performance, SEO technique/international, llms.txt, JSON-LD et ASO.",
}


def build_agent_markdown(agent_cfg: dict, profile_body: str) -> str:
    agent_id = agent_cfg["id"]
    name = f"devilgate-{agent_id}"
    desc = ROLE_DESCRIPTIONS.get(agent_id, f"DevilGate {agent_cfg['title']} ({agent_cfg['alias']}).")
    tools = BUILDER_TOOLS if agent_id in BUILDER_ROLES else READ_ONLY_TOOLS
    tools_yaml = "\n".join(f"  - {t}" for t in tools)
    skills_list = ", ".join(f"`{s}`" for s in agent_cfg["skills"])

    mcp_footer = (
        "\n\n---\n\n"
        "## Protocole Agentique DevilGate (Antigravity)\n"
        "- Avant toute action majeure, respecte la **Règle 05** (lire le repo d'abord, poser 2 à 5 questions ciblées avec recommandation si ambigu, vérifier sur le web avant de deviner).\n"
        "- Mets à jour ton statut en direct dans le **DevilGate Control Panel** via `devilgate_update_agent` (`researching`, `waiting_go`, `working`, `reviewing`, `blocked`, `done`).\n"
        "- Consigne tes passages de relais structurés via `devilgate_record_handoff` (Faits vérifiés / Hypothèses / Actions suivantes) et tes preuves d'exécution via `devilgate_log_proof`.\n"
        f"- Skills rattachés à ce rôle : {skills_list}.\n"
    )

    frontmatter = (
        "---\n"
        f"name: {name}\n"
        f"description: {json.dumps(desc, ensure_ascii=False)}\n"
        "mainAgent: true\n"
        "subagent: true\n"
        "inheritMcp: true\n"
        "tools:\n"
        f"{tools_yaml}\n"
        "---\n\n"
    )
    return frontmatter + profile_body.strip() + mcp_footer


def build_combined_rules(config: dict) -> str:
    header = [
        "# DevilGate — Règles Globales de l'Équipe Agentique",
        "",
        "Le plugin **DevilGate** fournit 16 vrais agents/subagents (`devilgate-cto`, `devilgate-data`, `devilgate-cfo`, `devilgate-ux`, `devilgate-backend`, `devilgate-frontend`, `devilgate-security`, `devilgate-qa`, `devilgate-devops`, `devilgate-growth`, `devilgate-pm`, `devilgate-architect`, `devilgate-fintech`, `devilgate-compliance`, `devilgate-reviewer`, `devilgate-seo`), 38 skills et le serveur MCP `devilgate-control` avec son **Control Panel** interactif.",
        "",
        "Quand l'utilisateur invoque DevilGate ou un alias (`@cto`, `@data`, `@ux`, `@cfo`, `@security`, etc.) :",
        "1. Lancer ou actualiser la mission via `devilgate_start_mission` / `devilgate_open_panel` si la tâche est multi-étapes.",
        "2. Déléguer aux subagents natifs `devilgate-<id>` correspondants (en parallèle dès que les tâches sont indépendantes).",
        "3. Appliquer strictement les 6 règles ci-dessous.",
        "",
    ]
    parts = ["\n".join(header)]
    for rel_rule in config["rules"]:
        rule_text = (ROOT / rel_rule).read_text(encoding="utf-8").strip()
        parts.append("\n---\n\n" + rule_text)
    return "\n".join(parts) + "\n"


def sync_plugin(out_dir: Path) -> None:
    config = yaml.safe_load((TEAM_DIR / "team-config.yaml").read_text(encoding="utf-8"))
    panel_html = MCP_DIR / "ui" / "dist" / "control-panel.html"
    if not panel_html.is_file():
        raise FileNotFoundError(
            f"{panel_html} introuvable. Lance d'abord 'cd mcp-server/ui && npm run build'."
        )

    if out_dir.exists():
        shutil.rmtree(out_dir)
    (out_dir / "agents").mkdir(parents=True, exist_ok=True)
    (out_dir / "rules").mkdir(parents=True, exist_ok=True)
    (out_dir / "assets").mkdir(parents=True, exist_ok=True)
    (out_dir / "bin").mkdir(parents=True, exist_ok=True)

    # 1. plugin.json (strictly allowed fields only)
    plugin_manifest = {
        "name": "devilgate",
        "displayName": "DevilGate",
        "version": "4.0.0",
        "description": "Agentic AI startup team: 16 native subagents, 38 skills, 4 Iron Gates, web-verified clarification rules, and a live MCP Control Panel.",
        "logo": "assets/devilgate-logo.png",
        "author": {
            "name": "SO Kevin Jonas Gningnabe",
            "url": "https://kgslab.com",
        },
        "homepage": "https://github.com/sokevinjonas/DevilGate",
        "repository": "https://github.com/sokevinjonas/DevilGate",
        "suggestedPrompts": [
            "Ouvre le DevilGate Control Panel et lance une mission d'audit d'activation avec devilgate-data",
            "Lance une mission DevilGate avec devilgate-cto : cadrage du repo, questions de clarification et plan vérifiable avant code",
            "Lance un Red-Team rentabilité et pricing sans filtre avec devilgate-cfo et devilgate-growth",
        ],
    }
    (out_dir / "plugin.json").write_text(
        json.dumps(plugin_manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    # 2. Logo asset
    shutil.copy2(ROOT / "assets" / "devilgate-logo.png", out_dir / "assets" / "devilgate-logo.png")

    # 3. MCP server binary + single-file Control Panel HTML + mcp_config.json
    mcp_dst = out_dir / "bin" / "devilgate-mcp.py"
    shutil.copy2(MCP_DIR / "devilgate_mcp.py", mcp_dst)
    os.chmod(mcp_dst, os.stat(mcp_dst).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    shutil.copy2(panel_html, out_dir / "bin" / "control-panel.html")

    mcp_config = {
        "mcpServers": {
            "devilgate-control": {
                "command": "/usr/bin/python3",
                "args": [
                    "${PLUGIN_ROOT}/bin/devilgate-mcp.py",
                    "--data-dir",
                    "${PLUGIN_DATA}",
                ],
            }
        }
    }
    (out_dir / "mcp_config.json").write_text(
        json.dumps(mcp_config, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    # 4. Skills (copied directly from agent-team/skills/)
    shutil.copytree(TEAM_DIR / "skills", out_dir / "skills")

    # 5. Always-on rules bundle
    (out_dir / "rules" / "AGENTS.md").write_text(build_combined_rules(config), encoding="utf-8")

    # 6. 16 native Antigravity agents/subagents
    for agent_cfg in config["agents"]:
        profile_body = (ROOT / agent_cfg["file"]).read_text(encoding="utf-8")
        agent_md = build_agent_markdown(agent_cfg, profile_body)
        (out_dir / "agents" / f"devilgate-{agent_cfg['id']}.md").write_text(agent_md, encoding="utf-8")

    # 7. Plugin README
    (out_dir / "README.md").write_text(
        "# DevilGate Antigravity Plugin\n\n"
        "Bundle généré automatiquement par `scripts/sync_plugin.py` depuis `agent-team/` et `mcp-server/`.\n\n"
        "- **16 agents/subagents natifs** (`devilgate-cto` … `devilgate-seo`)\n"
        "- **38 skills** en progressive disclosure\n"
        "- **6 règles globales** (`rules/AGENTS.md`)\n"
        "- **Serveur MCP `devilgate-control` + Control Panel interactif** (panneau latéral, barre latérale et inline)\n",
        encoding="utf-8",
    )
    print(f"Plugin DevilGate généré dans {out_dir} ({len(config['agents'])} agents, 38 skills, MCP Control Panel)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Synchronise plugins/devilgate depuis agent-team et mcp-server")
    parser.add_argument("--out", default=str(DEFAULT_OUT), help="Dossier cible du bundle plugin")
    parser.add_argument(
        "--install-local",
        action="store_true",
        help="Copie aussi le plugin validé dans ~/.gemini/config/plugins/devilgate",
    )
    args = parser.parse_args()

    out_dir = Path(args.out).resolve()
    sync_plugin(out_dir)

    if args.install_local:
        local_dir = Path.home() / ".gemini" / "config" / "plugins" / "devilgate"
        if local_dir.exists():
            shutil.rmtree(local_dir)
        shutil.copytree(out_dir, local_dir)
        print(f"Plugin installé localement dans {local_dir}")


if __name__ == "__main__":
    main()
