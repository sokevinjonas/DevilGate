# 🎨 Workflow — Livraison UI/Frontend Maquette-First (`ui-screen-delivery`)

Workflow obligatoire pour **`@ux`** et **`@frontend`** avant toute écriture de code d'interface (Web ou Mobile).

## Étape 1 — Choix du mode de maquettage
Demander à l'utilisateur :
- **Mode A (Maquette complète)** : proposer tous les écrans du parcours en une fois avant de coder.
- **Mode B (Étape par étape)** : proposer 1 écran → attendre validation → coder cet écran → passer au suivant.

## Étape 2 — Production de la Maquette (0 ligne de code applicatif)
Pour chaque écran proposé, fournir :
- [ ] **Rendu visuel clair** (prototype HTML interactif / artifact visuel ou wireframe haute-fidélité détaillé).
- [ ] **Structure & Hiérarchie** : header, zones de contenu, CTA principal, actions secondaires, navigation.
- [ ] **Micro-copies & données réalistes** (zéro *Lorem ipsum*).
- [ ] **États complets** : `default`, `loading`, `empty`, `error`, et comportement responsive mobile/desktop.
- [ ] **Contrôle UX** : accessibilité, contrastes, cohérence Design System (`frontend-design`, `web-design-guidelines`).

## Étape 3 — 🚦 Porte de Validation Écran
- [ ] Demander explicitement : *« Valides-tu la maquette de cet écran pour passer au code, ou veux-tu des ajustements ? »*
- [ ] Si retours → corriger la maquette et re-soumettre (ne toujours pas coder).

## Étape 4 — Implémentation de l'écran validé (`@frontend`)
- [ ] Coder **uniquement** l'écran validé, fidèlement à la maquette approuvée.
- [ ] Connecter aux endpoints/DTOs validés (avec gestion propre des états loading/error/empty).
- [ ] Compiler et tester l'écran (`verification-before-completion`).
- [ ] Passer à la maquette de l'écran suivant.
