# 🚫 Règle 04 — Interdits UI Absolus (Design System)

Règle obligatoire sur **toutes les interfaces du projet** (web, back-office/admin, mobile, maquettes et nouveaux écrans) :

## 1. Interdiction des liserés / barres d'accentuation sur les cartes
- **INTERDIT** : `border-left` / `border-inline-start` coloré ou épais sur une carte ou un bloc, `box-shadow: inset <N>px 0 0 ...` simulant une barre latérale, ou pseudo-élément `::before` / `::after` ajoutant une bande colorée sur un côté d'une carte (gauche, haut, droite, bas).
- **À LA PLACE** : utiliser des cartes à **bordure fine uniforme** (`1px solid`), un fond uni propre et, si un statut doit ressortir, un **badge/pill** ou une typographie colorée dédiée.

## 2. Interdiction des dégradés de couleur (Gradients)
- **INTERDIT** : tout dégradé de couleur CSS (`linear-gradient`, `radial-gradient`, `conic-gradient`) ou Compose (`Brush.linearGradient`, `Brush.verticalGradient`, `Brush.horizontalGradient`) sur les fonds de page, sidebars, en-têtes, cartes, boutons ou bannières.
- **À LA PLACE** : utiliser exclusivement des **surfaces unies (couleurs flat)** issues des tokens de la palette officielle du projet.
- **Seule exception** : un voile neutre de contraste (scrim transparent → noir/foncé) posé par-dessus une vraie photographie plein écran pour garantir la lisibilité du texte.
