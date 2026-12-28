---
title: "Talkinon — comparaison du relief et des bassins de visibilité"
author: "Institut Mariani / C.O.R.S.I.C.A."
affiliation: "Institut Mariani / C.O.R.S.I.C.A."
date: "2026-12-28"
last_modified_at: "2026-12-28"
version: "0.4"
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

## Précision de l'hypothèse : le promontoire sud

Le Principal précise que ses coordonnées étaient approximatives, relevées en 2D : il vise l'extrémité sud de la crête, juste avant la descente rapide vers Corte. La question n'est donc pas de défendre B comme point exact.

Le maillage local de 10 m a été étendu vers le sud de 300 m, pour couvrir 400 × 700 m (41 × 71 points, 1 230 nouveaux échantillons IGN). Les maxima de chaque coupe est-ouest révèlent un petit sommet local F à 42.3225298819, 9.1544578182 (644,74 m), à 139 m de B, puis une descente vers le sud. Le test recherche les maxima locaux dans la bande située 40 à 240 m au sud de B ; F est l'unique maximum local sur cette maille. G, 30 m plus au sud selon les coupes, se situe à 42.3222600854, 9.1547010909 (636,61 m). F n'est pas nécessairement le maximum exact entre les nœuds.

| Distance méridionale depuis F | Maximum de la coupe |
|---:|---:|
| 0 m | 644,74 m |
| 50 m | 629,71 m |
| 100 m | 605,77 m |
| 150 m | 578,33 m |
| 200 m | 552,38 m |
| 250 m | 532,37 m |
| 300 m | 518,77 m |

Il s'agit de maxima successifs de coupes, pas d'un profil rectiligne. Le dénivelé de 92 m sur 200 m est compatible avec le relief décrit.

Les nouvelles requêtes de profils directs ont rencontré une limitation HTTP 429. Les estimations suivantes sont donc obtenues par interpolation bilinéaire des échantillons locaux (10 m) et de la grille précédente (50 m hors zone locale), pas de rayon 5 m, altitude exacte des cibles déjà échantillonnées, observateur et cible à 1,70 m, courbure terrestre. Une discontinuité de résolution peut affecter les marges ; il faut les confirmer par des profils directs.

| Cible | F : marge minimale (m) | G : marge minimale (m) |
|---|---:|---:|
| Citadelle | +3,11 | +3,08 |
| Annonciation | +2,22 | +2,22 |
| Place Paoli | +2,61 | +2,60 |
| Gare | +2,35 | +2,34 |
| U Casinu | +2,85 | +2,73 |
| Santa Mariona | −1,02 | −5,18 |
| San Giovanni | +3,07 | +3,05 |
| Maison de Minesteggio | −2,50 | −11,16 |

F constitue une proposition mieux située par rapport à la description ; le calcul ne prouve aucune structure. Le [point 44](https://corti.acorsica.org/ressources/atlas.html#atlas-corti-place-talkinon-promontoire-sud) est ajouté pour permettre au Principal de vérifier sur le terrain. Le point 38 demeure inchangé. Les [échantillons et paramètres](https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/corti/research/relief/south-ridge.json) conservent les résultats. Prochaine vérification : profils directs F/G et voisinage, puis observation du rebord et des passages vers le Golo.

## Convergence avec le repérage en 3D du Principal

Le Principal communique le 28 décembre 2026 un point obtenu dans Google Earth en mode 3D : 42°19′21,51″ N, 9°9′15,78″ E, soit 42.3226416667, 9.1543833333. La distance à F est de 13,86 m et celle au point 38 de 130,28 m. L’API IGN donne une altitude de 644,25 m (contre 644,74 m à F). Les deux démarches convergent donc vers le même promontoire. Le point 44 reprend désormais les coordonnées du Principal ; F et G restent dans les données et le récit des calculs.

Huit nouveaux profils directs IGN ont été obtenus, coordonnées explicites contrôlées et pas maximal de 5 m. Marges minimales en mètres, cible à 1,70 m au-dessus du terrain, observateur aux hauteurs indiquées :

| Cible | 1,70 m | 5 m | 10 m |
|---|---:|---:|---:|
| Citadelle | +1,15 | +3,86 | +3,87 |
| Santa Mariona | −2,87 | +0,21 | +1,70 |
| Annonciation | +1,10 | +2,24 | +2,25 |
| Place Paoli | +0,98 | +2,51 | +2,52 |
| Gare | +0,41 | +2,28 | +2,29 |
| U Casinu | +0,74 | +0,95 | +0,97 |
| San Giovanni | +0,45 | +1,97 | +1,98 |
| Maison de Minesteggio | −3,85 | −0,74 | +3,97 |

Une marge positive signifie une ligne de vue théorique dégagée aux points échantillonnés. Les petites marges sont sensibles aux erreurs et à la végétation ; en particulier, Santa Mariona à 5 m reste limite. Ce résultat établit l'intérêt topographique de l'emplacement, non l'existence historique d'une tour. Les [profils numériques directs](https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/corti/research/relief/promontoire-3d.json) sont conservés. Le point 38 reste la proposition 2D initiale.


## Accessibilité du promontoire

Le 28 décembre 2026, le Principal estime que le point 44 offre un point de vue exceptionnel sur Corte et qu'il est nettement plus accessible depuis la ville que le Monte Cecu. Cette appréciation ajoute un critère à la comparaison topographique : non seulement ce qu'un observateur pourrait voir, mais aussi l'effort nécessaire pour atteindre et occuper le site.

Les profils directs IGN déjà conservés dans `relief/promontoire-3d.json` et `relief/samples.json` (maximum local E du Monte Cecu) permettent une première comparaison, sans nouvelle acquisition :

| Repère de départ | Distance au promontoire (m) | Dénivelé net (m) | Distance au Monte Cecu (m) | Dénivelé net (m) |
|---|---:|---:|---:|---:|
| Place Paoli | 1948 | 211 | 2796 | 321 |
| Citadelle | 1963 | 165 | 2824 | 275 |
| Gare | 2120 | 248 | 2898 | 358 |
| U Casinu | 1292 | 178 | 2159 | 288 |

Depuis la place Paoli, le promontoire est environ 30 % plus proche et 110 m moins élevé que le sommet. Distances à vol d'oiseau et dénivelés nets, non distances pédestres, dénivelés cumulés ou temps de marche. Il reste à rechercher les chemins effectivement praticables, leurs pentes, leurs obstacles et, pour l'enquête historique, leurs attestations anciennes. Un poste de guet régulièrement occupé pourrait bénéficier d'un accès plus facile pour les relèves, le ravitaillement et les communications : c'est un critère fonctionnel de l'hypothèse, non une preuve d'occupation ancienne. Le point 44 reste également un candidat à étudier comme belvédère naturel contemporain.

**Actualisation du repérage :** à la demande du Principal, le repère 2D historique B (ancien numéro 38) est retiré de la carte active ; le point 44 reste le candidat actuel. Le numéro 38 désigne désormais Saint-François de Grossetti. Les calculs et les coordonnées de B demeurent inchangés dans l’historique de la recherche.
