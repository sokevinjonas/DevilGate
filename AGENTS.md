# DevilGate — Instructions du dépôt

Ce dépôt héberge **DevilGate**, un système d'**IA Agentique** portable et natif Antigravity (**16 vrais agents/subagents**, **38 skills**, **6 règles**, **serveur MCP `devilgate-control`** et **Control Panel interactif**) prêt à être utilisé sur n'importe quel projet tech.

## Structure

- `agent-team/team-config.yaml` : manifeste central (rôles, skills, règles, workflows, routes).
- `agent-team/agents/` : fiches des 16 rôles (`00-cto.md` à `15-seo-geo.md`).
- `agent-team/skills/` : 38 skills modulaires (`<skill>/SKILL.md`).
- `agent-team/rules/` : les 6 règles strictes (portes d'exécution, rigueur business, ingénierie/sécurité, interdits UI, protocole d'intelligence/clarification/recherche web, orchestration agentique MCP/subagents).
- `agent-team/workflows/` : 4 workflows clés (`idea-to-launch`, `ui-screen-delivery`, `api-contract-sync`, `production-release`).
- `mcp-server/` : serveur MCP Python (`devilgate_mcp.py`, zéro dépendance externe) + Control Panel interactif (`mcp-server/ui/`).
- `plugins/devilgate/` & `scripts/sync_plugin.py` : bundle plugin natif Antigravity généré depuis `agent-team/` et `mcp-server/` (validé par `agy plugin validate plugins/devilgate --strict`).
- `.agents/` : registre `skills.json` et lien symbolique relatif `skills -> ../agent-team/skills`.
- `install.sh` & `AGENTS.template.md` : installation/mise à jour rapide de DevilGate dans n'importe quel projet.

## Vérification obligatoire avant commit

Avant toute modification des agents, skills, règles, workflows ou routes :

```bash
python3 agent-team/check.py
```

Le script vérifie l'intégrité du registre `.agents/skills.json`, du lien `.agents/skills`, des liens Markdown relatifs, de la correspondance exacte entre `team-config.yaml` et chaque fiche agent, et de toutes les routes déclarées.

## Garde-fous de portabilité

- Ne jamais committer de données spécifiques à un seul produit (domaine, clés, IDs analytics, noms de projets clients) dans `agent-team/`.
- Préserver le lien symbolique relatif `.agents/skills -> ../agent-team/skills`.
