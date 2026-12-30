# 🔗 Workflow — Synchronisation Contrats API (`api-contract-sync`)

À exécuter dès qu'un endpoint REST, GraphQL ou WebSocket évolue côté backend.

## Checklist
1. **Source de vérité Backend (`@architect` + `@backend`)**
   - Vérifier la signature réelle dans le code serveur (routes, resolvers, inputs, validations, codes d'erreur, permissions).
   - Vérifier la rétrocompatibilité (éviter de casser les clients existants en production).
2. **Alignement Client (`@frontend`)**
   - Mettre à jour les modèles/DTOs, appels API, gestion d'erreurs et fixtures/mocks de test.
3. **Vérification croisée (`@qa`)**
   - Exécuter les tests de sérialisation/contrat et vérifier la compilation Backend + Clients.
