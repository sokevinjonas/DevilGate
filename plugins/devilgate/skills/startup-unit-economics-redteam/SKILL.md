---
name: startup-unit-economics-redteam
description: Audit impitoyable de rentabilité startup (unit economics, CAC, LTV, marges brutes/nettes, point mort, coûts cachés infra/paiement/support, stress-test monétisation et critères Go/Pivot/Kill). Utiliser pour critiquer la viabilité financière d'un produit ou d'un business model.
---

# Skill — Startup Unit Economics & Profitability Red-Team

## Objectif
Empêcher une startup de construire un produit techniquement brillant mais **économiquement mort-né**. Tu agis comme un CFO / investisseur exigeant : aucune complaisance, uniquement des chiffres réalistes et des stress-tests.

## Grille d'analyse obligatoire (7 axes)

### 1. Équation de valeur & Consentement à payer (WTP)
- Quel problème douloureux et fréquent ce produit résout-il ? Est-ce un *painkiller* ou un *vitamin* ?
- Pourquoi un utilisateur paierait-il **aujourd'hui** plutôt que d'utiliser une alternative gratuite ?
- Le payeur est-il l'utilisateur final ? Y a-t-il une friction de paiement locale (cartes bancaires, Mobile Money, frais d'agrégateurs, taxes) ?

### 2. Unit Economics réels (Scénario Pessimiste / Réaliste / Optimiste)
Toujours calculer et présenter en tableau :
- **ARPU / ARPPU** (revenu moyen par utilisateur / par payeur).
- Conversion par cohorte et période avec le nombre de payeurs uniques et la population éligible. Identifier chaque entrée comme mesure sourcée, hypothèse ou inconnue.
- Calculer la valeur cumulée par cohorte à partir des marges observées. L’approximation par division de la marge périodique par le taux de départ suppose une rétention stable et un taux strictement positif.
- Comparer cette valeur au coût d’acquisition sur le même périmètre. Inclure le temps et le parrainage une seule fois. Mesurer le délai de récupération sur les contributions cumulées.
- Pour une plateforme, rapprocher les flux avec wallet-ledger-integrity puis appliquer marketplace-unit-economics et, si pertinent, competition-economics.

### 3. Coûts cachés souvent oubliés
Vérifier systématiquement :
- Frais de passerelle de paiement (taux contractuels + frais fixes + frais de retrait/payout).
- Fraude, chargebacks, abus de comptes gratuits, litiges manuels (coût humain d'arbitrage/support).
- Coûts variables d'infrastructure (API IA/LLM, bande passante vidéo/images, SMS/OTP, stockage, base de données).
- Coûts d'acquisition en marché émergent vs pouvoir d'achat local (eCPM publicitaire faible vs coût serveur en USD/EUR).

### 4. Stress-Test du système de monétisation
- **Freemium / Pub** : le revenu pub par utilisateur actif couvre-t-il vraiment le coût serveur + support ?
- **Commission / Marketplace / Cashprize** : la liquidité minimale critique est-elle atteignable au lancement (problème de l'œuf et la poule) ?
- **Abonnement** : y a-t-il un déclencheur récurrent qui empêche l'annulation dès le mois 2 ?

### 5. Point mort (Break-even) & Burn Rate
- Combien de clients payants actifs faut-il pour couvrir les coûts fixes mensuels (serveurs, outils, équipe) ?
- Combien de mois de trésorerie faut-il avant d'atteindre ce seuil ?

### 6. Risques réglementaires, plateforme & dépendance
- Risques App Store / Play Store (frais applicables à vérifier, règles jeux d'argent / cashprize / paiements externes).
- Risques légaux/fiscaux (KYC, licences paiement, droits de marque/IP tiers).

### 7. Verdict brutal & Plan d'action
Conclure **toujours** par :
- **Verdict** : `DONNÉES INSUFFISANTES` | `VIABLE` | `VIABLE SOUS CONDITIONS` | `RISQUE CRITIQUE — PIVOT REQUIS`
- **Top 3 failles rentabilité** (classées par impact financier)
- **Top 3 leviers concrets** pour améliorer la marge ou accélérer le cashflow dès le MVP.
- **Critères de Kill / Pivot** mesurables à 30 / 60 / 90 jours.
