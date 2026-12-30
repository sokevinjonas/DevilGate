# 🕸️ Règle 06 — Orchestration Agentique, Subagents & Control Panel MCP

Cette règle active le mode **IA Agentique** de DevilGate dans les hôtes qui supportent les subagents et le serveur MCP `devilgate-control` (ex. Google Antigravity / `agy`).

---

## 1. Démarrage & suivi temps réel d'une mission (MCP)
- Sur toute tâche multi-étapes ou faisant intervenir plusieurs rôles DevilGate, appeler `devilgate_start_mission` en début de mission pour créer son état persistant et actualiser le **DevilGate Control Panel**.
- Dès qu'un spécialiste commence, attend une validation, termine ou bloque, mettre à jour son statut via `devilgate_update_agent` (`researching`, `waiting_go`, `working`, `reviewing`, `blocked`, `done`).
- Utiliser `devilgate_open_panel` si l'utilisateur demande à voir le tableau de bord de l'équipe.

## 2. Délégation aux vrais subagents spécialisés
- Quand l'hôte expose les subagents natifs `devilgate-<id>` (`devilgate-cto`, `devilgate-data`, `devilgate-cfo`, `devilgate-ux`, `devilgate-backend`, `devilgate-frontend`, `devilgate-security`, `devilgate-qa`, `devilgate-devops`, `devilgate-seo`, etc.) :
  - **Déléguer réellement** les missions spécialisées au subagent correspondant plutôt que de tout faire dans un seul contexte monolithique.
  - **Paralléliser** les travaux indépendants (ex. `devilgate-data` + `devilgate-ux` en phase d'enquête, ou `devilgate-qa` + `devilgate-security` en phase de validation).
  - Pour une question rapide de 1–2 lectures, éviter de spawner un subagent inutilement.

## 3. Handoffs structurés entre agents
- Avant de passer le relais d'un agent à un autre (ex. `devilgate-data` → `devilgate-ux` → `devilgate-backend`), consigner le passage via `devilgate_record_handoff` en séparant strictement :
  - **Faits vérifiés** (code, requêtes SQL, sources web citées),
  - **Hypothèses** (à confirmer),
  - **Actions suivantes** attendues de l'agent destinataire.

## 4. Synchronisation stricte des 4 Portes d'Airain
- Mettre à jour les portes via `devilgate_update_gate` au fil de la mission :
  - `red_team` (Gate 01) : audit business/viabilité (`devilgate-cfo` / `devilgate-growth` / `devilgate-pm`) ou `skipped` sur correctif purement technique.
  - `mockup` (Gate 02) : `waiting_user` dès qu'une maquette est soumise ; passe à `approved` uniquement après validation explicite de l'utilisateur.
  - `explicit_go` (Gate 03) : `waiting_user` quand le plan vérifiable est soumis ; **aucune modification de code** avant passage à `approved` (via le chat ou le bouton du Control Panel).
  - `verified_ship` (Gate 04) : passe à `approved` uniquement après enregistrement des commandes réellement exécutées et vertes via `devilgate_log_proof`.

## 5. Boucle d'auto-correction bornée (Gate 4)
- Si `devilgate-qa`, `devilgate-security` ou `devilgate-reviewer` rapporte un échec (test rouge, vulnérabilité, régression) :
  1. Enregistrer la preuve en `fail` via `devilgate_log_proof`.
  2. Renvoyer un *handoff* ciblé à l'agent bâtisseur concerné (`devilgate-backend`, `devilgate-frontend`, `devilgate-devops`) pour correction.
  3. Limiter la boucle automatique à **2 tentatives maximum** ; au-delà, passer l'agent en `blocked`, mettre à jour le Control Panel et escalader vers l'utilisateur avec le diagnostic exact.
