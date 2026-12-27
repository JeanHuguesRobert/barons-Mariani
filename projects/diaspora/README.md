---
title: "DIASPORA"
author: "Jean Hugues Noël Robert"
affiliation: "Institut Mariani / C.O.R.S.I.C.A., 1 cours Paoli, F-20250 Corte, Corsica"
date: "2026-09-30"
last_modified_at: "2026-12-27"
canonical_url: https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/diaspora/README.md
status: "working-paper"
language: "fr"
license: "CC BY-SA 4.0"
document_role: "index"
document_kind: "project-index"
visibility: "public"
lifecycle_state: "working"
update_policy: UP-DEFAULT-REVIEWED
ai_assisted_by:
  - "Grok 4.7 (xAI), cold handler of GitHub issue 96"
provenance:
  origin_type: repository
  origin_method: issue-continuation
  origin_repository: "JeanHuguesRobert/barons-Mariani"
  origin_ref: "https://github.com/JeanHuguesRobert/barons-Mariani/issues/96"
  origin_date: "2026-09-30"
  derived_from: []
review:
  status: unreviewed
  reviewed_by: []
---

# DIASPORA

[Notre Corpus vivant](https://corpus.fractavolta.com/) · [Guide pour les agents IA](https://corpus.fractavolta.com/llms.txt)

**Accéder au Livre Vivant :** [Diaspora — site public](https://diaspora.acorsica.org/).


DIASPORA est une initiative de C.O.R.S.I.C.A. dont la phrase directrice est : **mobiliser les Corses du monde entier.** Le 27 décembre 2026, le Principal étend cette intention par une mission complémentaire : **faire rayonner les savoir-faire locaux**. Annuaire et Rayonnement partagent les mêmes campagnes, missions volontaires et Bouteilles à la Mer. [Participer](web/campaigns.html) · [Liaisons des campagnes](data/campaigns.json) · [Dossier Rayonnement](annexes/rayonnement.md).


Comme les autres Livres Vivants du Corpus, DIASPORA peut être lu avec une grammaire commune :

~~~text
Empêcher
→ Explorer
→ Rendre Capable

Révélateur ↔ Stabilisateur
~~~

Dans DIASPORA, l'annuaire et le graphe jouent d'abord un rôle de **Révélateur** des capacités dispersées ; leur valeur durable dépend ensuite de **Stabilisateurs** de provenance, consentement, correction, actualisation et reprise. Voir [architecture éditoriale](editorial-architecture.md) et [Livre Vivant](../../research/livre_vivant.md).

Le projet est à la fois un livre vivant et un annuaire de capacités. Il passe de « qui est où ? » à « qui peut aider qui à faire quoi ? ». Il ne prétend pas être la première tentative. Corsica Diaspora, depuis 2004, et d'autres réseaux publics, dont communiti, existent déjà.

La projection publique de travail est servie à `https://diaspora.acorsica.org/`. Elle n'est pas une édition gelée.

Entrées :

- livre : [`web/book.html`](web/book.html), [`manuscript/00-ouverture.md`](manuscript/00-ouverture.md) et [`manuscript/01-la-corse-furtive.md`](manuscript/01-la-corse-furtive.md)
- annuaire : [`web/directory.html`](web/directory.html)
- jeu de données : [`data/seed.json`](data/seed.json)
- chantier « Corse furtive » : [`annexes/corse-furtive/README.md`](annexes/corse-furtive/README.md) et [`magazine/2026-10-02-corse-furtive.md`](magazine/2026-10-02-corse-furtive.md)
- journal du Reality Test : [`journals/reality-test-2026-09-30.md`](journals/reality-test-2026-09-30.md)
- issue : <https://github.com/JeanHuguesRobert/barons-Mariani/issues/96>

## Convergence avec l'annuaire des Subjects — orientation du 10 décembre 2026

Le Principal souhaite prolonger la généalogie documentaire et les rapprochements
avec les sources publiques sur Internet par un enrichissement de DIASPORA.
L'annuaire des capacités doit réutiliser progressivement l'annuaire situé des
Subjects et Provisional Twins d'Inseme, plutôt que devenir un second registre
de personnes. Voir [architecture générique, §4.2 à §4.4](https://github.com/JeanHuguesRobert/inseme/blob/main/docs/provisional-twins-multi-instance.md)
et [Inseme #30](https://github.com/JeanHuguesRobert/inseme/issues/30).

Le cas historique Gaffory (Barons-Mariani #122 et #64) sert de premier
Dogfooding : généalogie sourcée, variantes nominatives, alliances, migrations
et références externes (Wikidata, archives, GEDCOM). DIASPORA étend ensuite
cette capacité aux trajectoires familiales et institutionnelles à travers le
monde. Une affiliation corse documentée, une présence géographique, une
compétence et une disponibilité volontaire pour coopérer restent des faits
distincts. Ni le patronyme, ni une filiation, ni une localisation ne prouvent
une appartenance, une compétence ou un consentement à être sollicité.

L'annuaire public existant est une projection métier : conserver ses URLs
et identifiants locaux, relier les personnes et collectifs aux Subjects
lorsqu'une correspondance est établie, et conserver les offres, besoins,
lieux et projets comme objets du graphe de capacités, non comme personnes.
Les assertions historiques et contemporaines gardent leur provenance,
leur visibilité et leur qualification ; l'identité du référent ne fusionne
pas les différentes représentations situées. Les actes d'enrichissement et
les ressources effectivement mobilisées relèvent de COP, sans double
enregistrement comptable entre les Livres Vivants.

**Invariant fractal précisé par le Principal : la personne est le territoire,
ses représentations sont des cartes multiples.** DIASPORA est une projection
située et fédérable, non l'annuaire central des Corses du monde. Des familles,
associations, chercheurs et Twins indépendants peuvent conserver et enrichir
leurs propres annuaires, rapprocher leurs références et échanger des assertions
sourcées sans fusion obligatoire de leurs cartes. Une synthèse commune reste
une carte supplémentaire, révisable, et ne remplace pas ses sources. Le partage
du protocole COP et, éventuellement, d'un hébergement Supabase ne transfère
ni la souveraineté documentaire ni les mandats. Voir
[Fractal plurality of maps](https://github.com/JeanHuguesRobert/inseme/blob/main/docs/provisional-twins-multi-instance.md#12-fractal-plurality-of-maps--principal-decision-2026-12-10).

Le seed de phase 1 contient désormais une première entité de type person, Liza Terrazzoni,
comme **fiche documentaire publique sourcée** et non comme inscription relationnelle.
La résolution d'identité inter-sources et la mise en relation volontaire restent distinctes.
La fiche ne contient aucun contact privé et sépare explicitement personne, œuvres,
compétences documentées et liens corses.
Le prochain raccordement Supabase ne devra pas transformer cette présence documentaire
en invitation ou en consentement à coopérer.

## Build and test

From `projects/diaspora`, with Node, and without installing packages:

```text
node scripts/validate-seed.js
node scripts/serve.js
```

The server prefers `http://127.0.0.1:8765/`. If that port is already taken and `PORT` is unset, it tries the next ports and prints the URL that actually opened. Set `PORT` to require one port. `/` redirects to `/web/index.html`. Opening the HTML files directly will not load the seed. The checks cover the seed invariants, search, the separation between a place of presence and a Corsican link, and the rule that holding a need does not make an entity a helper.

`npm test` runs the same check when npm is available. No dependency is required.

## Scope of this slice

Included: schema, sourced seed, static directory, map-ready locations, explainable matching, local contribution packets, living-book entry, benchmark skeleton, reality-test journal.

The static tree is published at `https://diaspora.acorsica.org`. See `deploy/README.md` for the release pointer. Still not included: accounts, a graph database, AI enrichment, a frozen edition, and any claim that the two-hour benchmark produced worldwide coverage.

## Croisement avec Capable — itinéraires et Empire Corse

Le chantier [Empire Corse — hypothèse historiographique et itinéraires de la Marche du Soleil](../capable/campaign/empire-corse-itineraires-napoleoniens.md) interroge les capacités corses historiquement distribuées et leurs représentations. Il réutilise les principes de provenance et de correction de DIASPORA. Les circulations volontaires d'exemplaires uniques de *Capable* peuvent produire de nouvelles contributions qualifiables, sans jamais déduire une appartenance ou une préférence politique d'un nom, d'un lieu de naissance ou d'une ascendance.


## Projet #1755 — mise en relation de capacités archivistiques

L'enquête sur la cote **1 J 7/1** (Constitution corse, novembre 1755, référence patrimoniale publiée, non encore confirmée directement par les Archives) fournit un Reality Case d'annuaire des capacités : repérer les détenteurs de fonds, conservateurs, éditeurs et chercheurs, sans présumer de leurs engagements. [Enquête et sources](../../research/autonomia/1755-manuscrit-1j7-1-enquete.md).
