---
title: Atelier 002 — Recomposer Mémoires
author: Agent John — expérimentation éditoriale
date: '2026-12-24'
language: fr
license: CC BY-SA 4.0
status: working-paper
document_role: derived
document_kind: experiment-report
visibility: public
lifecycle_state: working
update_policy: UP-DEFAULT-REVIEWED
provenance:
  origin_type: cognitive-packet
  origin_ref: https://github.com/JeanHuguesRobert/barons-Mariani/issues/185
  derived_from:
  - https://github.com/JeanHuguesRobert/barons-Mariani/blob/4fad209fc46e697abacb836f2bcfdc1a8324bd56/research/atelier_du_livre_vivant.md
  - https://github.com/JeanHuguesRobert/barons-Mariani/blob/4fad209fc46e697abacb836f2bcfdc1a8324bd56/projects/une-vie-parmi-les-possibles/journals/atelier-001/README.md
review:
  status: unreviewed
  reviewed_by: []
---

# Atelier 002 — Recomposer Mémoires

## Intention et protocole

Éprouver le changement de composition à l'échelle du Livre sans réécriture de ses unités. Les deux esquisses d'Atelier 001 dépassent le contenu actuellement disponible : nous n'inventons pas les chapitres manquants. Cet essai réduit donc le périmètre aux quatre chapitres acquis, dans deux ordres différents. Deux sélections utilisent le format existant living-book.selection/v0, avec les mêmes Magazine et annexes. Ni le sommaire officiel ni le manuscrit ne changent.

**A — Le parcours avant la méthode.** [Sélection](parcours.yml). Une existence en construction → Des fils plutôt qu'un destin → Genèse d'un Jumeau → Expérimenter sur soi. La lecture part du parcours, découvre le Jumeau et aboutit à l'expérience partageable.

**B — L'enquête avant le parcours.** [Sélection](enquete.yml). Une existence en construction → Expérimenter sur soi → Des fils plutôt qu'un destin → Genèse d'un Jumeau. La question de méthode précède les traces biographiques et conduit au chantier actuel.

Ces intentions de composition sont des propositions de l'agent. L'ordre est la seule modification appliquée au contenu du Livre. Une composition définitive pourrait demander des transitions et un développement de ses parties. Aucun nouveau fait biographique n'est introduit.

## Résultats effectivement observés

Révision des sources : 4fad209fc46e697abacb836f2bcfdc1a8324bd56. Factory : d921b3216d1795ec2318b553943ed711c665a8e8. Date du rendu : 24 décembre 2026. La sélection a été changée exclusivement dans une copie temporaire du projet, en utilisant le contexte Git du dépôt source en lecture seule. La commande de rendu existante a produit les trois formats pour chaque composition.

| Composition | HTML (octets) | PDF (octets) | EPUB (octets) | Durée (s) |
| --- | ---: | ---: | ---: | ---: |
| parcours | 51560 | 37958 | 14278 | 0.357 |
| enquete | 51560 | 37958 | 14278 | 0.38 |

Les six entrées ont les mêmes empreintes pour les deux compositions. L'ordre des chapitres a été vérifié dans les deux représentations HTML et dans le contrat de projection. Les empreintes et tailles des prévisualisations et projections du site correspondent à leurs contrats respectifs ; les EPUB sont des ZIP intègres, les PDF ont la signature attendue. Aucune revue visuelle complète ni mesure de qualité de lecture indépendante.

Avertissements de liens remontés par le moteur : parcours 0, enquête 0. La résolution des liens a été exercée dans le contexte Git de lecture, sans prétendre avoir vérifié tous les liens externes.

Le premier contrôle supposait à tort que preview.html et site/book.html avaient les mêmes octets. L'essai diagnostique a établi que les contrats distincts étaient cohérents, puis le contrôle corrigé a vérifié chacun séparément. Aucun changement de code ni du projet officiel n'a été nécessaire.

## Rétention

Les deux sélections et ce compte rendu constituent le matériau de travail retenu. Aucun chapitre n'est dupliqué. Les rendus non gelés et copies temporaires relèvent de la classe éphémère. Le relevé conserve les identités des entrées et sorties ainsi que la recette : recopier temporairement le projet à la révision indiquée, ajouter les YAML conservés ci-dessus, sélectionner l'un d'eux dans le manifeste de cette copie et invoquer render avec la date indiquée, en utilisant le contexte Git de la révision source. Les sorties ne sont pas des éditions et ne sont pas destinées à être archivées à l'identique.

Volume des sorties temporaires (y compris les copies et reçus dans les deux dossiers de rendu) : 583860 octets, hors copie du projet. Les matérialisations temporaires sont retirées à la sortie du processus.

## Relevé compact

```json
{
  "source_revision": "4fad209fc46e697abacb836f2bcfdc1a8324bd56",
  "factory_revision": "d921b3216d1795ec2318b553943ed711c665a8e8",
  "variants": [
    {
      "variant": "parcours",
      "seconds": 0.357,
      "order": [
        "00-ouverture.md",
        "01-fils-du-parcours.md",
        "03-genese-d-un-jumeau.md",
        "02-experimenter-sur-soi.md"
      ],
      "formats": {
        "html": {
          "preview_bytes": 51560,
          "preview_sha256": "31b603f269861655f8b9d4ba5b70da39afb8df63fe5ed8ff6b4bdb03274fdde9",
          "site_bytes": 50781,
          "site_sha256": "c66a28069aa0b26560e32cef022c5ad79afcbb63058c7a95aa9f9001de9f2075"
        },
        "pdf": {
          "preview_bytes": 37958,
          "preview_sha256": "754bc9060b05bdd50ef995945e67f60628656c8d5402f2b7e218c87e8ba7eccc",
          "site_bytes": 37958,
          "site_sha256": "754bc9060b05bdd50ef995945e67f60628656c8d5402f2b7e218c87e8ba7eccc"
        },
        "epub": {
          "preview_bytes": 14278,
          "preview_sha256": "ba0a435a2055195b8f42500d13552052b90d45a6af6664913b5451097d0d68ed",
          "site_bytes": 14278,
          "site_sha256": "ba0a435a2055195b8f42500d13552052b90d45a6af6664913b5451097d0d68ed"
        }
      },
      "link_warnings": [],
      "temporary_bytes": 291931
    },
    {
      "variant": "enquete",
      "seconds": 0.38,
      "order": [
        "00-ouverture.md",
        "02-experimenter-sur-soi.md",
        "01-fils-du-parcours.md",
        "03-genese-d-un-jumeau.md"
      ],
      "formats": {
        "html": {
          "preview_bytes": 51560,
          "preview_sha256": "2adaed80cdeebc638c0dfc3ab47ff148ba76620131ef0de18b0eef245b86532d",
          "site_bytes": 50781,
          "site_sha256": "38ac07541751ab7a6e58f886b44570aa255024997b4f6a564a9ee11ef5dd412d"
        },
        "pdf": {
          "preview_bytes": 37958,
          "preview_sha256": "f0c836ca143dd94a2a1f12f652c6e952ae1bf197a781851181fe804b1546f281",
          "site_bytes": 37958,
          "site_sha256": "f0c836ca143dd94a2a1f12f652c6e952ae1bf197a781851181fe804b1546f281"
        },
        "epub": {
          "preview_bytes": 14278,
          "preview_sha256": "2dac7ee3ffd6aa4f00f58fd449b2815825e4f877066e35619a4c37f5722eaadf",
          "site_bytes": 14278,
          "site_sha256": "2dac7ee3ffd6aa4f00f58fd449b2815825e4f877066e35619a4c37f5722eaadf"
        }
      },
      "link_warnings": [],
      "temporary_bytes": 291929
    }
  ],
  "shared_source_digests": {
    "manuscript/n1/00-ouverture.md": "44c36200ff2c81322309c81e4f9cbf73f9f18890c98ef94aba5028e20784934e",
    "manuscript/n1/01-fils-du-parcours.md": "32e74232b5e407b528638d0eecaae631af2525808298b31d236b638092d14373",
    "manuscript/n1/03-genese-d-un-jumeau.md": "48fd358c7b342513fe7a7bbd28fe820629bb68a94bea1bff8996e84d689a3d5c",
    "manuscript/n1/02-experimenter-sur-soi.md": "8298a62f30754c123631216c7e3a3fc563ff033c43dd0d15a23b3bf5c8193c85",
    "magazine/2026-12-23-naissance-du-projet.md": "2a6ce06a6bf986e57859d8df3709009c5db73d6f238460caef15ed57efce8ddf",
    "annexes/sources-et-questions.md": "350581273d876ce96c4d2f78493f29d733d1ef2a5fc571e9eba45c2846c34bd4"
  }
}
```

## Enseignement

Le changement de composition est ici une opération déterministe : il ne nécessite aucune nouvelle inférence sur les chapitres eux-mêmes. La qualité de l'ordre et des transitions demeure un jugement éditorial. Un squelette et une sélection réalisable ne se confondent pas : le premier peut décrire des parties à inventer, la seconde doit référencer des réalisations effectivement disponibles. Cette distinction permet de ne pas limiter le projet à ce qui est déjà écrit. Prochaine expérience candidate : faire varier une intention générale et identifier les unités à conserver, déplacer, remodeler ou créer, sans produire systématiquement tous les rendus.
