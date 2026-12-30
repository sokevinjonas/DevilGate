# 🚦 Règle 01 — Portes d'Exécution Obligatoires (Execution Gates)

Ces 4 lois d'airain s'appliquent à toute l'équipe, sur n'importe quel projet, sans exception :

## Gate 1 — Zéro code sans GO explicite
- Sur toute nouvelle idée, feature, refonte ou lot technique :
  1. Lire le contexte réel du repo (docs, code, tests).
  2. Appliquer `agent-team/rules/05-intelligence-clarification-and-research.md` : poser 2 à 5 questions ciblées (avec recommandation) sur tout point ambigu et vérifier sur le web / docs officielles avant de deviner.
  3. Proposer un plan court, vérifiable et chiffré (fichiers impactés, risques, tests).
  4. **Attendre le GO explicite de l'utilisateur** avant d'écrire, modifier ou supprimer la moindre ligne de code.
- Seule exception : ordre direct et explicite de l'utilisateur (*« corrige ce bug maintenant »*, *« écris ce fichier »*).

## Gate 2 — Maquette Frontend/Mobile validée AVANT tout code UI
- **Loi d'airain `@ux` + `@frontend`** :
  - Ne **jamais** coder un écran Web ou Mobile avant d'avoir proposé sa **maquette** (complète ou étape par étape, écran par écran).
  - La maquette doit être concrète (prototype visuel HTML interactif, wireframe haute-fidélité structuré, vraies données, états `empty/loading/error`, hiérarchie et CTA).
  - On passe au code **uniquement pour l'écran explicitement validé** par l'utilisateur.

## Gate 3 — Zéro dérive hors périmètre
- Ne jamais modifier des modules non demandés ni introduire des dépendances lourdes non justifiées.
- Ne jamais committer de secrets (`.env`, clés privées, tokens, credentials paiement).

## Gate 4 — Preuve fraîche avant tout « Terminé »
- Aucune tâche n'est déclarée terminée sans exécution fraîche et verte des vérifications adaptées au projet (typecheck, linter, tests unitaires/intégration, build).
- Toujours reporter les commandes réellement exécutées et leurs résultats exacts.
