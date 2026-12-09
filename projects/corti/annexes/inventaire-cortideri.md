---
title: "Inventaire de références Corti d'Eri"
author: unknown
affiliation: "Institut Mariani / C.O.R.S.I.C.A."
ai_assisted_by: ["ChatGPT GPT-6.2"]
date: "2026-12-09"
version: "0.1"
status: working-paper
document_role: source
document_kind: research-note
visibility: public
lifecycle_state: working
language: fr
license: CC BY-SA 4.0
update_policy: UP-DEFAULT-REVIEWED
canonical_url: https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/corti/annexes/inventaire-cortideri.md
provenance:
  origin_type: conversation
  origin_repository: JeanHuguesRobert/barons-Mariani
  origin_ref: "https://github.com/JeanHuguesRobert/barons-Mariani/issues/165"
  origin_date: "2026-12-09"
  derived_from:
    - projects/corti/annexes/audit-cortideri-2026-12-09.md
    - "http://cortideri.fr/"
review:
  status: unreviewed
  reviewed_by: []
---

# Inventaire de références Corti d'Eri

Cet inventaire relie le projet Corti au fonds de mémoire collective d'A Rinascita. Il décrit la collecte du 27 novembre 2025, et non l'intégralité du site à la date actuelle. Les noms de catégories ont été retrouvés dans les menus et titres de pages du site original le 9 décembre 2026. Le site répond en HTTP depuis Fracta2 ; les tentatives HTTPS échouent à cette date.

- [Index JSON Lines](https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/corti/annexes/cortideri-index.jsonl) : 454 références originales, une ligne par article, titre d'origine, identifiant WordPress, catégorie, nombre de références d'images, indicateur historique de synchronisation.
- [Correspondance des catégories et du plan](https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/corti/annexes/cortideri-categories.json) : labels observés et rattachements éditoriaux candidats.
- [Audit de disponibilité](https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/corti/annexes/audit-cortideri-2026-12-09.md).

L'URL originale de chaque article est construite comme `http://cortideri.fr/?p=<post_id>` (égalité avec les 454 URL stockées contrôlée). Le titre n'est pas une affirmation corroborée ; aucune transcription de contenu, image ou donnée privée de connexion n'est publiée dans l'index. Le champ `image_count` compte les références du tableau image_urls, pas des fichiers sauvegardés. La licence des textes originaux du projet n'est pas étendue aux documents tiers référencés.

SHA-256 de l'index : `2fa4e04348fc9e92afa0a4e92a9dda35bbbef169c9d58eb55ca20f8c750015e8`.

## Correspondance avec le plan de Corti

Les numéros de chapitres renvoient à [plan.md](https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/corti/plan.md). Ils indiquent une orientation de recherche, non une affectation vérifiée article par article. Les catégories d'époque sont souvent transversales.

| ID source | Catégorie originale | Notices collectées | Chapitres candidats |
|---:|---|---:|---|
| 4 | [Religion](http://cortideri.fr/?cat=4) | 49 | 4, 15, 19, 22 |
| 8 | [Sport](http://cortideri.fr/?cat=8) | 44 | 19, 22 |
| 13 | [Divers](http://cortideri.fr/?cat=13) | 44 | 17, 20, 22, 23 |
| 2 | [Politique](http://cortideri.fr/?cat=2) | 40 | 8, 9, 12, 13, 19 |
| 10 | [Photos de classes](http://cortideri.fr/?cat=10) | 39 | 15, 18, 22 |
| 3 | [Patrimoine](http://cortideri.fr/?cat=3) | 38 | 3, 5, 6, 14, 23 |
| 70 | [Vie militaire](http://cortideri.fr/?cat=70) | 34 | 12, 13, 16 |
| 5 | [Vie Associative](http://cortideri.fr/?cat=5) | 32 | 15, 19, 22 |
| 12 | [Personnalités](http://cortideri.fr/?cat=12) | 28 | 9, 13, 21 |
| 16 | [Quartiers](http://cortideri.fr/?cat=16) | 24 | 6, 14, 17, 23 |
| 9 | [Université](http://cortideri.fr/?cat=9) | 20 | 10, 18 |
| 11 | [Musique](http://cortideri.fr/?cat=11) | 12 | 19, 22 |
| 35 | [Cours Paoli](http://cortideri.fr/?cat=35) | 10 | 14, 20, 22, 23 |
| 17 | [Origines](http://cortideri.fr/?cat=17) | 6 | 1, 2, 3 |
| 41 | [Panate](http://cortideri.fr/?cat=41) | 4 | 1, 14, 17, 23 |
| 58 | [Place Padoue](http://cortideri.fr/?cat=58) | 4 | 14, 23 |
| 78 | [Vue générale de corté](http://cortideri.fr/?cat=78) | 4 | 6, 14, 17, 23 |
| 30 | [Baliri](http://cortideri.fr/?cat=30) | 3 | 1, 20, 22, 23 |
| 80 | [E scaravaglie](http://cortideri.fr/?cat=80) | 3 | 14, 23 |
| 84 | [Parc hôtel](http://cortideri.fr/?cat=84) | 3 | 14, 16, 23 |
| 23 | [A Riccia](http://cortideri.fr/?cat=23) | 2 | 6, 14, 23 |
| 48 | [Place Paoli](http://cortideri.fr/?cat=48) | 2 | 14, 20, 22 |
| 82 | [A Sculiscia](http://cortideri.fr/?cat=82) | 2 | 14, 23 |
| 83 | [Fontaines des quatre canons](http://cortideri.fr/?cat=83) | 2 | 1, 14, 23 |
| 38 | [Lubiacce](http://cortideri.fr/?cat=38) | 1 | 14, 23 |
| 51 | [Calanche](http://cortideri.fr/?cat=51) | 1 | 14, 23 |
| 53 | [Gare](http://cortideri.fr/?cat=53) | 1 | 14, 20 |
| 79 | [A Loghja](http://cortideri.fr/?cat=79) | 1 | 14, 23 |
| 85 | [Place d’arme](http://cortideri.fr/?cat=85) | 1 | 6, 12, 23 |

Total : 454 notices, 29 catégories.

## Défauts constatés dans l'ancien RAG

Les 20 articles non synchronisés ont des textes de 13 à 50 caractères. Dix-neuf sont strictement identiques à un texte synchronisé ; les vingt le sont après normalisation des espaces et de la casse. Les vingt ont des références d'images différentes et au moins une URL absente des articles synchronisés.

La contrainte UNIQUE sur document_sources.content_hash est confirmée dans la base et dans [le schéma Survey](https://github.com/JeanHuguesRobert/survey/blob/main/supabase/schema.sql). Le [script d'ingestion](https://github.com/JeanHuguesRobert/survey/blob/main/scripts/ingest_cortideri_chunks.js) réutilise la source existante lors d'une collision de hash et renvoie changed=false ; le traitement quitte alors avant de renseigner la synchronisation. Cette implémentation explique la perte d'identité documentaire observée.

Le même script possède une correspondance de catégories incomplète et erronée : ID 3 est Patrimoine et non Histoire ; ID 4 Religion et non Culture ; ID 5 Vie Associative et non Sport. Les anciens champs category_name ne sont donc pas la référence. Les identifiants de catégories, comparés aux labels du site, permettent de rétablir le classement sans réingestion.

L'index de Corti préserve les 454 identités. La réparation de l'ingestion et de la base commune doit préserver les relations existantes : identité documentaire par identifiant de source, déduplication éventuelle du contenu séparée de la provenance. Aucune modification de la base n'a été effectuée.

## Exploitation

L'index sert à repérer des documents à consulter, à alimenter les renvois dans les chapitres et à préparer un atlas. Les dates, lieux, identités et légendes doivent être contrôlés sur les sources. Les 29 catégories collectées ne comprennent pas toutes les catégories visibles aujourd'hui ; une comparaison avec les documents effectivement publiés sera nécessaire avant toute nouvelle collecte.
