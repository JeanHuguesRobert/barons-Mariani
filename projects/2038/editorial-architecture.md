---
author: Jean Hugues Noël Robert, baron Mariani
affiliation: Institut Mariani / C.O.R.S.I.C.A., 1 cours Paoli, F-20250 Corte, Corsica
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
title: Corsica2038 — Architecture éditoriale
subtitle: Publication continue, éditions immuables, asymétrie fond/forme et triptyque éditorial
version: '0.2'
document_role: operational
document_kind: working-note
---

# Corsica2038 — Architecture éditoriale

## 1. Modèle général

```text
Traces primaires / archives / contributions du Réel
  │
  ▼
Qualification critique et intégration au Corpus vivant
  │
  ▼
Intention éditoriale et sélection
  │
  ▼
Projection candidate (Livre / Magazine / Annexes)
  │
  ▼
Contrôles de couverture et revue
  │
  ▼
FREEZE (déclaration datée, commit source scellé, empreintes SHA-256)
  │
  ▼
Édition immuable (HTML, PDF, EPUB, tirage papier singulier)
  │
  ▼
Réponses du Réel / traces ultérieures
  │
  ▼
Retour au Corpus vivant sans réécriture de l'édition gelée
```

Règle absolue :
> **Freeze the edition, never the next projection.**

## 2. Asymétrie éditoriale

> **Le contenu nouveau est contraint par l'histoire du contenu ; la forme nouvelle n'est pas contrainte par l'histoire des formes.**

- **Continuité épistémique du fond** : les corrections sont du contenu de premier ordre. Une erreur découverte n'est jamais effacée furtivement.
- **Liberté esthétique de la forme** : chaque projection peut réinventer sa mise en page, sa typographie et son découpage.

## 3. Triptyque fonctionnel

> **Le corps principal raconte. Le magazine actualise. Les annexes démontrent.**

- **Livre** : récit et synthèse durable.
- **Magazine** : deltas, chroniques et flux fédéré.
- **Annexes** : corpus de preuves, méthodologies, sources.

## 4. Double temporality Janus (Passé / Futur)

Ce Livre Vivant adopte une architecture explicitement janusienne :

```text
PASSÉ
→ Reconstitution historique, archives documentées, causalités prouvées

JANUS (Frontière étanche des régimes de preuve)

FUTUR
→ Scénarios possibilistes, hypothèses, Reality Tests et capacités à ouvrir
```

> **Le passé se prouve par traces et documents ; le futur s'explore par hypothèses falsifiables et épreuves du Réel. Leurs régimes de preuve ne doivent jamais être fusionnés silencieusement.**


## 5. La Méthode face à l'imprévisibilité

Orientation explicite du Principal, 25 décembre 2026 : l'avenir demeure largement imprévisible ; Corsica2038 présente des propositions discutables et votables, et privilégie la Méthode plutôt que la fidélité à un catalogue de solutions. Dans chaque projection, distinguer scénario, proposition et décision effective. Ne pas présenter l'adhésion au projet comme une approbation en bloc. Permettre l'expression d'alternatives, d'amendements, d'objections et de désaccords ; rattacher un éventuel vote à la version précise de la proposition, à son périmètre et aux personnes ou instances habilitées. Distinguer consultation, vote décisionnel, mise en œuvre et effets observés. Ne jamais prétendre qu'un vote est ouvert ou qu'une décision a été prise si cela n'a pas été établi.

Le Livre expose la démarche et les possibilités ; le Magazine rend compte de leur évolution ; les annexes conservent les sources, variantes, objections, épreuves et résultats. Les apprentissages peuvent aussi conduire à améliorer la Méthode elle-même. Réutiliser la Seconde Méthode, la G4D et le pilote contributif existant avant de créer de nouvelles procédures.

## 6. Intelligibilité des ordres de grandeur

Directive éditoriale du Principal, 25 décembre 2026 : accompagner les chiffres significatifs d'une unité que le lecteur peut rapporter à sa propre expérience. Un total territorial se lit aussi par habitant, par foyer, par entreprise, par commune ou par usage, selon sa nature ; une somme annuelle peut être ramenée au mois, un coût de transport au trajet, une énergie à l'usage utile. Conserver les valeurs agrégées pour le contrôle et la comparaison.

Préciser le dénominateur, le périmètre et la période de référence. Distinguer une moyenne de la répartition effective, un habitant d'un bénéficiaire et une hypothèse illustrative d'une mesure. Si les données nécessaires manquent, signaler la lacune au lieu d'inventer une conversion. Ne pas convertir des dates, identifiants, citations ou paramètres techniques déjà intelligibles sans gain de compréhension. Les annexes gardent les calculs, unités originales, sources et incertitudes. Appliquer ce principe au manuscrit, au Magazine, aux annexes destinées à être lues et aux réponses du Guide.

## 7. Frontière de contribution et non-substitution

Le lecteur ou contributeur peut proposer des corrections, objections ou traces via les surfaces dédiées (`site/contribuer.html`).
Ces propositions ne deviennent des modifications du Corpus qu'après qualification et Acte éditorial humain explicite.
