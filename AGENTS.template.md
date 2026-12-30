<!-- DEVILGATE:START -->
## Système d'IA Agentique & Gouvernance — DevilGate (`agent-team/`)

- Le système d'**IA Agentique DevilGate** (`agent-team/`, 16 rôles dont `@cto`, `@cfo`, `@data`, `@ux`, `@security`, `@seo`, 38 skills, 6 règles, `.agents/skills`, et plugin/MCP `devilgate-control` si installé) est disponible dans ce dépôt.
- Pour toute demande qui relève de l’équipe, lire `agent-team/team-config.yaml`, choisir la route ou l’alias demandé, déléguer aux subagents natifs `devilgate-<id>` si l'hôte les supporte, et lire uniquement la fiche agent (`agent-team/agents/*.md`) et les `SKILL.md` utiles dans `agent-team/skills/`.
- **Lois d’airain & Protocole d’IA Agentique DevilGate** :
  1. **Clarifier & vérifier avant de deviner** (`agent-team/rules/05-intelligence-clarification-and-research.md`) : lire le repo d'abord, poser 2 à 5 questions ciblées (avec recommandation) sur tout point ambigu, consulter l'utilisateur avec options sur les choix structurants, et vérifier sur le web / docs officielles (si disponible) en citant les sources au lieu d'inventer.
  2. **Orchestration agentique & suivi live** (`agent-team/rules/06-agentic-orchestration.md`) : suivre mission, statuts agents, handoffs structurés et preuves via le serveur MCP `devilgate-control` (Control Panel) lorsqu'il est disponible, avec délégation parallèle aux subagents et boucle de correction bornée (max 2 tentatives).
  3. **Zéro code sans GO explicite** : proposer un plan vérifiable et attendre le GO.
  4. **Maquette validée avant tout code UI** : aucun nouvel écran ou refonte Frontend/Mobile sans validation explicite de la maquette (`@ux` + `@frontend`).
  5. **Critique business sans filtre** : `@cfo` et `@growth` challengent rentabilité, pricing et viabilité.
  6. **Preuves fraîches avant tout « Terminé »** : typecheck, lint, tests et build exécutés et verts.
- Vérification du catalogue : `python3 agent-team/check.py` (ou `python3 agent-team/check.py <route>`).
<!-- DEVILGATE:END -->
