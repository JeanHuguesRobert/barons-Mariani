---
title: "Corti d'Eri — état des données collectées en novembre 2025"
author: unknown
affiliation: "Institut Mariani / C.O.R.S.I.C.A."
ai_assisted_by: ["ChatGPT GPT-6.2"]
date: "2026-12-09"
version: "0.1"
status: working-paper
document_role: source
document_kind: audit
visibility: public
lifecycle_state: working
language: fr
license: CC BY-SA 4.0
update_policy: UP-DEFAULT-REVIEWED
canonical_url: https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/corti/annexes/audit-cortideri-2026-12-09.md
provenance:
  origin_type: conversation
  origin_repository: JeanHuguesRobert/barons-Mariani
  origin_ref: "https://github.com/JeanHuguesRobert/barons-Mariani/issues/165"
  origin_date: "2026-12-09"
  derived_from:
    - "https://github.com/JeanHuguesRobert/survey/blob/main/docs/RAG_ARCHITECTURE.md"
    - "https://github.com/JeanHuguesRobert/survey/blob/main/scripts/ingest_cortideri_chunks.js"
    - "Supabase Kudocracy, requêtes SELECT du 2026-12-09"
review:
  status: unreviewed
  reviewed_by: []
---

# Audit de disponibilité des données Corti d'Eri

Observation directe, en lecture seule, du projet Supabase Kudocracy le 9 décembre 2026. Aucune modification de la base ni acquisition de documents n'a été effectuée.

| Mesure | Résultat |
|---|---:|
| Lignes de cortideri_items | 454 |
| Lignes avec contenu textuel non vide | 454 |
| Lignes avec synced_at renseigné | 434 |
| Sources documentaires dont external_id commence par cortideri: | 434 |
| Fragments knowledge_chunks reliés à ces sources | 456 |
| Sources distinctes portant au moins un fragment | 434 |
| URL d'images distinctes dans image_urls | 2 859 |
| Catégories représentées | 29 |

Les dates de collecte observées vont du 27 novembre 2025 à 15:07:52 UTC au même jour à 16:12:50 UTC. Vingt articles n'ont pas de marqueur de synchronisation. Les URL d'images ne démontrent ni la conservation des octets des images ni leur accessibilité actuelle.

La recherche lexicale dans title et content_text, insensible à la casse, sur les graphies Suberbielle et Superbielle, ne retourne aucun article. Cela ne permet pas de conclure à l'absence de mentions dans d'autres documents, légendes, variantes orthographiques ou images.

## Reproductibilité

Les identifiants de connexion ne sont pas nécessaires à cette note. Sur la base autorisée, vérifier les agrégats suivants :

```sql
SELECT count(*) AS articles,
       count(*) FILTER (WHERE synced_at IS NOT NULL) AS synchronises,
       count(*) FILTER (WHERE content_text IS NOT NULL AND length(trim(content_text)) > 0) AS avec_texte,
       min(scraped_at) AS premiere_collecte,
       max(scraped_at) AS derniere_collecte
FROM public.cortideri_items;

SELECT count(*) AS sources
FROM public.document_sources
WHERE external_id LIKE 'cortideri:%';

SELECT count(*) AS fragments, count(DISTINCT c.source_id) AS sources
FROM public.knowledge_chunks c
JOIN public.document_sources d ON d.id = c.source_id
WHERE d.external_id LIKE 'cortideri:%';

SELECT count(DISTINCT u) AS url_images
FROM public.cortideri_items i CROSS JOIN LATERAL unnest(i.image_urls) AS u;
```

## Suite proposée

1. Préserver les identifiants d'origine, liens, dates de collecte et provenance de chaque document ; établir un inventaire de métadonnées et comparer à la source actuelle.
2. Examiner les vingt articles non synchronisés sans lancer d'ingestion ni d'embeddings avant d'en avoir établi la cause.
3. Relier les documents utiles au plan de Corti, avec localisation et date quand elles sont attestées. Ne pas traiter les fragments RAG comme une autorité historique indépendante.
4. Préparer un accès documentaire borné pour le Guide, en réutilisant les capacités communes et en respectant les conditions de réutilisation des contenus tiers. Ne pas publier de copie massive.
5. Explorer la coopération avec les responsables de Corti d'Eri, en conservant la distinction entre projet source et Livre Vivant Corti.
