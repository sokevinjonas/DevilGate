---
name: wallet-ledger-integrity
description: Rapprocher les mouvements d’un portefeuille, réservations, remboursements et règlements.
---

# Rapprocher les mouvements d’un portefeuille, réservations, remboursements et règlements

Fixer unité entière, taux et règle d’arrondi. Par opération métier, rapprocher référence externe, identifiant interne, statut, débit et crédit. Pour chaque poche, vérifier solde final = initial + entrées − sorties. Une réservation déplace le disponible vers le bloqué sans modifier le total.

Rejouer sur données de test un événement dupliqué, un échec après réservation, deux demandes concurrentes et une annulation tardive. Exiger une seule conséquence financière par opération. Isoler les écarts de période et les frais. Ne jamais corriger un solde pendant l’audit.
