---
name: seo-geo
description: Auditer et optimiser le SEO technique, le GEO (visibilité moteurs IA), le SEO international/local et l’ASO à partir de données Google Search Console et Bing Webmaster Tools réelles.
---

# SEO technique, GEO (moteurs IA) et ASO orientés preuves

Travailler uniquement sur des faits observables : exports Google Search Console et Bing Webmaster Tools (clics, impressions, CTR, positions, **AI Performance**, pages, pays, appareils), analytics produit sans PII, HTML rendu réel (SSR / pré-rendu), `sitemap.xml`, `robots.txt`, `llms.txt` et données structurées JSON-LD. Ne jamais inventer de volume, de note, ni de position.

## 1. Lecture disciplinée de Google Search Console & Bing Webmaster Tools
- Séparer strictement **requêtes de marque** (nom du produit, variantes, fautes de frappe) et **requêtes hors-marque** (découverte produit).
- Isoler les **fuites de CTR** : requêtes en positions 1–8 avec impressions significatives et CTR faible → aligner `<title>`, `meta description`, H1 et intention de recherche.
- Détecter les **cannibalisations et anciens domaines** (`apex` vs `www`, anciennes pages locales, staging ou sous-domaines applicatifs comme `app.<domaine>`) et vérifier les redirections `301`, canoniques et `noindex`.
- Repérer les **signaux IA / conversationnels** dans GSC (questions naturelles, comparatifs) et dans **Bing Webmaster Tools → AI Performance** (citations dans Microsoft Copilot / ChatGPT Search).
- Repérer les **mauvaises intentions** (requêtes hors-cible qui attirent du trafic non qualifié) pour ne pas diluer les pages cœur de métier.

## 2. Socle SEO technique & international
- Une seule URL canonique officielle par page, redirections `301` vérifiées (apex ↔ `www`, barre oblique finale cohérente, anciennes URL supprimées).
- HTML complet rendu côté serveur ou pré-rendu par route avec `<title>` unique (≤ 60 car.), `<meta name="description">` orientée bénéfice (130–155 car.), `<meta name="robots">` unique (`noindex` sur 404 et pages privées), `rel="canonical"` exact, `lang`, `og:*` + `og:locale:alternate` et `hreflang` symétrique (ex. `fr`, `en`, `x-default`).
- En-têtes HTTP de performance (`.htaccess`, Nginx, CDN ou edge config) : `no-cache` sur `.html`, cache long `immutable` sur `.js/.css/.woff2`, cache long sur les images optimisées.
- `sitemap.xml` enrichi des liens multilingues `xhtml:link rel="alternate" hreflang` (si applicable) et dates `<lastmod>` réelles (jamais de fausse date du jour).
- Maillage interne clair entre l’accueil, les pages piliers métier, la démo/essai, les outils gratuits et les guides, sans page orpheline ni lien cassé.

## 3. GEO / AEO (Generative Engine Optimization)
- Maintenir un fichier `llms.txt` clair, factuel (et multilingue si le produit l’est) résumant l’identité du produit, ses cas d’usage réels, son modèle économique, ses fonctionnalités clés, ses marchés cibles, ses ressources et ses liens officiels.
- Maintenir des **entités Schema.org propres et interconnectées** (`Organization` avec `@id` + `sameAs`, `WebSite`, `SoftwareApplication` avec `featureList`/`operatingSystem`/`inLanguage`/`screenshot`, `VideoObject`, `FAQPage`, `WebApplication`, `Article`/`HowTo`, `BreadcrumbList`) sans aucune donnée inventée (pas de faux avis `AggregateRating`).
- Vérifier `robots.txt` pour les bots de recherche classiques et IA (`OAI-SearchBot`, `GPTBot`, `PerplexityBot`, `Claude-SearchBot`, `ClaudeBot`, `Google-Extended`) tout en protégeant les routes privées, internes ou non indexables.
- Après chaque déploiement majeur ou nouveau contenu pilier : soumettre les URLs modifiées dans **Google Search Console** (Inspection d’URL) **et** dans **Bing Webmaster Tools** (URL Submission / IndexNow) pour accélérer l’indexation Google, Bing, Copilot et ChatGPT Search.

## 4. État de référence à documenter pour le projet courant
Avant d’exécuter un plan SEO/GEO, relever et consigner dans les notes du projet :
- **Domaine canonique & hébergement** : URL officielle, nombre de pages indexables, stratégie de redirection `301` et cache HTTP.
- **Google Search Console & Bing Webmaster Tools** : propriétés actives, `sitemap.xml` soumis, URLs prioritaires et état IndexNow / AI Performance.
- **Analytics & conversions** : outil actif (sans PII), domaines suivis et événements clés de conversion.
- **Hors-dépôt / sous-domaines** : apps web, environnements preview/staging ou anciens domaines nécessitant `noindex` ou redirection.

## 5. SEO local, mobile-first & ASO
- Prioriser le mobile : LCP rapide, titres lisibles sans troncature, CTA vers l’inscription, la démo ou le store sans friction.
- Cohérence totale entre le site web, les pages locales/internationales et les fiches Google Play / App Store (mots-clés réels issus de Search Console et Bing).

## 6. Livrable attendu
1. Diagnostic chiffré (marque vs hors-marque, fuites de CTR, anomalies d’indexation, signaux Bing AI Performance & GEO).
2. Plan priorisé P0 / P1 / P2 avec fichiers exacts, métrique de succès mesurable dans GSC / Bing / analytics et risque éventuel.
3. Attendre un **GO explicite** avant toute modification de code, puis vérifier par build + rendu/pré-rendu + tests E2E + contrôle live des en-têtes.
