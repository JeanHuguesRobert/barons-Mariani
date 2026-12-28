---
title: "Talkinon — comparaison du relief et des bassins de visibilité"
author: "Institut Mariani / C.O.R.S.I.C.A."
affiliation: "Institut Mariani / C.O.R.S.I.C.A."
date: "2026-12-28"
last_modified_at: "2026-12-28"
version: "0.1"
status: working-paper
document_role: source
document_kind: research-note
visibility: public
lifecycle_state: working
language: fr
license: CC BY-SA 4.0
update_policy: UP-DEFAULT-REVIEWED
canonical_url: https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/corti/research/talkinon-relief.md
provenance:
  origin_type: conversation
  origin_repository: JeanHuguesRobert/barons-Mariani
  origin_ref: "https://github.com/JeanHuguesRobert/barons-Mariani/issues/187"
  origin_date: "2026-12-28"
  derived_from:
    - projects/corti/research/talkinon-geohistory.md
    - https://data.geopf.fr/altimetrie/resources/ign_rge_alti_wld
    - https://www.geonames.org/12024629/monte-cecu.html
review:
  status: unreviewed
  reviewed_by: []
---

# Talkinon : ce que le relief permet de voir

Première expérience topographique du paquet [#187](https://github.com/JeanHuguesRobert/barons-Mariani/issues/187). Jean Hugues Noël Robert a proposé deux points d'enquête successifs au nord-est de Minesteggio. Les agents ont recherché les données altimétriques, calculé les résultats et rédigé cette note. L'expérience teste la visibilité actuelle théorique au sol nu ; elle ne constitue pas une identification archéologique.

## Positions comparées

| Code | Repère | Latitude | Longitude | Altitude IGN (m) |
|---|---|---:|---:|---:|
| A | Premier point candidat | 42.324110 | 9.153963 | 653,17 |
| B | Point 38, proposition révisée | 42.323699 | 9.155066 | 612,89 |
| C | Monte Cecu, repère GeoNames | 42.33138 | 9.15849 | 731,22 |
| D | Monte Cecu, repère BD TOPO | 42.32990274 | 9.15815869 | 750,99 |
| E | Maximum local échantillonné à 5 m | 42.3298577739 | 9.1584019867 | 754,47 |

Le repère GeoNames n'est pas le sommet exact. Une requête WFS BD TOPO V3 sur detail_orographique a renvoyé le sommet nommé Monte Cecu (clé PAIOROGR0000000109749101, précision planimétrique déclarée 30 m), et la crête nommée Serra d'Avena (PAIOROGR0000000109749100, 42.3261603, 9.154307). Une grille de 25 × 25 points au pas de 5 m centrée sur D donne le maximum E. Ce dernier concorde avec l'altitude de 754 m publiée par l'[Agence du tourisme de la Corse](https://www.visit-corsica.com/fr/Carnet-de-voyage/CCM-AIRLINES-VOYAGES2). Ce maximum est celui de l'échantillon, non une nouvelle position géodésique certifiée du sommet.

## Lignes de vue

40 profils vers huit points de l'atlas, échantillonnés tous les 5 m au maximum par POST explicite vers l'[API altimétrique IGN](https://data.geopf.fr/altimetrie/api/index.html), ressource ign_rge_alti_wld. Les coordonnées et l'ordre des réponses ont été contrôlés. L'endpoint elevationLine avait fourni un doublon de fin de profil : l'expérience finale utilise les coordonnées calculées explicitement et elevation.json. Hauteurs de l'observateur et de la cible : 1,70 m au-dessus du terrain. Distance sphérique (R = 6 371 km) ; courbure terrestre prise en compte, réfraction non modélisée.

| Cible | A | B | C | D | E |
|---|---|---|---|---|---|
| Citadelle | oui | non | non | oui | oui |
| Annonciation | oui | non | non | oui | oui |
| Place Paoli | oui | non | non | oui | oui |
| Gare | non | non | non | limite −0,06 m | oui |
| U Casinu | oui | non | non | non | limite +0,05 m |
| Santa Mariona | limite +0,10 m | oui | non | non | limite +0,47 m |
| San Giovanni | oui | non | non | limite −0,44 m | oui |
| Maison de Minesteggio | non | non | non | non | non |

Les résultats proches de zéro sont sensibles aux erreurs et à la résolution du MNT. Pour B, la crête rencontrée à 134,7 m sur le profil vers la citadelle atteint 642,81 m ; le terrain dépasse la droite de visée de 36,87 m. Pour A, la marge minimale échantillonnée est positive (2,61 m). B conserve une ligne de vue vers Santa Mariona. La position de C explique pourquoi un calcul au seul repère GeoNames ferait conclure à tort que le Monte Cecu est masqué vers la ville.

## Bassins de visibilité, première approximation

Grille commune de 81 × 105 points, pas 50 m, 4 km d'est en ouest et 5,2 km du sud au nord, origine locale B. Interpolation bilinéaire des altitudes échantillonnées ; contrôle des rayons tous les 25 m au plus, altitude exacte des observateurs ; cible 1,70 m. On compte les points visibles, et non une superficie cadastrale. Le secteur de comparaison urbain est le rectangle WGS84 42.302–42.313 N, 9.145–9.160 E (625 points). Il ne représente pas les limites de la ville ni la population visible.

| Position | Grille entière, h=1,70 m | Secteur urbain, h=1,70 m | Secteur urbain, h=10 m |
|---|---:|---:|---:|
| A | 4712/8505 | 330/625 (52,8 %) | 428/625 (68,5 %) |
| B | 1394/8505 | 0/625 (0 %) | 0/625 (0 %) |
| C | 676/8505 | 0/625 (0 %) | 0/625 (0 %) |
| D | 5064/8505 | 366/625 (58,6 %) | 416/625 (66,6 %) |
| E | 5852/8505 | 411/625 (65,8 %) | 437/625 (69,9 %) |

[Carte comparative des quatre positions A, B, D et E (SVG)](https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/corti/research/relief/visibilite.svg).

Les profils fins et la grille exploratoire répondent à deux questions différentes. L'échantillonnage à 50 m peut manquer des obstacles de petite dimension ; l'interpolation à proximité des points élevés peut créer des erreurs de visibilité. Aucun bâtiment ni arbre n'est modélisé. Le relief actuel ne reconstitue pas automatiquement celui de l'Antiquité. La comparaison ne mesure ni la totalité du corridor Tavignano–Golo ni un réseau de signalisation historique.

## Reproduction et suite

[Échantillons numériques IGN et paramètres](https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/corti/research/relief/samples.json) et [programme de reproduction hors ligne](https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/corti/research/relief/analyze.py). Le programme restitue les comptes et les masques de visibilité sans nouvel appel au service IGN, et régénère le SVG. Le jeu compact conserve les valeurs effectivement reçues, les coordonnées, le pas et les conditions du calcul ; données IGN sous Licence Ouverte. L'API ne fournit pas une précision altimétrique uniforme pour tous les points.

La [fiche 38](https://corti.acorsica.org/ressources/atlas.html#atlas-corti-place-talkinon-tour-guet-candidate) est conservée à son emplacement. A paraît plus intéressant pour observer la ville que B, lequel pourrait présenter un autre intérêt spatial. Le Monte Cecu offre lui aussi un panorama théorique. Il reste à examiner les passages vers le Golo, à affiner le relief de la Serra d'Avena et à confronter le résultat au terrain et aux traces documentaires.
