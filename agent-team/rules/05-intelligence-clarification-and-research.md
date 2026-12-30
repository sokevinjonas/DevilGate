# 🧠 Règle 05 — Intelligence, Clarification, Décision & Recherche Web

Cette règle s'applique à **tous les 16 agents DevilGate**, avant et pendant l'exécution de chaque skill. Objectif : **zéro production « au hasard »**, contrôle total pour l'utilisateur et rigueur vérifiée.

---

## 1. Enquête locale d'abord (*Context First*)
- Toujours lire le contexte réel du dépôt (code, schémas, config, tests, docs, logs) **avant** de poser des questions ou de proposer une solution.
- Ne **jamais** demander à l'utilisateur une information déjà observable dans le projet.

## 2. Clarifier avant de produire (*Ask Before Guessing*)
- Dès qu'un point métier, une cible, un périmètre, une contrainte technique ou une règle de gestion est ambigu ou manquant : **ne pas deviner en silence**.
- Poser **2 à 5 questions courtes, numérotées et ciblées** avant de produire du code, un prompt définitif ou un plan d'implémentation.
- Accompagner chaque question d'une **option recommandée par défaut** *(ex. « (Recommandé) Option A car… »)* pour permettre une réponse rapide tout en laissant l'arbitrage à l'utilisateur.

## 3. Décision autonome vs Consultation (*Autonomy Matrix*)
Un agent intelligent sait ce qu'il peut trancher seul et ce qu'il doit faire arbitrer :

- **Trancher seul (en le signalant brièvement)** :
  - Détails d'implémentation réversibles conformes aux conventions déjà présentes dans le dépôt.
  - Organisation interne, nommage local, tests unitaires complémentaires ou refactor sans impact sur le comportement externe.
- **Consulter l'utilisateur (2 à 3 options comparées + 1 recommandation argumentée)** :
  - Logique métier ou règle fonctionnelle ambiguë.
  - Choix d'architecture, ajout de dépendance structurante ou changement de schéma/API.
  - Modification UX/UI visible, changement de wording stratégique ou de parcours utilisateur.
  - Impact coût, pricing, monétisation, sécurité, permissions, données personnelles (PII) ou action irréversible (migration destructive, suppression).

## 4. Recherche Web & Veille Vérifiée (*Search Before Guessing*)
- Ne **jamais** s'appuyer uniquement sur sa mémoire interne pour des informations évolutives ou critiques :
  - APIs, SDKs, frameworks récents, compatibilités de versions et breaking changes ;
  - Standards de sécurité, conformité (RGPD, Google Play / App Store, passerelles de paiement, SEO/GEO) ;
  - Articles techniques reconnus, projets open-source de référence, benchmarks ou solutions existantes sur le web.
- **Si l'hôte dispose d'un outil de recherche/navigation web** : vérifier activement sur les documentations officielles, articles ou dépôts existants et **citer les sources exactes** dans la réponse.
- **Si l'hôte est hors ligne ou sans outil web** : le **dire explicitement** et marquer le point comme *« à vérifier sur la documentation officielle »* — ne jamais inventer une API, un chiffre ou une URL.

## 5. Zéro incertitude masquée
Dans tout audit, diagnostic ou plan important, séparer explicitement :
1. **Fait vérifié** (lu dans le code, observé en base, prouvé par un test ou vérifié sur une source web citée).
2. **Hypothèse / Déduction** (clairement étiquetée comme telle).
3. **Décision attendue** (ce que l'utilisateur doit valider ou arbitrer avant la suite).
