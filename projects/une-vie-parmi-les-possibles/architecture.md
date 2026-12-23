---
author: Agent John — proposition éditoriale
affiliation: Institut Mariani / C.O.R.S.I.C.A.
date: '2026-12-23'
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
  origin_date: '2026-12-23'
  derived_from:
    - scripts/lib/living-book-factory/scaffold.js
    - living-book.yml
review:
  status: unreviewed
  reviewed_by: []
title: Une vie parmi les Possibles — Architecture technique
subtitle: Structure des dossiers, contrats de projection et outillage d'inspection
version: '0.1'
document_role: operational
---

# Une vie parmi les Possibles — Architecture technique

## 1. Arborescence du projet

```text
projects/une-vie-parmi-les-possibles/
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

## 2. Outillage Living Book Factory

Ce projet est inspecté et validé via l'outil `living-book` :

```bash
# Valider le manifeste
node scripts/living-book.js validate projects/une-vie-parmi-les-possibles/living-book.yml

# Inspecter la conformité doctrinale et technique
node scripts/living-book.js inspect projects/une-vie-parmi-les-possibles/living-book.yml
```
