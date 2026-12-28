---
author: Jean Hugues Noël Robert, baron Mariani
affiliation: Institut Mariani / C.O.R.S.I.C.A.
date: '2026-12-11'
license: CC BY-SA 4.0
language: fr
status: working-paper
visibility: public
lifecycle_state: working
update_policy: UP-DEFAULT-REVIEWED
generated_by: Cogentia Living Book Factory
provenance:
  origin_type: generated
  origin_repository: JeanHuguesRobert/cogentia
  origin_ref: unknown
  origin_date: '2026-12-11'
  derived_from:
    - scripts/lib/living-book-factory/scaffold.js
    - living-book.yml
review:
  status: unreviewed
  reviewed_by: []
title: Corsica2038 — Architecture technique
subtitle: Structure des dossiers, contrats de projection et outillage d'inspection
version: '0.1'
document_role: operational
---

# Corsica2038 — Architecture technique

## 1. Arborescence du projet

```text
projects/2038/
├── README.md                  # Entrée générale du projet
├── living-book.yml            # Manifeste déclaratif living-book/v1
├── corpus.yml                 # Manifeste de corpus
├── architecture.md            # Spécification technique
├── editorial-architecture.md  # Doctrine éditoriale et régimes de preuve
├── guide-profile.yml          # Profil d'inférence Cogentia Guide borné
├── manuscript/                # Manuscrit du Livre
├── magazine/                  # Chroniques, deltas et articles
│   └── federated/             # Items syndiqués depuis d'autres Livres Vivants
├── annexes/                   # Pièces justificatives et preuves
├── editions/                  # Registre des éditions gelées (index.md)
├── projections/               # Contrats de projection de travail
├── deploy/                    # Documentation de déploiement (Operium)
└── site/                      # Projection statique pour le Web
```

## Cartographie organique — clarification du Principal, 24 décembre 2026

Les recherches entreprises dans le cadre des activités ordinaires enrichissent
progressivement la carte documentaire de Corsica2038. Réutiliser l'Observatoire
documentaire existant et les références canoniques : sources datées, observations,
questions ouvertes et scénarios à comparer. Le Livre Vivant mobilise ces
connaissances pour ses projections, sans assimiler une source nouvelle à une
décision programmatique.

La même logique s'applique au jumeau numérique territorial Olé Olé : les
observations pertinentes peuvent alimenter les représentations territoriales
par les voies d'ingestion déjà qualifiées, avec provenance, portée spatiale et
temporelle, visibilité et incertitude. Olé Olé est désormais un démonstrateur
public effectivement raccordé au runtime Fracta2 : son frontend est servi par
Caddy, son API passe par Magistral/Fracta et ses PresenceClaims sont persistés
dans le projet Supabase existant. Ne pas confondre cette réalisation avec une
couverture exhaustive du territoire : les autres sources, projections et
raccordements restent à qualifier séparément.

Le principe général est documenté dans
[COP Memory — Map and Territory](https://github.com/JeanHuguesRobert/inseme/blob/main/research/cop_memory_map_territory.md#organic-cartography--principal-clarification-2026-12-24).
La charge de capitalisation incombe autant que possible aux Agents, dans leurs
mandats effectifs ; les décisions de fond restent distinctes.

## 2. Outillage Living Book Factory

Ce projet est inspecté et validé via l'outil `living-book` :

```bash
# Valider le manifeste
node scripts/living-book.js validate projects/2038/living-book.yml

# Inspecter la conformité doctrinale et technique
node scripts/living-book.js inspect projects/2038/living-book.yml
```
