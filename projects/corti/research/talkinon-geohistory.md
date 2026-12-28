---
title: "Talkinon / Talcinum — enquête géohistorique et hypothèse Minesteggio"
author: "Institut Mariani / C.O.R.S.I.C.A."
date: "2026-12-28"
last_modified_at: "2026-12-28"
version: "0.4"
status: "working hypothesis"
document_role: "research-note"
document_kind: "geohistorical-investigation"
visibility: public
lifecycle_state: working
language: fr
license: CC BY-SA 4.0
update_policy: UP-DEFAULT-REVIEWED
canonical_url: https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/corti/research/talkinon-geohistory.md
provenance:
  origin_type: conversation
  origin_repository: JeanHuguesRobert/barons-Mariani
  origin_ref: "https://github.com/JeanHuguesRobert/cogentia/issues/395"
  origin_date: "2026-12-28"
  derived_from:
    - https://www.persee.fr/doc/mefr_0223-5110_1979_num_91_1_5176
    - https://www.persee.fr/doc/mefr_1123-9883_1991_num_103_2_3204
    - https://www.corsicaoggi.com/sito/avivavoce/wp-content/uploads/2019/09/stretti-testo.pdf
    - https://www.corsicaoggi.com/sito/avivavoce/wp-content/uploads/2019/09/stretti-intro.pdf
    - https://www.corsicatheque.com/Histoire/Moyen-Age/Corte-au-moyen-age
review:
  status: unreviewed
  reviewed_by: []
---

# Talkinon / Talcinum — enquête géohistorique

## Question

Le nom de **Talkinon**, transmis par Ptolémée et rapproché de *Talcinum / Talcini*, désigne-t-il nécessairement le site de Corte ou de Santa Mariona / I Bagni ?

Une hypothèse locale plus précise mérite d'être testée : l'établissement antique pourrait avoir été situé **au nord de Corte, à l'aplomb de Minesteggio, dans le secteur d'une crête appelée par le Principal « Serra di l'Avvene » ou « crête de l'Avoine »**.

Cette note n'établit pas cette hypothèse. Elle organise son test.

## État des sources

Une source secondaire reprenant la tradition historique de Corte indique que la ville figure sous le vocable de **Talkinon** sur la carte de Ptolémée, avec Talcini associé au secteur de Santa Mariona. ([Corsicathèque](https://www.corsicatheque.com/Histoire/Moyen-Age/Corte-au-moyen-age))

Un texte consacré aux églises biabsidées et fondé sur la bibliographie archéologique situe les ruines de **Santa Mariona sur un col au nord-est de Corte** et rapporte des vestiges d'un petit complexe thermal à caractère rural au lieu-dit **I Bagni** ; ces vestiges sont considérés comme correspondant **probablement** au centre de *Talkinon / Talcinum* mentionné par Ptolémée. ([Pergola, corpus repris dans l'étude archéologique](https://www.corsicaoggi.com/sito/avivavoce/wp-content/uploads/2019/09/stretti-testo.pdf))

Une autre source de synthèse précise que Pergola considère comme philologiquement solides les rapprochements `Ouenikion → Venaco` et `Talkinon → Talcinum → Talcini`. Cela renforce le lien linguistique et territorial avec Talcini, mais ne suffit pas à lui seul à établir les coordonnées exactes du site antique. ([synthèse sur la toponymie antique corse](https://www.corsicaoggi.com/sito/avivavoce/wp-content/uploads/2019/09/stretti-intro.pdf))

Les travaux directs de Pergola sur **Santa Mariona di Talcini** portent précisément sur l'archéologie et la topographie de cette pieve rurale. ([Pergola, 1979](https://www.persee.fr/doc/mefr_0223-5110_1979_num_91_1_5176))

### Localisation moderne actuellement enregistrée pour Talkinon

Une source de gazetteer archéologique, Vici, enregistre **Talkinon** à `42.3218, 9.15729`, avec les identifiants **Pleiades 472133**, **DARE 31232** et Wikidata Q3388244. L'entrée classe le site comme *vicus* et indique « Not visible », sans période ni année renseignée. ([Vici, Talkinon](https://vici.org/vici/16670))

Cette donnée est importante pour deux raisons. D'une part, elle montre que la localisation moderne actuellement réutilisée par un atlas archéologique place Talkinon pratiquement sur le secteur de Santa Mariona. D'autre part, elle ne constitue pas une preuve archéologique indépendante d'un établissement antique à cet endroit : il s'agit d'une localisation de base de données, elle-même reliée à Pleiades et DARE, sans description de vestige visible ni datation dans l'entrée consultée.

Le **premier point candidat 42.324110, 9.153963** fourni par le Principal se situe à environ **375 m** de cette localisation gazetteer. Il est donc suffisamment proche pour tester une hypothèse différente : non pas nécessairement « Talkinon ailleurs », mais **un élément périphérique ou défensif associé au même dispositif territorial**. Cette possibilité reste entièrement hypothétique : aucune tour, garnison ou structure militaire n'est encore documentée sur ce point.

Une vérification directe du JSON publié par Pleiades lève désormais l'ambiguïté. La fiche `472133` contient une seule `Location` publiée : **DARMC location 19884**, coordonnées `42.23177, 9.20048`, description « 1M scale point location », avec `location_precision = precise` mais **accuracy_value = 10000 m** et une provenance explicite `DARMC OBJECTID: 19884`. Son historique indique que cette géométrie a été importée depuis le projet DARMC en 2011 puis reprise lors d'une mise à jour des références en 2026. ([Pleiades JSON 472133](https://pleiades.stoa.org/places/472133/json))

La même fiche Pleiades cite :
- le *Barrington Atlas* (`48 D2 Talkinon`) ;
- Moracchini-Mazel & Boinard, *La Corse Selon Ptolémée* (1989), pp. 31-32 ;
- Vici comme source liée ;
- Wikidata.

**Vici ne doit donc pas être présenté comme une simple lecture des coordonnées Pleiades.** Sa fiche, créée par R.J.J. Voorburg le 5 octobre 2013, donne indépendamment `42.3218, 9.15729`, classification `vicus`, et relie cette fiche à Pleiades `472133`, DARE `31232` et Wikidata `Q3388244`. ([Vici](https://vici.org/vici/16670)) La provenance précise de sa géométrie n'est pas exposée dans la fiche publique consultée.

Nous avons donc deux géométries associées au même référent antique :

- **Pleiades / DARMC** : `42.23177, 9.20048`, avec une incertitude explicitement donnée de 10 km ;
- **Vici** : `42.3218, 9.15729`, pratiquement sur Santa Mariona.

Cette divergence est désormais un **résultat documentaire à part entière**, pas une anomalie à corriger arbitrairement. Elle interdit de traiter l'une ou l'autre coordonnée comme « la position de Talkinon » sans qualifier sa provenance.

Pour notre hypothèse Minesteggio, la conséquence est importante : le point Pleiades/DARMC est situé à environ 10 km au sud-est du point Vici/Santa Mariona, tandis que le point candidat du Principal est voisin du second. Les trois localisations doivent donc être comparées comme hypothèses/documentations distinctes.

### Conséquence pour Corti

La géométrie DARE n'exclut pas le point candidat du Principal. À `42.3218, 9.15729` avec une précision annoncée de **2 km**, le premier point `42.324110, 9.153963` reste dans l'enveloppe spatiale revendiquée par le gazetteer. Il serait donc méthodologiquement incorrect de conclure « Talkinon est à Santa Mariona, donc le point Minesteggio est hors sujet » sur la seule base de DARE.

La question utile devient : **quelle structure ou quelle organisation territoriale se trouve réellement dans cette enveloppe ?** Le point candidat peut être un élément du même dispositif que Santa Mariona/I Bagni, ou ne rien avoir à voir avec Talkinon. La recherche doit maintenant chercher des traces positives : archéologie, voies, fortifications, microtoponymes, visibilité, eau, limites de pieve et documents cadastraux anciens.

### Trois niveaux de localisation à ne pas confondre

Les sources publiques font apparaître trois objets différents :

1. la **pieve de Talcini**, qui est un territoire historique et non simplement un point ; une source historiographique la décrit comme s'étendant entre Castirla et Castellare di Mercurio ;
2. **Santa Mariona / Talcini**, localisation ecclésiale médiévale explicitement associée au nom Talcini ;
3. **Talkinon / Talcinum**, localisation antique que certaines synthèses placent probablement à proximité de Santa Mariona et d'I Bagni, tandis qu'un atlas historique de référence cartographie « Talkinon — Talcini? ».

La brochure officielle de Corte affirme pour sa part que Corte figure sous le vocable de *Talkinon* et place Talcini au-dessus de l'ancienne Santa Mariona. ([Ville de Corte](https://www.mairie-corte.fr/catalog_repository/uploads/7/Patrimoine_definitif2020.pdf#page=3)) L'atlas historique de Talbert conserve explicitement un point d'interrogation dans l'équivalence « Talkinon / Talcini? ». ([Barrington Atlas / Princeton, Map 48](https://assets.press.princeton.edu/B_ATLAS/BATL048_.pdf#page=8))

Cette coexistence des formulations est précisément ce qui autorise notre enquête : **l'identification du nom Talkinon avec le pays de Talcini est beaucoup mieux établie que la localisation exacte de son centre antique**.

## Coordonnées de travail fournies par le Principal

Le 28 décembre 2026, le Principal a fourni quatre repères géographiques précis qui permettent pour la première fois de tester la géométrie locale de l'hypothèse :

- **Maison de Minesteggio** : 42.321920, 9.150262 ; lieu patrimonial public et futur centre du Musée Mariani des Possibles ; le Principal relève également la graphie « Menasteggio » sur le Plan Terrier le 28 décembre 2026 (lecture confirmée dans les deux versions géoréférencées ; voir l’[enquête toponymique](https://corti.acorsica.org/ressources/minesteggio-toponymie.html)) ;
- **ruisseau de l'Orta au droit de la maison** : 42.321963, 9.150743 ; repère hydrologique de l'enquête ;
- **premier point candidat pour une petite garnison / tour de guet** : 42.324110, 9.153963 ; conservé comme état antérieur ;
- **point candidat révisé — point 38 de l’atlas** : 42.323699, 9.155066 ; proposé par Jean Hugues Noël Robert le 28 décembre 2026, qui estime la vue sur Corte meilleure depuis ce secteur que depuis le Monte Cecu, plus éloigné au nord ; aucune preuve archéologique ;
- **Santa Mariona**, coordonnées publiques proches : 42.321765, 9.157643.

Calcul de distances à vol d’oiseau (WGS84, approximation sphérique) : le nouveau point est à environ **442 m au nord-est de la maison**, **302 m au nord-ouest de Santa Mariona**, **279 m du repère DARE/Vici**, **102 m de l’ancien point** et **2,09 km de la citadelle**. Ces distances ne démontrent pas l’intervisibilité. Le point reste dans l’enveloppe de précision de 2 km déclarée par DARE, sans que cela prouve un lien antique. La localisation révisée est une hypothèse topographique à tester par modèle numérique de terrain, vues de terrain et documentation archéologique.

Une source publique décrit précisément Santa Mariona comme isolée sur le **flanc méridional de la Serra Avena**. ([source secondaire reprenant la bibliographie Pergola](https://fr.wikipedia.org/wiki/Pieve_Santa_Mariona_di_Talcini)) Cette mention est importante : elle confirme désormais le toponyme de travail sous la forme **Serra Avena**, et rend la demande de vérification cartographique de la crête beaucoup plus concrète.

La source officielle patrimoniale de Corte décrit de son côté Santa Mariona comme située après le franchissement de l'Orta, à environ 1 km de Corte. ([Mairie de Corte, *Corti — Storia è Patrimoniu*](https://www.mairie-corte.fr/catalog_repository/uploads/7/Patrimoine_definitif2020.pdf#page=29))

Le point candidat ne doit pas être qualifié de garnison, tour ou fortification avant identification d'une structure, d'un microtoponyme, d'une trace bâtie ou d'une source historique. Pour l'instant, sa valeur est **topographique** : c'est un point précis à examiner dans la reconstruction du dispositif spatial de Talcini.

## Du Tavignano au Golo : une autre géographie à tester

L'hypothèse du point candidat de Minesteggio prend une portée plus large si l'on considère Corte non comme l'extrémité d'un axe venant d'Aléria, mais comme un nœud entre deux bassins.

Une boucle géographique à tester relie conceptuellement :

```
Aléria → vallée du Tavignano → Corte / Minesteggio
       → passage vers Ponte Leccia → vallée du Golo → mer
```

Cette formulation ne prétend pas reconstituer une route romaine continue. Elle identifie un **système de corridors et de seuils**. Aléria domine le Tavignano et son débouché maritime ; le relief entre Venaco et Ponte Leccia est structuré par les gorges du Tavignano, du Golo et de leurs affluents ; Ponte Leccia constitue un carrefour de plusieurs vallées et axes de communication. ([Jehasse, 1961](https://www.persee.fr/doc/crai_0065-0536_1961_num_105_2_11359); [Grelou, 1972](https://www.persee.fr/doc/medit_0025-8296_1972_num_10_2_1427); [Atlas des paysages — vallée du Golu](https://www.corse.developpement-durable.gouv.fr/IMG/pdf/3-13-Vallee_du_Golu.pdf))

Le contexte romain de la moyenne vallée du Tavignano comporte déjà le dossier d'un *praesidium* situé vers Poggio di Venaco / Riventosa et interprété comme lié au contrôle des voies de pénétration vers l'intérieur. Cela justifie de rechercher, autour de ces corridors, non pas une série uniforme de « tours », mais d'éventuels postes de surveillance, relais ou points élevés intervisibles. ([Zucca, Corse romaine](https://iris.uniss.it/bitstream/11388/261445/1/Zucca_R_Corsica_romana.pdf))

La comparaison avec le réseau des tours génoises reste heuristique : même fonction possible de surveillance et de transmission par le relief, mais sans supposer de filiation historique ou de forme architecturale identique.

La question nouvelle pour Minesteggio devient donc : **le point candidat 42.323699, 9.155066 possède-t-il une valeur exceptionnelle de visibilité entre le bassin du Tavignano, le secteur cortenais et le seuil conduisant vers Ponte Leccia et le Golo ?**

Voir la [note dédiée au réseau romain Tavignano–Corte–Golo](../research/reseau-romain-tavignano-golo.md).

## Hypothèse Minesteggio

L'hypothèse étudiée ici ne conteste pas le rapprochement `Talkinon / Talcinum / Talcini`. Elle déplace la question d'une étape : **où se trouvait exactement le centre antique correspondant au nom ?**

Le modèle à tester est :

```text
Ptolémée : TALKINON
        ↓
Talcinum / Talcini
        ↓
Pieve de Talcini
        ↓
       ?
  ┌─────┴───────────────┐
  │                     │
Santa Mariona / I Bagni  Minesteggio / crête nord
        (hypothèse       (hypothèse locale à tester)
        historiographique)
```

La variante Minesteggio n'a pas encore reçu ici de preuve archéologique directe. Elle devient intéressante seulement si la topographie, les toponymes anciens, les voies, les points d'eau, les vestiges connus et la géométrie du territoire la rendent meilleure ou au moins compétitive avec l'hypothèse Santa Mariona / I Bagni.

## Indices à rechercher

### 1. Toponymie

Identifier toutes les formes historiques et modernes autour de Minesteggio et des crêtes septentrionales : `Avvene`, `Avèna`, `Avena`, `Avoine`, `Avène`, formes corses ou formes cadastrales voisines.

La graphie **« Serra di l'Avvene » n'est pas encore confirmée par une source publique consultée le 28 décembre 2026**. Elle doit donc être traitée comme toponyme de travail jusqu'à localisation sur une carte ou dans une source cadastrale / toponymique.

### 2. Topographie de Ptolémée

Rassembler les coordonnées ou indications géographiques associées à Talkinon et aux autres stations corses chez Ptolémée. Comparer les distances et directions relatives plutôt que de partir du seul nom moderne.

### 3. Archéologie

Relever les sites connus dans un rayon pertinent autour de Minesteggio, de l'Orta et de la crête supposée : murs anciens, céramiques, établissements ruraux, points de production, lieux funéraires, sanctuaires, voies et ouvrages hydrauliques.

### 4. Réseau des pievi

Tester si Santa Mariona, Venaco, San Ghjuvanni, Talcini et les lieux autour de Minesteggio forment une organisation territoriale compatible avec une centralité antique à l'endroit proposé.

### 5. Eau et circulation

L'Orta et ses sources doivent être considérées comme données historiques, pas seulement hydrographiques. Une implantation antique peut être évaluée selon l'accès à l'eau, aux passages, aux versants habitables et aux liaisons avec le Tavignano.

### 6. Intervisibilité

Comparer les lignes de vue entre la crête supposée, Minesteggio, Santa Mariona, la citadelle de Corte, Venaco et les principaux passages. Une centralité ancienne doit être compatible avec le relief réel.

## Règles d'évidence

- **E0** : souvenir ou intuition locale, utile pour orienter la recherche ;
- **E1** : toponymie ou carte ancienne non encore reliée à l'archéologie ;
- **E2** : convergence de plusieurs sources topographiques ou historiques ;
- **E3** : vestiges archéologiques compatibles, avec provenance ;
- **E4** : convergence archéologique, topographique et documentaire suffisante pour proposer une localisation argumentée.

L'hypothèse « Serra di l'Avvene / Minesteggio » est actuellement **E0–E1**. Le rapprochement Talkinon / Talcini est beaucoup mieux documenté, mais la localisation précise de Talkinon reste une question distincte.

## Ce qui pourrait falsifier l'hypothèse

L'hypothèse Minesteggio doit être abandonnée ou fortement révisée si :

- la topographie de Ptolémée impose une autre position ;
- les coordonnées historiques convergent nettement vers Santa Mariona / I Bagni ;
- aucune trace archéologique ou viaire compatible n'existe dans la zone proposée ;
- le toponyme supposé « Serra di l'Avvene » est démontré étranger au secteur ou beaucoup plus récent ;
- ou une autre localisation produit une convergence de preuves nettement supérieure.

## Prochaine collecte

1. Cartes IGN et cartes d'état-major du secteur Corte–Minesteggio–Venaco.
2. Cadastre napoléonien et matrices/toponymie des lieux-dits.
3. Bases archéologiques et notices Mérimée / Patriarche autour de Minesteggio et de l'Orta.
4. Publications de Pergola et des équipes universitaires sur Talcini, Santa Mariona et Venaco.
5. Coordonnées et distances de Ptolémée, avec reconstruction cartographique indépendante.
6. Comparaison avec les toponymes corses anciens et les formes modernes de la crête supposée.

**Conclusion provisoire :** Talkinon ne doit pas être ajouté à l'atlas de Corti comme lieu définitivement localisé. Il doit y figurer comme **nœud problématique** relié à Talcini, Santa Mariona, I Bagni et à l'hypothèse Minesteggio, jusqu'à résolution de l'enquête.

## Premier test du relief (28 décembre 2026)

L’[analyse mesurée](https://corti.acorsica.org/ressources/talkinon-relief.html) montre que le point 38 (613 m) est masqué vers Corte, contrairement au premier point (653 m) et au sommet effectif du Monte Cecu (754 m). Le point 38 conserve une ligne de vue vers Santa Mariona. La BD TOPO confirme par ailleurs le toponyme de crête Serra d’Avena. Ces résultats orientent les recherches de terrain, sans identifier une structure ancienne.

Précision du Principal : l’emplacement recherché est le promontoire méridional avant la forte descente vers Corte, non le point 38 exact relevé en 2D. Le [test du promontoire sud](https://corti.acorsica.org/ressources/talkinon-relief.html) propose F à 644,74 m (point 44), à confirmer.

Le repérage ultérieur du Principal dans Google Earth 3D (42°19′21,51″ N, 9°9′15,78″ E) converge à 13,86 m avec le promontoire F calculé par l’agent. Le point 44 a été ajusté à ces coordonnées ; les huit profils IGN directs sont documentés dans [l’étude du relief](https://corti.acorsica.org/ressources/talkinon-relief.html).

**Actualisation du repérage :** à la demande du Principal, le repère 2D historique B (ancien numéro 38) est retiré de la carte active ; le point 44 reste le candidat actuel. Le numéro 38 désigne désormais Saint-François de Grossetti. Les calculs et les coordonnées de B demeurent inchangés dans l’historique de la recherche.
