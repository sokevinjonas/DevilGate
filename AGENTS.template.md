<!-- DEVILGATE:START -->
## Équipe produit & gouvernance — DevilGate (`agent-team/`)

- L’équipe **DevilGate** (`agent-team/`, 16 rôles dont `@cto`, `@cfo`, `@data`, `@ux`, `@security`, `@seo`, 38 skills, `.agents/skills`) est disponible dans ce dépôt.
- Pour toute demande qui relève de l’équipe, lire `agent-team/team-config.yaml`, choisir la route ou l’alias demandé, puis lire uniquement la fiche agent (`agent-team/agents/*.md`) et les `SKILL.md` utiles dans `agent-team/skills/`.
- **Lois d’airain & Protocole d’intelligence DevilGate** :
  1. **Clarifier & vérifier avant de deviner** (`agent-team/rules/05-intelligence-clarification-and-research.md`) : lire le repo d'abord, poser 2 à 5 questions ciblées (avec recommandation) sur tout point ambigu, consulter l'utilisateur avec options sur les choix structurants, et vérifier sur le web / docs officielles (si disponible) en citant les sources au lieu d'inventer.
  2. **Zéro code sans GO explicite** : proposer un plan vérifiable et attendre le GO.
  3. **Maquette validée avant tout code UI** : aucun nouvel écran ou refonte Frontend/Mobile sans validation explicite de la maquette (`@ux` + `@frontend`).
  4. **Critique business sans filtre** : `@cfo` et `@growth` challengent rentabilité, pricing et viabilité.
  5. **Preuves fraîches avant tout « Terminé »** : typecheck, lint, tests et build exécutés et verts.
- Vérification du catalogue : `python3 agent-team/check.py` (ou `python3 agent-team/check.py <route>`).
<!-- DEVILGATE:END -->
