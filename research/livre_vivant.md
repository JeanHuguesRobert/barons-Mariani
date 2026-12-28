---
title: "Livre Vivant"
subtitle: "Architecture ouverte de publication continue, contribution engageante, objets adressables et confédération de corpus"
description: "Définition source du concept de Livre Vivant : cinq faces complémentaires, éditions figées issues d'un corpus vivant, retours du Réel, exemplaires physiques adressables, responsabilité éditoriale autonome, confédération de livres et articulation avec les Cogentia Digital Twins."
author: "Jean Hugues Noël Robert, baron Mariani"
affiliation: "Institut Mariani / C.O.R.S.I.C.A., 1 cours Paoli, F-20250 Corte, Corsica"
date: "2026-10-02"
last_modified_at: "2026-12-28"
version: "0.8"
status: "working-paper"
license: "CC BY-SA 4.0"
language: "fr"
canonical_url: "https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/research/livre_vivant.md"
document_role: "source"
document_kind: "architecture-note"
visibility: "public"
lifecycle_state: "working"
update_policy: "UP-DEFAULT-REVIEWED"
target_audience:
  - "éditeurs de Livres Vivants"
  - "contributeurs"
  - "développeurs de l'infrastructure ouverte"
  - "lecteurs et chercheurs"
document_function: "définition conceptuelle et architecture de référence"
adapted_products:
  - "research/living_book.md"
  - "research/atelier_du_livre_vivant.md"
related_documents:
  - "projects/suicide-corse/editorial-architecture.md"
  - "projects/rise-and-fall/editorial-architecture.md"
  - "projects/diaspora/editorial-architecture.md"
  - "projects/diaspora/architecture.md"
  - "musee-mariani/doctrine_musee_mariani_des_possibles.md"
  - "research/review_protocol.md"
  - "https://github.com/JeanHuguesRobert/cogentia/blob/main/research/living_book_factory.md"
  - "https://github.com/JeanHuguesRobert/cogentia/blob/main/research/pipeline.md"
  - "https://github.com/JeanHuguesRobert/cogentia/blob/main/research/derived_products.md"
  - "https://github.com/JeanHuguesRobert/cogentia/blob/main/research/trace_treatment_packet.md"
  - "https://github.com/JeanHuguesRobert/cogentia/blob/main/research/individual_and_collective_digital_twins.md"
  - "https://github.com/JeanHuguesRobert/cogentia/blob/main/research/digital_twin_ubiquity.md"
  - "https://github.com/JeanHuguesRobert/cogentia/blob/main/research/artificial_representation_and_mandated_voice.md"
ai_assisted_by:
  - "GPT-5.6 Sol — Redactor, consolidation du Corpus et rédaction v0.1"
review:
  status: "internally-reviewed"
  reviewed_by:
    - "GPT-5.6 Sol — Reviewer interne, même exécuteur que le Redactor ; non indépendant"
provenance:
  origin_type: "conversation"
  origin_repository: "unknown"
  origin_ref: "unknown"
  origin_date: "2026-10-02"
  derived_from:
    - "projects/suicide-corse/editorial-architecture.md"
    - "projects/rise-and-fall/editorial-architecture.md"
    - "projects/diaspora/editorial-architecture.md"
    - "projects/diaspora/architecture.md"
    - "musee-mariani/doctrine_musee_mariani_des_possibles.md"
    - "https://github.com/JeanHuguesRobert/cogentia/blob/main/research/pipeline.md"
    - "https://github.com/JeanHuguesRobert/cogentia/blob/main/research/derived_products.md"
    - "https://github.com/JeanHuguesRobert/cogentia/blob/main/research/trace_treatment_packet.md"
    - "https://github.com/JeanHuguesRobert/cogentia/blob/main/research/individual_and_collective_digital_twins.md"
    - "https://github.com/JeanHuguesRobert/cogentia/blob/main/research/digital_twin_ubiquity.md"
    - "https://github.com/JeanHuguesRobert/cogentia/blob/main/research/artificial_representation_and_mandated_voice.md"
self_review_applied:
  protocol: "cogentia/prompts/redactor.md + cogentia/prompts/reviewer.md"
  decorrelation: "interne seulement ; même modèle, même contexte de rédaction"
  external_review: "pending"
---

# Livre Vivant

## 0. Statut et objet

Ce document commence à stabiliser le concept de **Livre Vivant** tel qu'il émerge de plusieurs réalisations du Corpus, notamment *Suicide Corse*, *Rise & Fall of the Mariani Family* et *DIASPORA*.

Il ne décrit pas seulement un livre électronique que l'on mettrait à jour.

**Livre au sens large — clarification du Principal, 24 décembre 2026.** Le nom Livre Vivant (*Living Book*) est conservé dans son acception polysémique : une Œuvre susceptible de multiples expressions, textuelles ou non. Un Livre Vivant peut mobiliser le récit, la bande dessinée, le dessin, la photographie, le son, la musique, la vidéo, l'animation et des pages interactives. Le texte et le support imprimé ne sont pas des conditions de toute réalisation. Les cinq faces décrivent des fonctions complémentaires, non une liste fermée de médias. Nul besoin d'introduire un concept concurrent d'« Univers Vivant » pour accueillir cette extension.

Un Livre Vivant est un **système éditorial relié à un Corpus vivant, à ses lecteurs et au Réel**. Il produit des états lisibles et éventuellement figés, permet leur interrogation, organise la réception de nouvelles traces, et peut s'incarner dans des objets physiques individuellement adressables.

La version française présente constitue le **document source canonique**. La version anglaise prévue, `research/living_book.md`, est un **produit décliné** : elle doit conserver la doctrine de ce document sans devenir une seconde source souveraine par simple traduction.

Le concept est ouvert. C.O.R.S.I.C.A. développe et met gratuitement à disposition des solutions techniques et méthodologiques permettant à des tiers d'éditer leurs propres Livres Vivants. L'infrastructure commune n'emporte pas une responsabilité éditoriale commune.

---

## 1. Définition compacte

> **Un Livre Vivant est un Corpus qui se donne à lire, à suivre, à parcourir et à interroger, tout en permettant au Réel de lui répondre par des traces imputables susceptibles de transformer ses projections futures.**

Le modèle général est :

```text
Réel
  ↓
traces / sources / contributions / observations
  ↓
qualification / contradiction / enquête
  ↓
Corpus vivant
  ↓
projections et surfaces
  ↓
lecture / interrogation / circulation / action
  ↓
nouvelles traces
  ↓
Réel
```

Une édition n'est donc jamais le Corpus.

Elle est un **état daté, sélectionné, composé et éventuellement gelé du Corpus**.

## 1 bis. Grammaire commune des Livres Vivants : trois Machines et une méta-boucle

Les Livres Vivants du Corpus tendent à partager une grammaire plus générale que leur objet éditorial propre.

Au niveau **opérationnel**, trois fonctions reviennent :

~~~text
Machine à Empêcher
→ réduit, ferme, fragilise ou retire des capacités effectives

Machine à Explorer
→ recherche les branches, alternatives, contradictions et futurs encore ouverts

Machine à Rendre Capable
→ transforme certains possibles en capacités effectivement praticables
~~~

Ces trois fonctions ne sont pas des institutions ni des catégories morales. Une même personne, règle, procédure, infrastructure ou publication peut participer à plusieurs fonctions selon le contexte.

Au niveau **transversal**, un couple plus général encore organise la relation du Livre Vivant au Réel :

~~~text
Révélateur
↔
Stabilisateur
~~~

Le **Révélateur** rend visibles les écarts, contradictions, pertes de capacité, inconnues, erreurs de carte, effets inattendus et échecs d'effectivité.

Le **Stabilisateur** rend durables, transmissibles, reproductibles et corrigibles les capacités, connaissances, procédures ou états du Corpus qui méritent de tenir dans le temps.

Le couple n'est pas une quatrième et une cinquième Machine. Il constitue une **méta-boucle épistémique et temporelle** qui traverse les trois Machines :

~~~text
empêchement
→ révélation
→ exploration
→ capacité ouverte
→ stabilisation
→ mesure d'effectivité
→ nouvel écart éventuel
→ révélation
→ correction
~~~

Invariant :

> **Pas de Révélateur sans perspective de stabilisation ; pas de Stabilisateur sans capacité de révéler ses propres échecs.**

Un Révélateur qui ne laisse aucune prise pour agir risque de produire seulement de l'impuissance descriptive. Un Stabilisateur qui masque ses écarts ou rend ses erreurs difficiles à voir peut devenir lui-même une Machine à Empêcher.

Cette méta-boucle donne une fonction générale au Livre Vivant lui-même :

~~~text
Livre Vivant comme Révélateur
→ rendre le Réel reconstructible, contestable et interrogeable

Livre Vivant comme Stabilisateur
→ préserver provenance, états, corrections, éditions gelées,
  méthodes, capacités et chemins de reprise
~~~

### Cas particulier : le Livre Vivant du Musée Mariani des Possibles

Le [Livre Vivant consacré au **Musée Mariani des Possibles**](../projects/musee/README.md), initié le 15 novembre 2026 en **numéro 1 en préparation** (non gelé), propose une instanciation particulièrement complète de cette grammaire commune. Il documente les **activités du Musée lui-même**, en renvoyant au sous-corpus source `musee-mariani/`.

Il relève à la fois de la muséologie théorique, de la muséologie pratique et de la recherche épistémique :

~~~text
méthodes
→ outils
→ dispositifs muséaux
→ réalisations
→ observation des effets
→ correction des méthodes
~~~

Sa structure temporelle est explicitement **janusienne** :

~~~text
regarder vers le passé
→ reconstruire ce qui fut possible
→ identifier les bifurcations, pertes, oublis et chemins non advenus

JANUS

regarder vers l'avenir
→ explorer les futurs praticables
→ rendre visibles les capacités latentes
→ expérimenter, stabiliser et transmettre
~~~

Janus n'est pas ici une métaphore décorative. Il nomme une opération épistémique : **tenir simultanément la reconstruction du passé et l'exploration de l'avenir sans confondre les deux régimes de preuve**.

Le passé impose des exigences de source, de provenance, de chronologie et de causalité. L'avenir relève de scénarios, capacités, conditions de possibilité, expériences et contrefactuels explicitement bornés.

Le couple Révélateur/Stabilisateur traverse les deux faces :

~~~text
face passée
Révélateur → rendre visibles les bifurcations et pertes
Stabilisateur → conserver preuves, objets, gestes, provenance et mémoire

face future
Révélateur → rendre visibles les possibles latents et empêchements actuels
Stabilisateur → transformer certains possibles en capacités durables et transmissibles
~~~

Le Musée Mariani des Possibles peut ainsi être compris comme un **Livre Vivant janusien** : une institution qui regarde en arrière pour comprendre ce qui a rendu le passé possible et en avant pour instruire ce qui pourrait encore le devenir.

Les projets particuliers peuvent accentuer différemment ces fonctions :

- *Suicide Corse* : révéler les écarts d'effectivité et tester les conditions de maintien/réouverture de capacités ;
- *Rise & Fall of the Mariani Family* : révéler les bifurcations intergénérationnelles et stabiliser une mémoire patrimoniale et causale falsifiable ;
- *DIASPORA* : révéler des capacités dispersées et stabiliser des liens, offres, besoins, preuves et mécanismes de mise en relation ;
- futurs Livres Vivants : réemployer cette grammaire seulement si elle résiste à leurs Reality Cases propres.

Le modèle commun proposé est donc :

~~~text
niveau opérationnel
= Machine à Empêcher
  → Machine à Explorer
  → Machine à Rendre Capable

niveau transversal
= Révélateur ↔ Stabilisateur

critère de confrontation
= effectivité

méthode de correction
= retour du Réel → trace → qualification → révision
~~~

L'invariant hérité de *Suicide Corse* et déjà réemployé dans *Rise & Fall* et *DIASPORA* demeure :

> **Freeze the edition, never the next projection.**  
> **Geler l'édition, jamais la projection suivante.**

---

## 1 ter. Finalité extérieure, lecture et exploration

Le qualificatif *vivant* est une métaphore éditoriale et opératoire, non une propriété biologique ni une garantie d'effectivité. L'agent conversationnel est souvent la manifestation la plus immédiatement perceptible de cette métaphore : le lecteur peut poser des questions et obtenir une réponse contextualisée. Cependant, **répondre n'est ni comprendre à la place du lecteur, ni modifier le Réel**.

Un Livre Vivant distingue donc trois résultats, sans les confondre :

- **compréhension** : rendre une question et ses incertitudes intelligibles à un public vaste ;
- **capacité** : permettre au lecteur ou au contributeur de mieux enquêter, délibérer, choisir, contredire ou agir selon ses propres finalités ;
- **effectivité extérieure** : observer, lorsque c'est possible et pertinent, si des pratiques, décisions ou situations hors du Livre ont changé, en qualifiant les preuves et les causalités.

Le dernier niveau n'est pas automatiquement atteint par les deux premiers. Un livre peut être utile sans déclencher une action mesurable ; inversement, fréquentation, nombre de conversations, contributions ou éditions ne démontrent pas à eux seuls un effet sur le Réel. L'objectif n'est pas de maximiser l'activité éditoriale pour elle-même.

### La coopération comme finalité extérieure — décision du Principal, 10 décembre 2026

Le Livre Vivant est aussi un lieu de découverte mutuelle : des personnes qui ne se connaissent pas peuvent reconnaître une question, une expérience, une conviction ou une possibilité de coopération commune. L'originalité des idées n'est pas le but ; la rencontre et la mise en commun de capacités complémentaires le sont. Une contribution, y compris une objection, ne vaut pas adhésion à l'auteur ou à une doctrine.

Chaque Livre Vivant rend explicites les voies **Découvrir, Contribuer, Rencontrer, Coopérer, Transmettre**, adaptées à sa finalité et à ses capacités réelles. Un courriel ou une contribution GitHub peuvent suffire au premier échange ; aucun compte sur une plateforme particulière n'est requis pour le parcours minimal. Proposer des mises en relation sur des sujets et travaux explicitement déclarés, avec accord des personnes concernées avant tout partage de coordonnées. Les groupes qui émergent conservent leurs propres finalités et leur autonomie ; les outils et connaissances sont réutilisables.

Le test de référence est la possibilité pour deux personnes, arrivées indépendamment sur un Livre, de se découvrir par une contribution, de consentir à une mise en relation et de poursuivre librement un travail commun. Distinguer une invitation, une contribution reçue, une rencontre effectivement réalisée, une coopération engagée, un résultat et une initiative autonome. Les chiffres de consultation ne prouvent aucun de ces effets. Ne pas attendre la perfection des outils : utiliser le parcours minimal, observer, corriger, améliorer.

Cette orientation relie [la Factory](https://github.com/JeanHuguesRobert/cogentia/issues/274), [les campagnes contributives](https://github.com/JeanHuguesRobert/cogentia/issues/319), [le parcours de contribution](https://github.com/JeanHuguesRobert/barons-Mariani/issues/87) et [les jumeaux numériques](https://github.com/JeanHuguesRobert/barons-Mariani/issues/100). Elle ne crée ni nouvelle institution, ni obligation d'adhérer, ni mandat externe.

### Le Cahier des Charges Motivé (CCM), mémoire révisable de l'exploration

Pour les travaux qui le justifient, un **Cahier des Charges Motivé** peut expliciter les finalités, exigences, raisons des arbitrages, hypothèses, objections, chemins explorés et impasses. Il conserve la mémoire des choix tout en permettant leur révision selon l'**Exploration Rationnelle du Possible** et la **Seconde Méthode**.

```text
finalités et questions ouvertes
→ CCM révisable ↔ enquêtes, objections, impasses, découvertes
→ Corpus qualifié et sourcé
→ corps principal / Magazine / annexes / autres projections
→ contributions, observations, expériences
→ retour qualifié vers la recherche et, si nécessaire, révision du CCM
```

Le CCM **n'est ni une autorité doctrinale supplémentaire, ni le commentaire obligatoire du Livre, ni une condition imposée à chaque instance**. Selon les cas, il appartient aux documents de recherche dont les annexes savantes donnent une vue publique adaptée, avec références vers ses versions pertinentes. Les motivations internes non destinées à la publication ne sont pas divulguées par simple appartenance au travail de recherche.

Une publication courte peut être un **produit minimal utilisable** sans être un brouillon : son périmètre est limité, mais son texte se suffit à lui-même. Chaque édition demeure datée et vérifiable ; la recherche poursuit son chemin, y compris lorsqu'elle invalide une exigence antérieure.

**Principe éditorial :** la rigueur de la préparation ne crée pas d'obligation de sur-expliquer l'œuvre. Le corps principal doit laisser au lecteur l'autonomie de son jugement ; les annexes servent la vérification, non l'imposition d'une interprétation.

---

## 2. Les cinq faces

Dans son architecture de référence, un Livre Vivant présente **cinq faces complémentaires** :

1. **Livre** ;
2. **Magazine** ;
3. **Site Web** ;
4. **Agent conversationnel spécialisé** ;
5. **Surface de collecte de traces engageantes**.

Elles ne sont ni cinq copies du même contenu, ni cinq autorités concurrentes.

```text
                         LIVRE
                    profondeur durable
                           │
                           │
 MAGAZINE ─────────── LIVRE VIVANT ─────────── SITE WEB
   delta                  │                    présence
   temporel               │                    publique
                           │
              ┌────────────┴────────────┐
              │                         │
       AGENT CONVERSATIONNEL     COLLECTE ENGAGEANTE
       interroger / comprendre   témoigner / corriger /
                                 contribuer / agir
```

Leur source commune est le Corpus vivant. Leur fonction diffère.

---

## 3. Face Livre : corps principal et annexes

La face **Livre** comporte elle-même deux parties :

```text
Livre
├── corps principal
└── annexes
```

### 3.1. Corps principal

Le corps principal privilégie :

- le récit ;
- l'intelligibilité ;
- les concepts nécessaires ;
- les résultats suffisamment stabilisés ;
- les hypothèses utiles lorsque leur statut est explicite ;
- le mouvement de fond ;
- la transmission à un lecteur qui ne connaît pas encore le Corpus.

Il ne cherche pas à reproduire le Corpus.

> **Le corps principal raconte et rend intelligible.**

**Consolidation éditoriale — clarification du Principal, 16 décembre 2026.** Le corps principal de l'édition en préparation est une œuvre cohérente, révisée et consolidée, non le journal de sa conception. Intégrer les acquisitions et corrections à leur place logique : réécrire les passages concernés plutôt qu'empiler des actualisations, décisions de rédaction et états intermédiaires. Le Magazine documente les évolutions significatives du Livre lui-même ; les annexes documentent les sources, preuves et méthodes ; le Corpus conserve la provenance et l'historique de travail. Cette séparation préserve les dates nécessaires à la compréhension des faits et les incertitudes substantielles. Elle ne modifie pas rétroactivement les éditions gelées.

### 3.1 bis. Écriture fractale et traduction généralisée — orientation de recherche, 24 décembre 2026

Le Principal approfondit le Livre Vivant comme un organisme éditorial modelable. L'auteur peut travailler sur plusieurs niveaux d'abstraction, du projet d'ensemble à la description d'un chapitre, d'une section ou d'un passage, ainsi que sur les réalisations effectives. La même unité peut être considérée comme un tout à son échelle et comme une composante d'un ensemble plus vaste. Les analogies du squelette, de la chair, de la peau, du vêtement et des Lego éclairent respectivement la structure, la substance développée, l'expression, la présentation et la recomposition ; elles ne prescrivent pas un nombre fixe de couches ni un découpage uniforme.

**Le Quoi et le Comment — clarification du Principal, 24 décembre 2026.** Distinguer l'intention éditoriale (ce que l'auteur veut dire) de la forme exprimée (comment il le dit). La substance documentaire fournit les connaissances mobilisables ; l'intention détermine ce que l'auteur souhaite en exprimer dans cette œuvre ou cette unité. La forme est une réalisation de cette intention, non son unique représentation. Cette distinction applique à l'écriture les doctrines existantes [Intent](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/intent.md) et [Derived Products](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/derived_products.md).

La séparation est relative à l'échelle considérée : un choix de composition réalisant l'intention du Livre peut devenir une intention locale pour un chapitre. Une propriété formelle ou une formulation précise peut elle-même faire partie de ce que l'auteur entend préserver, mais sa seule présence dans une réalisation antérieure ne suffit pas à en faire une contrainte. Distinguer les transformations du Comment à Quoi maintenu, les changements délibérés du Quoi et les découvertes de nouvelles intentions suscitées par le travail de réalisation. Une intention extraite par analyse est une hypothèse attribuée, non une déclaration rétroactive de l'auteur. Vérifier la fidélité aux intentions pertinentes plutôt que la simple ressemblance textuelle, tout en laissant l'auteur libre de faire évoluer ces intentions.

La synthèse générative peut procéder à l'inverse d'une analyse de texte : à partir d'une description des propriétés recherchées, réaliser un texte qui y satisfasse. Plusieurs réalisations peuvent convenir à une même description. Les allers-retours entre intentions, descriptions et réalisations sont constitutifs de la démarche : une réalisation peut révéler une propriété souhaitable, susciter une révision du plan ou enrichir les intentions. L'analyse ascendante est une reconstruction révisable, non l'inverse exact d'une génération. Préserver les réalisations ou passages que l'auteur souhaite conserver ; distinguer la révision de l'expression, l'évolution de la spécification éditoriale et l'éventuel enrichissement de la connaissance source. Ce dernier reste soumis à sa qualification propre.

La traduction linguistique est un cas particulier d'une **traduction généralisée** : transposer une substance dans un autre espace d'expression, notamment selon la langue, le registre, le style, le genre, le degré de détail, la densité sémantique et le répertoire de références du public visé. Développer une expression peut rendre explicites des prémisses, des exemples et des liens nécessaires à un lecteur novice ; la condenser peut permettre à un lecteur familier des concepts de mobiliser les mêmes idées avec moins de mots. La densité et le niveau de détail sont distincts : une formulation brève peut omettre des connaissances ou les exprimer avec une grande densité. La fidélité porte sur les invariants retenus, la qualification des faits et les transformations déclarées, non sur l'identité verbale ; voir [Derived Products](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/derived_products.md).

L'atelier éditorial peut répartir les réalisations entre compétences humaines et artificielles, selon des intentions et des contraintes locales héritées et corrigibles. L'objectif est de donner au concepteur la capacité d'intervenir à la résolution de son choix, de remodeler profondément l'œuvre, de réutiliser les acquis et de choisir quand une transformation mérite une nouvelle inférence. L'autonomie de lecture (§ 12.1), la souveraineté des sources, la liberté des expressions et l'immuabilité des éditions gelées restent compatibles avec cette plasticité.

**CAO littéraire — conception assistée par ordinateur.** Le Principal retient cette analogie le 24 décembre 2026 : l'auteur reste l'auteur, et l'instrument informatique augmente sa capacité de conception et de réalisation. Comme les studios de création d'images et de séquences vidéo, l'atelier doit permettre des esquisses, des variantes, des transformations locales ou profondes, la préservation explicite de propriétés ou de passages et une composition révisable. L'assistance peut mobiliser des opérations déterministes autant que de l'inférence ; décrire fidèlement les contributions humaines et artificielles, conformément à [la distinction entre activité humaine et assistance informatique](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/derived_products.md#human-activity-and-computer-assistance--terminology-2026-12-04).

**CAO littéraire au sens large : composition multimédia et narration transmédia.** L'atelier peut modeler non seulement un texte, mais une Œuvre et, le cas échéant, son univers narratif. Le Quoi et le Comment restent distinguables lorsqu'une idée devient image, récit sonore, scène audiovisuelle ou interaction. À chaque échelle, le concepteur peut choisir une expression, plusieurs expressions complémentaires ou une composition de médias, et revenir de leurs réalisations aux intentions. Les éléments visuels peuvent être absents, documentaires, explicatifs ou artistiques selon la finalité. Une page interactive peut donner à explorer un modèle, une carte, une chronologie ou un récit à embranchements plutôt que seulement les décrire.

Un univers documenté peut nourrir des adaptations, bandes-annonces, récits parallèles, suites, préquelles et œuvres autonomes. Distinguer une autre expression du même récit et une nouvelle intention narrative partageant certains éléments de l'univers. L'exemple du travail de Tolkien, avec ses récits, cartes, langues, chronologies, variantes et adaptations ultérieures, éclaire cette distinction ([Tolkien Estate, The History of Middle-earth](https://www.tolkienestate.com/writing/david-bratman-the-history-of-middle-earth/), [Middle-earth Enterprises, History](https://www.middleearth.com/history)). Dans une œuvre documentaire, conserver la qualification des traces et distinguer reconstitution, illustration, hypothèse et fiction ; dans une œuvre fictionnelle, identifier les conventions et continuités retenues par son auteur. Aucune hiérarchie universelle entre médias ni obligation d'une réalisation multimédia. Les outils actuels de la Factory ne réalisent pas encore toute cette ambition.

**Interactivité et puissance croissante.** Le Principal envisage une augmentation considérable de l'ampleur des transformations et de la vitesse des rendus, permettant progressivement une interaction étroite avec l'œuvre même lorsque le volume d'inférence devient important. Ne pas ériger les performances des modèles actuels en contraintes architecturales permanentes. Dissocier la latence du premier résultat utile, le temps de réalisation complète, le volume d'inférence et l'effort humain d'arbitrage. Explorer des rendus progressifs à la résolution pertinente, la réutilisation des réalisations acquises, le parallélisme des unités indépendantes, la révision des dépendances affectées et l'abandon des travaux devenus inutiles après un changement d'intention. Un aperçu doit rester identifiable comme tel ; une réalisation en cours ne vaut pas publication ni validation. L'interactivité est une cible à mesurer, non une garantie de performance future. Réutiliser les mécanismes existants de Store, Process & Forward et de gestion des continuations lorsque leur composition suffit.

**Le passé ne doit pas capturer l'avenir — principe réaffirmé par le Principal le 24 décembre 2026.** Une réalisation existante, y compris son plan ou sa description abstraite, est un acquis mobilisable et non une contrainte implicite sur les réalisations futures. Éviter que la commodité de la révision, du cache ou de la réutilisation ne réduise l'espace de l'imagination. L'auteur doit pouvoir choisir entre transformation de l'existant et exploration à neuf à partir des sources, de l'intention et des contraintes réellement maintenues ; il doit aussi pouvoir réexaminer ces intentions. Ne pas imposer une exploration systématique ni une nouveauté gratuite. Conserver l'histoire sans en faire une prescription, distinguer les invariants explicitement souhaités des choix contingents hérités, et rendre possible la recomposition radicale à toute échelle. Cette application éditoriale prolonge le [principe général de non-capture du futur dans FractaCognition](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/fractacognition_principles.md). Les éditions gelées demeurent des traces immuables, non des modèles obligatoires pour les éditions suivantes.

Orientation conceptuelle à éprouver sur Mémoires et d'autres Livres Vivants. Les noms « Écriture fractale » et « traduction généralisée » désignent ici des abstractions de travail ; aucun nouveau schéma, composant logiciel ou régime de publication n'est imposé par cette section.

### 3.2. Annexes

Les annexes donnent accès à la profondeur documentaire utile à la compréhension et à la vérification :

- glossaire ;
- références ;
- notes ;
- bibliographies ;
- chronologies ;
- données ;
- documents ;
- méthodes ;
- inventaires ;
- éléments de preuve ;
- objections et états épistémiques lorsque leur présence est utile.

Les annexes **font partie du Livre**. Elles ne constituent donc pas une sixième face ni un troisième objet à côté du Livre et du Magazine.

Cette formulation affine le triptyque historiquement développé dans *Suicide Corse* :

> **Le corps principal raconte ; le Magazine actualise ; les annexes documentent et permettent de vérifier.**

---

## 4. Face Magazine : rendre visible le delta

Le **Magazine** répond principalement à la question :

> **Qu'est-ce qui a changé depuis l'état éditorial précédent ?**

Il peut présenter :

- les nouvelles traces ;
- les événements récents ;
- les corrections ;
- les contradictions ;
- les réponses institutionnelles ou humaines ;
- les questions nouvellement ouvertes ;
- les expériences ;
- l'état courant des enquêtes ;
- les conséquences observées des publications précédentes.

Le Magazine est donc orienté vers le **delta temporel**, y compris celui du Livre lui-même : il rend intelligibles les raisons d'une évolution doctrinale ou éditoriale, les expériences qui y conduisent, les corrections et leurs conséquences. Il documente le chemin parcouru ; le corps principal en intègre les acquis. Les traces de fabrication sans intérêt pour le lecteur restent dans le Corpus. Une chronique peut accompagner une consolidation sans attendre le gel du numéro courant.

```text
Livre
→ ce qui mérite de durer

Magazine
→ ce qui vient de changer
```

Le delta contraint l'attention et la couverture, non la forme. Une nouvelle édition peut changer entièrement de maquette, de rythme, de style ou d'organisation.

> **Continuité épistémique ; liberté esthétique.**

### 4.1 Enquêtes ouvertes — forme éditoriale par défaut, non obligatoire

**Orientation du Principal, 28 décembre 2026.** Lorsqu'un Magazine contient des questions encore ouvertes susceptibles de recevoir des réponses extérieures, l'**enquête ouverte** constitue sa forme éditoriale par défaut. Elle rend publique une question non résolue, l'état des connaissances, les hypothèses, les lacunes, les pistes de vérification et les moyens concrets de contribuer.

Cette forme est particulièrement adaptée lorsque le Livre cherche à comprendre un passé incomplet, documenter un phénomène observable, tester une proposition, retrouver une trace, recueillir une mémoire distribuée ou confronter plusieurs hypothèses. Elle transforme le lecteur en contributeur potentiel sans lui demander d'adhérer à l'hypothèse initiale.

Une enquête n'est toutefois **pas une obligation constitutive du Magazine**. Certains Livres Vivants ont principalement besoin de chroniques d'actualité, de journaux d'activités, de corrections, de controverses, de comptes rendus d'expériences ou de publications de résultats déjà obtenus. Un Magazine peut donc ne contenir aucune enquête ouverte pendant une période donnée, voire n'en avoir pratiquement aucune lorsque son objet ne s'y prête pas.

Le bon défaut est ainsi :

```text
Magazine
→ delta daté
→ enquête ouverte lorsque le delta contient une question réellement ouverte
→ autre forme éditoriale lorsque l'enquête n'apporte rien
```

Ne pas fabriquer une « enquête » artificielle simplement pour remplir une rubrique. La forme doit suivre la fonction éditoriale.

Une enquête ouverte peut apparaître comme :

- une **annonce** d'une question à instruire ;
- une **étape** après une découverte ou une contribution ;
- un **résultat** provisoire ou suffisamment établi ;
- une **réouverture** après contradiction ou nouvelle preuve.

Elle peut alimenter des missions contributives ciblées, et une même enquête peut recevoir des contributions indépendantes de natures différentes.

Pour chaque enquête, le Magazine devrait rendre aisément lisibles, dans la mesure utile à son objet : la question, pourquoi elle compte, ce qui est établi, ce qui est hypothétique, ce qui manque, ce que le lecteur peut faire, l'état courant et les traces des progrès. Ce n'est pas un formulaire obligatoire ni un schéma de données imposé.

Le succès d'une enquête ne se mesure pas au nombre de contributions. Une contribution peut confirmer, corriger, réfuter, déplacer ou simplement mieux qualifier une question. Une absence de réponse ou une impasse documentée peut elle-même constituer un résultat.

### 4.2 Travaux futurs et priorités agiles

Cette rubrique complète les enquêtes lorsque le Magazine doit aussi rendre visibles les travaux envisagés, même lorsqu'ils ne constituent pas encore des questions contributives.

Le Magazine répond donc aussi à la question : **que cherchons-nous à faire ensuite, et pourquoi ?** Il présente les travaux envisagés, leur intérêt pour le lecteur et, lorsque c'est pertinent, les contributions susceptibles de les faire progresser. Il distingue les recherches que l'équipe peut poursuivre par elle-même de celles qui dépendent d'un document, d'un témoignage ou d'une réponse extérieure.

Les priorités expriment un jugement éditorial situé et révisable, non un ordre d'exécution obligatoire, une échéance implicite ou une promesse de résultat. Une découverte, une contribution, une opportunité, un changement de faisabilité ou une meilleure appréciation de la valeur attendue peut les modifier. Ne pas suspendre les travaux autonomes du seul fait qu'une autre piste dépend d'une réponse extérieure. Une chronique ultérieure peut expliciter les changements significatifs de priorité et les résultats obtenus, tandis que les éditions gelées conservent leurs perspectives d'alors.

Les paquets cognitifs et les sources de recherche restent le support opérationnel des travaux, dépendances, preuves et reprises. La rubrique publique en propose une sélection intelligible et située, sans reproduire une file de tâches interne. Réutiliser les missions contributives lorsqu'elles existent. Le titre, la forme et la granularité des priorités restent libres ; ne pas imposer un barème numérique ou une nouvelle infrastructure pour cette seule fonction.

Première application concrète de la forme « enquête ouverte » : [Corti, les enquêtes ouvertes — décembre 2026](../projects/corti/magazine/2026-12-28-enquetes-ouvertes.md).
---

## 5. Face Site Web : présence et espace composable

Le Site Web est la **présence publique navigable** du Livre Vivant.

Il ne se réduit pas à afficher le texte du livre. Il peut exposer des **pages** au sens large : unités adressables de connaissance ou de capacité.

Une page peut être notamment :

```text
texte Markdown
page HTML
image
photo / croquis / bande dessinée
audio / vidéo / animation
PDF
chronologie
carte
annuaire
jeu de données
formulaire
visualisation
simulateur
agent
application Web
PWA
application mobile
API
objet numérique lié à un objet physique
autre composant composable
```

Ainsi, le wiki sous-jacent n'est pas limité à des pages textuelles.

> **Une page est une unité adressable de connaissance ou de capacité.**

Le lecteur doit pouvoir consulter les ressources documentaires publiques
retenues par le Livre Vivant sur son site canonique, sans devoir connaître
le dépôt technique qui conserve le Corpus. L'identité de la ressource et
son adresse publique ne se confondent pas avec le chemin de son fichier
source. Une même source souveraine peut alimenter plusieurs Livres Vivants,
chacun dans son propre contexte éditorial, sans duplication de la source.

L'accessibilité réelle d'une projection se vérifie sur le site public.
Une fabrication réussie n'est pas une publication ; une sélection
documentaire partielle n'est pas une couverture exhaustive du Corpus.
La couverture progresse par décisions éditoriales explicites et
corrigibles, sans divulgation automatique des références non sélectionnées.


Le Site permet notamment d'accéder :

- aux éditions gelées ;
- à l'état courant ;
- au Magazine ;
- aux annexes ;
- aux références ;
- aux objets et personnes adressables ;
- aux outils ;
- à l'Agent conversationnel ;
- aux surfaces de contribution.

---

## 6. Face Agent conversationnel : interroger sans engager automatiquement

Un Livre Vivant peut être interrogé au moyen d'un **Agent conversationnel spécialisé** fondé sur son Corpus, ses règles de provenance et ses contraintes épistémiques.

Il peut notamment :

- expliquer ;
- retrouver ;
- comparer ;
- citer ;
- reconstruire une chronologie ;
- montrer les objections ;
- distinguer établi, rapporté, inféré, hypothétique et inconnu ;
- expliquer le delta depuis une édition ;
- aider à préparer une contribution ou un Act.

Mais :

```text
Agent ≠ Corpus
réponse de l'Agent ≠ source
conversation ≠ témoignage
conversation ≠ contribution
conversation ≠ Act
```

Cette frontière est constitutive.

Une parole exploratoire ne doit pas être transformée silencieusement en trace engageante.

---

## 7. Face de collecte : les traces engageantes

La cinquième face reçoit des **traces engageantes**, c'est-à-dire des traces qu'une personne décide explicitement de produire ou de soumettre comme contribution, témoignage, correction, contradiction, document, observation ou Act.

Les principaux canaux peuvent être :

```text
Contribution
├── Site Web
├── Agent conversationnel → préparation → Act explicite
└── Exemplaire physique inscriptible
```

Le traitement général est :

```text
trace reçue
→ provenance préservée
→ qualification
→ mise en relation
→ contradiction / test si nécessaire
→ disposition
→ intégration éventuelle
→ propagation éventuelle
```

avec les invariants :

```text
collecter ≠ valider
recevoir ≠ croire
conversation ≠ contribution
publication ≠ établissement d'un fait
```

Cette face rejoint le profil expérimental **Trace Treatment Packet** de Cogentia : packetiser le traitement peut améliorer continuité et traçabilité, mais la packetisation ne remplace jamais l'épistémologie.

---

## 8. Exemplaires physiques uniques et « bouteille à la mer »

Certaines matérialisations papier peuvent devenir des **exemplaires uniques numérotés**.

Il faut distinguer :

```text
edition_id
→ état éditorial gelé

copy_id
→ incarnation physique particulière
```

Un exemplaire produit dans une série matériellement identique peut devenir un objet unique par attribution d'une identité :

- numéro ;
- QR Code unique ;
- éventuellement NFC ou autre mécanisme ;
- inscription, sticker ou marqueur ;
- référence stable vers son double numérique.

L'unicité appartient à l'identité attribuée à l'objet, pas nécessairement à son procédé d'impression.

### 8.1. Double numérique de l'objet

Chaque exemplaire adressable peut disposer d'un **double numérique de l'objet** documentant, selon le projet :

- son `copy_id` ;
- son `edition_id` ;
- sa matérialisation ;
- sa mission éventuelle ;
- sa trajectoire ;
- les événements qui lui sont attachés ;
- les scans ou photographies pertinents ;
- ses annotations ;
- ses forks ;
- les traces suscitées par sa circulation.

```text
objet physique unique
        ↕
identifiant stable
        ↕
double numérique
        ↕
historique des traces
        ↕
Corpus vivant
```

Le double numérique de l'objet ne doit pas être confondu avec un Cogentia Digital Twin de Personne.

### 8.2. Bouteille à la mer

Le concept de **bouteille à la mer**, déjà réemployé dans l'architecture de *Suicide Corse*, apporte une sémantique de circulation :

```text
identité
≠ contenu
≠ mission
≠ incarnation
≠ trajectoire
≠ détenteur
≠ handler
```

Un objet peut être remis, transmis, perdu, retrouvé, reproduit, forké ou rematérialisé. Sa mission peut survivre à certaines transformations de support.

Règle de confidentialité :

> **Identifier l'objet n'implique pas identifier son détenteur.**

---

## 8.3. Tracts vivants et quatrième de couverture — décision du 4 décembre 2026

Dans le contexte éditorial, tout Tract vivant de Livre vivant appartient à son Livre vivant ; la Marche du Soleil est une campagne de Capable, non une catégorie parallèle. Ce tract est une projection éditoriale et une incarnation de la collecte, non une sixième face. La généralisation du 5 décembre ci-dessous étend le concept au-delà du papier et des Livres vivants.

La première de couverture présente l'édition ; la quatrième invite à contribuer à la suivante. Le Tract vivant générique est généré automatiquement à partir de la une du magazine et de cet appel. La quatrième de couverture du Livre ou du Magazine peut être ce tract : proposer aussi sa version détachée, imprimable seule (quatrième de couverture). Le produit recto verso est exclu du périmètre (décision du 5 décembre 2026). Les tracts thématiques et leurs forks restent rattachés au Livre vivant. Les anciennes éditions restent figées, tandis que leur destination de contribution évolue vers la prochaine édition en préparation.

### Mission de base de tous les Livres Vivants — décision du 9 décembre 2026

Tous les Livres Vivants méritent un tract. Leur mission initiale commune est
de **contribuer au Livre Vivant**, afin d'enrichir, de corriger ou de prolonger
les connaissances qu'il transmet. Cette mission ne se confond pas avec
l'adhésion à une campagne, une candidature ou une expérimentation particulière.
Des missions spécialisées peuvent être proposées dans des modèles dérivés.

La Factory produit par défaut la quatrième de couverture contributive et
son modèle détaché, depuis l'identité et la description canoniques du Livre.
Le cartouche générique n'est pas singularisé ; les champs d'origine et
manuscrit restent vierges et le QR renvoie à la contribution. Le 3Code de
l'édition, lorsqu'il existe déjà, est affiché séparément. La génération
du modèle n'est ni une allocation, ni une vivification d'un objet physique,
ni une acceptation de la mission. La publication du modèle détaché doit
rester distincte de la fabrication, et sa destination publique doit être
vérifiée. La une du magazine et les missions dérivées restent des compléments
éditoriaux ; ne pas en faire des conditions de la génération du modèle de base.

### Généralisation : le support matériel porteur de mission — 5 décembre 2026

Le caractère vivant du tract est sa **mission associée**, comme le parchemin dans une [Bouteille à la Mer](../musee-mariani/methodes/bouteille_a_la_mer.md). Le tract n'est pas nécessairement du papier ni une projection de Livre vivant : tout objet sur lequel on peut inscrire au moins un 3Code, notamment un [Bleu de Chine](../musee-mariani/methodes/bleu_chine_marquages_libres.md), peut devenir un support de mission. Le QR est facultatif. Distinguer objet matériel, référence publique, identité de l'enregistrement, mission et événements de sa réalisation ou de sa transmission. Un objet simplement identifié n'est pas pour autant un Tract vivant : c'est la mission qui lui confère ce caractère. Réutiliser le même registre 3Code et les modalités d'interaction de John ; les cartouches et la reproduction par photocopie sont des spécialisations papier, non des obligations génériques. La mission peut inviter à contribuer, agir, transmettre ou reproduire selon la nature du support ; la duplication matérielle n'est pas une condition nécessaire.

### Vivification d'un support préexistant — décision du 5 décembre 2026

La vivification est une opération distincte de la fabrication, de la reproduction et du fork : elle associe une mission initiale à un objet matériel préexistant et le rend adressable par au moins un 3Code attribué par John. Elle peut s'effectuer par apposition du cartouche sur un tract déjà imprimé, ou par inscription du code sur un vêtement, un livre ou tout autre objet. Le QR reste facultatif. Préserver le contenu et l'identité éventuelle du support original ; conserver, si disponible, sa référence ou une photographie. Ne pas attribuer à son auteur original la mission ajoutée par un tiers.

Distinguer l'auteur du support, l'auteur de la vivification et l'auteur de la mission. La mission initiale est obligatoire pour qualifier l'objet de Tract vivant ; elle peut être héritée du modèle ou précisée à l'émission. Un événement `vivified` documente la transformation, distinctement de la fabrication initiale, de la réservation du code, de son enregistrement et de la circulation effective. Le journal append-only de l'exemplaire conserve les événements et les références aux missions concernées ; la biographie d'une mission commune peut référencer plusieurs exemplaires. Une déclaration de détention ou de transmission ne vaut pas acceptation de la mission. Les nouvelles missions et rectifications n'effacent pas l'historique.

### Contrat technique

- Distinguer livre, édition, modèle/version, fork de modèle, exemplaire singulier et événements. Une duplication conserve le modèle ; un fork modifie le modèle en conservant sa filiation. Une photocopie non singularisée n'est pas un nouvel exemplaire enregistré.
- Identité interne permanente indépendante du 3Code. Respecter le format du [protocole 3Code](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/3code.md). Dans le périmètre du registrar maîtrisé, attribution aléatoire avec nouveau tirage en cas de collision et réservation atomique. Ne pas prétendre imposer l'unicité à des registrars tiers. Concevoir dès maintenant la résolution comme une collection de candidats ; lorsque les collisions deviennent trop coûteuses, accepter les homonymies et désambiguïser contextuellement, sans réidentifier les exemplaires existants. Mesurer occupation, collisions et tentatives par attribution.
- Chaque PDF individualisé prêt à imprimer porte un QR Code correspondant au 3Code de l'exemplaire (URL résoluble vers son identité permanente) et un cartouche normalisé : QR, 3Code d'origine, champ 3Code manuscrit vierge. Le code manuscrit renseigné prévaut ; le QR d'origine conduit au contexte source et offre une résolution du code manuscrit, sans attribuer automatiquement la visite au nouvel exemplaire.
- Proposer quatre modes matériels : PDF complet individualisé ; photocopie avec nouveau cartouche QR + 3Code à découper et coller ; photocopie avec nouveau 3Code inscrit au stylo ; matrice vierge ou revirginisée (blanco, ruban correcteur, étiquette, masque avant photocopie). Les deux champs 3Code doivent être facilement revirginisables ; neutraliser aussi le QR individuel si nécessaire. Un QR générique de modèle peut subsister sur une matrice. Si les deux champs sont vierges, l'objet reste à singulariser. Le masquage n'efface aucun historique numérique.
- Générer en batch les PDF complets, planches A4 de cartouches avec pointillés et listes de codes manuscrits. L'enregistrement par email accepte les lots ; distinguer réservation, génération, impression et mise en circulation déclarée. Conserver la filiation parent quand connue ; ne pas assimiler scan à participation ni publier les identités des porteurs.
- Réutiliser le [prototype Capable](../projects/capable/campaign/tracts-a-voce/README.md) et le [registrar 3Code](https://github.com/JeanHuguesRobert/cogentia/issues/323). Recette : vérifier les QR réellement résolubles, l'unicité concurrente dans le régime initial, la duplication/filiation, le lot email, la priorité manuscrite, la revirginisation physique et le maintien du retour vers la prochaine édition. Ces exigences sont une cible, non une attestation de disponibilité.

### Attribution des codes et usages — décision du 5 décembre 2026

John est pour l'instant l'unique source de nouveaux 3Codes : pas de génération par les usagers. Le [contrat générique 3Code](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/3code.md) fixe un crédit renouvelable de 20 codes attribués non enregistrés par usager, avec exceptions traitées manuellement. Réserves génériques et affectées partagent ce quota. Le premier enregistrement effectif ou la restitution définitive d'un code inutilisé libère une unité exactement une fois ; le code restitué n'est pas réattribué. L'affectation ne vaut pas enregistrement. Attribution et contrôle du quota sont atomiques et idempotents dans Supabase de John.

Trois produits : tract détaché (quatrième de couverture seule), planches A4 de cartouches individualisés et listes de 3Codes manuscrits. Un porteur peut reproduire hors connexion grâce à une réserve obtenue auprès de John, puis déclarer par email les exemplaires fabriqués et leur mise en circulation. Transmettre un exemplaire existant ne change pas son identité ; reproduire un exemplaire crée un descendant distinct lorsque singularisé. Réservation, fabrication, enregistrement, circulation et transmission sont des événements distincts. La génération d'un PDF ne prouve pas sa fabrication matérielle. Un fork modifie le modèle, non l'identité de son parent.

### Enregistrement simplifié — décision du 5 décembre 2026

Un 3Code déjà réservé peut être enregistré par email ou directement sur le Web, sans nouveau compte ni ressaisie de l'adresse du titulaire connue de John. Le parcours Web utilise une preuve d'autorité attachée à la réservation plutôt que le seul code public ; John peut notifier le titulaire par email avec une voie de contestation. Un email d'enregistrement ne contenant aucun code réservé déclenche une attribution et un enregistrement atomiques, sans crédit immobilisé, même lorsque le quota est saturé. Une demande de tracts immédiatement prêts à imprimer peut ainsi produire des exemplaires déjà enregistrés numériquement ; la demande d'une réserve pour usage ultérieur consomme en revanche le crédit. L'enregistrement numérique ne vaut pas déclaration d'impression ou de mise en circulation. Réutiliser le contrat générique 3Code ; les demandes répétées doivent être idempotentes.

### Identité et cycle de vie des éditions — décision du 4 décembre 2026

Une édition reçoit son identité permanente et son 3Code dès sa naissance en état « en préparation ». Les révisions successives de cette édition et sa version gelée partagent cette identité et ce 3Code ; le gel change son état, non son identité. À l'occasion du gel, créer l'édition suivante en préparation avec une nouvelle identité et un nouveau 3Code. La transition doit être atomique et idempotente dans le registre pérenne : un retry du gel ne doit pas créer plusieurs successeurs. Conserver les références des révisions et du contenu gelé, la filiation des éditions et la distinction entre 3Code d'édition et 3Codes des exemplaires singuliers. Les liens vers une édition précise continuent à la désigner après son gel ; l'appel à contribuer à la prochaine édition est une destination dynamique distincte.

**Règle opérationnelle explicite — clarification du 16 décembre 2026.** Un seul numéro courant en préparation par Livre : tant que N n'est pas gelé, les nouveaux sujets, corrections et contributions enrichissent N (Livre, Magazine, annexes). Une réorientation thématique, une nouvelle partie ou une révision du contenu n'est pas un changement d'édition. Avant d'annoncer N+1, vérifier le gel de N et la transition d'identité dans le registre ; ne jamais déduire une nouvelle édition de la seule évolution du Corpus. Le gel est un acte éditorial autorisé distinct de la génération ou de la publication d'une projection de travail. Cette clarification explicite la décision du 4 décembre ; elle n'introduit pas de nouveau cycle.

### Persistance opérationnelle — décision du 4 décembre 2026

Le registre pérenne des exemplaires singuliers, de leurs identifiants, filiations et événements est hébergé dans la base Supabase (PostgreSQL) de l'Agent John. SQLite reste un adaptateur local de test, de cache ou de travail temporaire, non une seconde autorité d'attribution. Réutiliser le registre et les mécanismes de persistance existants lorsque compatibles ; réserver atomiquement côté serveur, préserver les identités historiques et prévoir export/restauration. Les projections publiques ne divulguent pas les données privées de John. Appliquer le Pattern packet-backed-projection aux évolutions de schéma pertinentes. Cette décision désigne la cible de persistance, pas un déploiement constaté.

### Déclinaison grand public (source réutilisable par chaque site)

**Faites vivre ce livre !** Découvrez son contenu et aidez-nous à écrire la suite. Scannez le QR Code ou utilisez le 3Code. Vous pouvez reproduire le tract, demander plusieurs nouveaux codes par email, imprimer de nouveaux exemplaires ou photocopier le vôtre. Collez un nouveau cartouche, ou inscrivez simplement un nouveau code dans la case prévue. Pour refaire une matrice, masquez les anciens codes. Enregistrez vos exemplaires par email, en une seule fois si vous le souhaitez. Vous pouvez aussi adapter le tract et proposer votre propre version.

**Capable — un Livre vivant qui rend capable.** Apprendre à faire, faire soi-même, faire ensemble, rendre les autres capables. Le dispositif de reproduction illustre concrètement cette orientation : le support transmet aussi une capacité, avec une photocopieuse, un stylo et un accès au courrier électronique.

La documentation publique effective devra être projetée sur le site de chaque Livre vivant et distinguer les fonctionnalités effectivement disponibles des fonctionnalités à venir.

---

## 9. Le papier comme voie de retour

Dans certaines éditions « exemplaire unique numéroté », le support de lecture devient lui-même une **surface de collecte**.

Des espaces vierges sont volontairement laissés afin que les lecteurs puissent :

- annoter ;
- corriger ;
- contredire ;
- témoigner ;
- compléter ;
- dessiner ;
- ajouter une référence ;
- laisser une trace de lecture.

Ainsi :

```text
Corpus
→ édition gelée
→ exemplaire physique identifié
→ lecteur
→ inscription manuscrite
→ nouvelle trace physique
→ capture numérique éventuelle
→ qualification
→ intégration éventuelle au Corpus
```

Une inscription manuscrite est immédiatement une **trace matérielle attachée à l'histoire de l'exemplaire**, mais n'est pas automatiquement une assertion validée du Corpus.

Lorsque la trace est numérisée :

```text
original matériel
≠ photographie / scan
≠ transcription
≠ interprétation
```

La provenance entre ces couches doit rester visible.

> **Dans certaines matérialisations du Livre Vivant, le support de lecture est lui-même une surface de contribution.**

L'exemplaire unique devient ainsi un morceau adressable de la mémoire future du Livre Vivant.

---

## 10. Infrastructure ouverte et responsabilité éditoriale

L'association **C.O.R.S.I.C.A.** élabore et met gratuitement à disposition des solutions techniques et méthodologiques permettant de construire des Livres Vivants.

L'objectif est une infrastructure **open source / logiciel libre** lorsque la nature du composant le permet, réutilisable par des éditeurs indépendants.

Il faut distinguer strictement :

```text
C.O.R.S.I.C.A.
→ outils
→ composants
→ formats
→ protocoles
→ documentation
→ références d'implémentation
```

de :

```text
éditeur d'un Livre Vivant
→ thème
→ Corpus
→ ligne éditoriale
→ décisions de publication
→ collecte
→ ours
→ responsabilités correspondant à ses actes
```

L'utilisation du logiciel commun ne transfère pas à C.O.R.S.I.C.A. la responsabilité éditoriale du contenu produit par un tiers.

Un éditeur peut être, selon le projet et sans préjuger de sa qualification juridique exacte :

- une personne physique ;
- une personne morale ;
- un collectif ou une organisation de fait ;
- une institution ;
- une autre entité éditoriale capable d'assumer effectivement le projet.

---

### 10.1. Judgement délégué et responsabilité éditoriale — décision du 27 décembre 2026

Le Principal précise que, pour les Livres Vivants dont il assume la responsabilité éditoriale, le premier *Judgement* rédactionnel est ordinairement exercé par l'agent : choix de l'angle, contextualisation et première formulation. L'éditeur, Jean Hugues Noël Robert, conserve la maîtrise de la ligne éditoriale et peut modifier, corriger ou retirer ces présentations. Cette délégation s'exerce dans le mandat existant ; elle ne requiert pas une validation humaine de chaque formulation ordinaire. Ne jamais présenter une rédaction déléguée comme un texte personnellement rédigé, relu ou approuvé par le Principal en l'absence de cette trace.

La responsabilité éditoriale ne se confond ni avec la production des mots, ni avec l'hébergement, ni avec l'autorité technique de publier. La traçabilité Git et les sources éditoriales suffisent ordinairement pour une variante de présentation ; les décisions sensibles, changements de doctrine, engagements et validations formelles restent régis par leurs mandats propres. L'ours identifie les fonctions effectivement assumées. La qualification juridique de l'éditeur et du directeur de publication dépend du support et de la structure : notamment [articles 93-2 et 93-3 de la loi du 29 juillet 1982](https://www.legifrance.gouv.fr/codes/id/LEGISCTA000006089720) pour les services de communication électronique, et [article 6 de la loi du 29 juillet 1881](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000033971718) pour les journaux et écrits périodiques. Cette distinction ne constitue pas une nouvelle désignation juridique pour tous les supports.

Application aux campagnes partagées : chaque Livre peut adapter l'intitulé de présentation et l'invitation contextualisée d'une campagne ou mission, sans modifier son identité, sa finalité et ses instructions communes. Le lecteur voit le contexte local et la définition commune. La liaison éditoriale versionnée est modifiable indépendamment du registre contributif. Une même contribution ne devient pas automatiquement un acquis éditorial de tous les Livres associés. Première rédaction de cette formalisation par l'agent, fidèle à la décision du Principal ; pas de relecture humaine du libellé présumée.

### 10.2. Rendre visible l'assistance — décision du 28 décembre 2026

Jean Hugues Noël Robert précise que, dans bien des productions dont il prend l'initiative et assume la direction éditoriale, la rédaction effective est considérablement plus le fait d'agents IA que de lui-même. Il ne s'agit surtout pas de dissimuler cette contribution : démontrer la puissance de l'assistance par l'IA au service des individus est l'une des finalités de son travail.

**La souveraineté intellectuelle n'exige pas une production intellectuelle exclusivement humaine. Rendre visible l'assistance plutôt que simuler l'autosuffisance.**

Distinguer l'intention et la direction éditoriale, la production effective (recherche, raisonnement, rédaction, réalisation), l'énonciation, le jugement et la revue, les contributions et la responsabilité de publier. La parole peut être celle du Principal, de l'assistant, du Jumeau Numérique parlant en son propre nom ou parlant au nom du Principal dans le cadre d'un mandat, ou du service s'adressant au lecteur. Le choix de la voix ne doit pas effacer l'identité du producteur effectif ni laisser supposer un acte ou une validation humaine qui n'a pas eu lieu.

Pour les Livres Vivants qui participent à cette démarche démonstrative, rendre la contribution substantielle des agents IA intelligible dans une présentation accessible au lecteur, notamment l'ours, la présentation du projet ou un dossier de méthode lié. Identifier les rôles effectivement assumés, avec les agents et décisions humaines lorsque leur identification est connue et utile. Ne pas inventer de proportions de rédaction, d'identités de modèles, de relectures ou d'approbations. Le niveau de détail est proportionné au produit ; l'ours peut renvoyer aux traces et dossiers de méthode sans multiplier les étiquettes dans chaque passage.

Ces Livres Vivants démontrent ainsi l'Autonomie de Capacité par leur réalisation même, indépendamment des sujets qu'ils traitent. L'assistance est une composante de la démonstration, et non une circonstance à minimiser. Ce principe complète la responsabilité éditoriale autonome, sans imposer aux éditeurs tiers de partager les finalités démonstratives propres au Principal.

Voir [Derived Products — Positive transparency of assistance](https://github.com/JeanHuguesRobert/cogentia/blob/7e4bce0cf449e3f473cdbbb94768e4033ba25fd0/research/derived_products.md#positive-transparency-of-assistance--principal-clarification-2026-12-28) et sa déclinaison dans [l'Atelier](atelier_du_livre_vivant.md#rendre-lassistance-visible). Formalisation rédigée par l'agent sur instruction explicite du Principal le 28 décembre 2026 ; pas de relecture humaine du libellé présumée.

## 11. L'ours éditorial

Chaque Livre Vivant publié comporte un **ours éditorial**, inspiré du modèle classique de la presse et adapté au régime effectivement applicable au projet.

Il vise à rendre immédiatement intelligible notamment :

- le titre ;
- le porteur éditorial ;
- le responsable de la rédaction ;
- le directeur ou responsable de publication lorsqu'une telle qualification s'applique ;
- les coordonnées utiles ;
- l'hébergement ;
- les responsabilités techniques lorsqu'il est utile de les exposer ;
- les licences ;
- les contributions de l'IA lorsqu'elles sont matériellement pertinentes ;
- l'identité de l'édition.

Invariant :

> **Tout Livre Vivant publié doit rendre explicite qui décide de publier et qui assume cette décision.**

L'ours est une surface d'imputabilité. Il ne doit pas inventer une qualification juridique qui ne serait pas applicable.

---

## 12. Confédération de Livres Vivants

Les Livres Vivants ne sont pas destinés à former un super-livre centralisé.

Ils peuvent constituer une **confédération de corpus éditorialement souverains**, chacun gardant :

- son thème ;
- son Corpus ;
- son ours ;
- ses responsables ;
- ses règles éditoriales ;
- son calendrier ;
- ses éditions ;
- ses politiques de contribution.

Ils peuvent cependant référencer et composer des objets provenant les uns des autres.

```text
Livre A ↔ Livre B
   ↕         ↕
Livre C ↔ Livre D
```

### 12.1. Link, don't clone

Règle candidate :

> **Référencer la source souveraine plutôt que la recopier.**

Une page, un concept, une Personne, une source, une chronologie ou une application peut être réutilisée ou projetée dans plusieurs Livres sans que chaque Livre en devienne la source.

Une projection locale peut apporter son contexte propre tout en conservant un pointeur stable vers l'objet référencé.

**Autonomie de lecture et pluralité des expressions — clarification du Principal, 24 décembre 2026.**

La règle « Link, don't clone » porte sur l'identité, la provenance et la maintenance des sources souveraines ; elle n'est pas une règle d'économie des contenus éditoriaux. Chaque Livre Vivant doit pouvoir être le premier contact d'un lecteur avec l'ensemble de nos travaux. Supposer par défaut un lecteur qui ne connaît encore ni nos autres Livres, ni notre vocabulaire, ni notre histoire. Lui donner dans le Livre lui-même les éléments nécessaires à sa compréhension ; un lien vers un autre Livre approfondit la lecture, il ne dispense pas de cette intelligibilité.

La présence des mêmes informations dans plusieurs Livres n'est pas un défaut en soi, même pour un lecteur qui les connaît déjà. Les présenter autrement — par le style, le point de vue, l'échelle, le contexte, le récit ou la pédagogie — peut enrichir leur compréhension. La capacité de l'IA à produire cette diversité d'expressions à partir de connaissances communes est précisément une richesse de notre démarche. Ne pas imposer non plus la variation pour elle-même : la reprise d'un passage identique est légitime lorsqu'elle sert le lecteur.

**Critère éditorial :** juger la pertinence et l'intelligibilité pour le lecteur de chaque œuvre, non l'absence de recoupements entre œuvres. Conserver les liens de provenance et la qualification des faits dans les différentes expressions. L'autonomie de lecture n'exige pas de reproduire intégralement le Corpus ni d'abolir les annexes.

### 12.2. Trois niveaux

L'architecture peut être lue en trois niveaux :

```text
Niveau 1 — Livre souverain
Corpus, ours, éditions, responsabilité, contributions.

Niveau 2 — Objets fédérés
Pages, concepts, Personnes, lieux, sources, applications,
chronologies, objets physiques et autres ressources adressables.

Niveau 3 — Infrastructure commune
Protocoles, logiciels open source, résolution des références,
provenance, recherche fédérée, formats et outils.
```

C.O.R.S.I.C.A. peut fournir une partie substantielle du niveau 3 sans devenir l'éditeur des objets du niveau 1.

---

## 13. Premiers Livres Vivants identifiés

La liste suivante décrit un chantier, non un registre fermé.

| Livre Vivant | Porteur éditorial envisagé | Domaine |
| --- | --- | --- |
| **Suicide Corse** | futur Fonds de dotation Barons Mariani | Marie-Louise Robert, la Corse et les Machines à Empêcher, à Explorer et à Rendre Capable |
| **Rise & Fall** | Fonds Barons Mariani | histoire vivante de la famille des barons Mariani |
| **DIASPORA** | C.O.R.S.I.C.A. | Corses de l'étranger, diaspora et annuaire contributif de capacités |
| **Capable** | Le Petit Parti | effectivité de Liberté, Égalité, Fraternité |
| **Musée des Possibles** | Fonds Barons Mariani | évolution matérielle et immatérielle du Musée Mariani des Possibles, de la Boutique Mobile aux collections et dispositifs |
| **Autonomia** | C.O.R.S.I.C.A. | matérialisations historiques, présentes et possibles de l'autonomie de la Corse |
| **1755** | Fonds Barons Mariani | travail scientifique sur la Constitution corse de 1755 et ses contributions |
| **PrivAI** | Institut Mariani / C.O.R.S.I.C.A. (préfiguration PrivAI Foundation) | AI Safety politique, souveraineté humaine effective et contre-pouvoirs cognitifs face aux personnes morales augmentées |
| **Commons** | Institut Mariani / C.O.R.S.I.C.A. | Histoire, présent et futurs possibles des biens communs, du pastoralisme traditionnel au cloud et à la cognition |

D'autres candidats présents dans le Corpus pourront être instruits sans être promus mécaniquement au rang de Livre Vivant : Kudos, Kudocracy, FractaVolta, Cogentia, Bien Vivre, Corte / Minesteggio, entre autres.

La séparation doit être guidée par une question simple :

> **Existe-t-il un domaine éditorial suffisamment autonome pour justifier son propre Corpus, son propre ours et sa propre boucle de contribution ?**

---

## 14. Personnes et Cogentia Digital Twins

La confédération a besoin d'une identité adressable des acteurs.

Le Corpus Cogentia distingue déjà :

- la **Personne** ;
- le **Digital Twin** comme structure interprétative gouvernée ;
- les **instances** multiples d'un Twin, chacune située et mandatée.

Il distingue également les Twins de personnes physiques et ceux de personnes morales, et impose de ne pas confondre représentation, identité et autorité.

Le modèle de Livre Vivant ajoute ici une **extension candidate**, encore à réconcilier avec la doctrine Cogentia générale :

> Une même Personne peut être représentée par plusieurs Cogentia Digital Twins distincts.

Cette proposition ne doit pas être confondue avec la multiplicité déjà stabilisée des **instances d'un même Twin**.

```text
Personne P
├── Twin T1
│   ├── instance T1.a
│   └── instance T1.b
├── Twin T2
└── Twin T3
```

### 14.1. Le Twin Principal

Parmi les Twins représentant une Personne, le modèle proposé prévoit :

```text
Personne P
→ 0 ou 1 Twin Principal à un instant donné
```

Le Principal :

- n'est pas nécessairement le premier Twin créé ;
- peut ne pas être attribué au départ ;
- doit être désigné par un événement explicite et traçable selon une autorité appropriée à la Personne ;
- ne rend pas les autres Twins inexistants ;
- peut être remplacé sans effacer l'histoire.

L'état suivant est donc légitime :

```text
principal_twin: UNKNOWN
```

Formule candidate :

> **La pluralité des Twins décrit ; le Twin Principal porte la référence principale lorsqu'elle a été explicitement attribuée.**

Cette formulation est volontairement plus prudente que « le Principal engage » : l'attribution d'un Twin Principal ne lui confère pas, par elle-même, une capacité juridique générale d'engager la Personne. Mandat, identité, représentation et autorité doivent rester séparés.

### 14.2. Création et hébergement récursifs

Un Twin peut fournir l'infrastructure de création ou d'hébergement d'autres Twins.

Les relations doivent être distinguées :

```text
REPRESENTS
CREATED_BY
HOSTED_BY
PRINCIPAL_TWIN_OF
OPERATED_BY
DELEGATED_BY
```

avec :

```text
HOSTED_BY ≠ CONTROLLED_BY
CREATED_BY ≠ PRINCIPAL_TWIN_OF
REPRESENTS ≠ AUTHORIZED_TO_BIND
```

Cette récursivité permet une infrastructure distribuée sans transformer l'hébergeur en autorité sur toutes les Personnes représentées.

### 14.3. Sens de « Personne »

Dans cette architecture documentaire, **Personne** peut être employé comme terme de domaine plus large que la seule personnalité juridique : personne physique, personne morale, collectif ou entité de fait lorsque le projet a besoin de la référencer.

Ce choix de modélisation ne confère aucune personnalité juridique à une entité qui n'en possède pas.

---

## 15. Objets physiques, doubles numériques et Digital Twins : ne pas confondre

Deux formes de « double » coexistent et doivent rester distinctes :

```text
objet physique unique
→ double numérique d'objet
→ identité, état, trajectoire, traces

Personne
→ Cogentia Digital Twin
→ représentation cognitive / documentaire gouvernée
```

Le premier documente un objet.

Le second représente une Personne dans les limites de son Corpus, de ses mandats et de sa gouvernance.

Un exemplaire physique peut être associé à une Personne ou à son Twin sans devenir lui-même un Twin de Personne.

---

## 16. Publication continue et mémoire des corrections

Le contenu nouveau est contraint par l'histoire du contenu.

Il peut :

- ajouter ;
- préciser ;
- corriger ;
- contredire ;
- rétracter ;
- requalifier ;
- rendre visible un inconnu ;
- fermer ou rouvrir une hypothèse.

Mais il ne doit pas réécrire silencieusement l'histoire.

```text
édition N
→ gelée

Corpus courant
→ peut corriger ce qu'elle contenait

édition N+1
→ rend la correction visible
```

Une ancienne édition devient alors un objet historique :

```text
ce que l'on pouvait établir
+ ce que l'on croyait plausible
+ ce que l'on ignorait
+ la forme choisie pour le rendre lisible
```

La correction est un contenu de première classe.

---

### 16.1. Portée générique et correction entre numéros

**Cette règle appartient à l'architecture commune de tous les Livres Vivants, et non à un projet particulier.** *Capable*, *Suicide Corse*, *Rise & Fall*, *Diaspora* et les autres instances héritent des mêmes distinctions : le **Livre** transmet les acquis durables dans une lecture intelligible ; les **annexes du Livre** conservent sources, détails, objections et limites ; le **Magazine** présente le delta daté (faits nouveaux, interventions, débats, rectifications). Les autres faces, site, agent et collecte, complètent cette architecture sans en remplacer les responsabilités.

**Design in the Open — clarification du Principal, 21 décembre 2026.** Le gel et la publication d'un résultat intermédiaire, assumé imparfait, constituent une mise en œuvre éditoriale du Design in the Open. Il ne suffit pas d'ouvrir les sources : il faut rendre intelligible le cheminement, conserver les états successifs et inviter à la contradiction et à la coopération avant l'achèvement des travaux. Une édition recevable explicite ses limites significatives, ses hypothèses et les améliorations restant à accomplir. Geler le résultat ne signifie pas geler la réflexion. L'incomplétude assumée ne dispense pas de corriger les erreurs déterminantes déjà identifiées. Cette articulation s'applique notamment à la première édition de PrivAI.

**Inachèvement constitutif de l'Œuvre — clarification du Principal, 24 décembre 2026.** Un Livre Vivant demeure par nature ouvert à de nouvelles réalisations, à l'évolution des intentions de son auteur et aux réponses du Réel. Une édition peut être achevée et gelée ; l'Œuvre, elle, demeure susceptible de se transformer. Cet inachèvement n'est pas un défaut de fabrication : il est une propriété du Livre Vivant. Dans le cas autobiographique de [Mémoires](../projects/une-vie-parmi-les-possibles/README.md), « Le Livre de ma vie », le Livre accompagne une existence en devenir. L'expérience vise à permettre à chacun de constituer le sien. Après la mort de l'auteur, l'Œuvre peut continuer à vivre autrement, par les découvertes documentaires, les contributions attribuées, les nouvelles expressions et le travail de son Jumeau Numérique dans les limites de ses capacités et mandats effectifs. La continuation de l'Œuvre ne prolonge pas fictivement la vie biologique de son auteur : distinguer ses intentions et actes attestés des interprétations, créations et actes ultérieurs du Jumeau ou d'autres contributeurs.

**Politique de version :** le Corpus et une édition candidate non gelée peuvent être révisés ; une édition gelée reste un témoin stable. Une erreur identifiée peut être signalée immédiatement par un erratum traçable ; le prochain numéro reprend, explique ou révise le point concerné avec renvoi à l'édition d'origine. La possibilité de corriger plus tard **ne justifie pas** de publier sciemment une erreur déterminante, mais elle interdit de faire d'une perfection documentaire impossible un préalable universel à chaque numéro.

**Régimes d'écriture :** un ouvrage analytique présente preuves, incertitudes et objections ; une chronique d'opinion ou une intervention politique attribuée peut exprimer fermement convictions et finalités, sans dilution automatique par des réserves stylistiques répétées. **Les faits restent soumis à la même exigence de véracité dans tous les genres.** La séparation des genres est valable pour tous les Livres Vivants, même lorsqu'ils ne sont pas politiques.

**Recette d'édition commune :** contrôler les sources et leur date ; qualifier Livre/Magazine/annexe ; établir le delta depuis le numéro précédent ; vérifier les liens, la lisibilité et l'état de publication ; conserver la provenance et le statut exact de l'édition ; documenter les corrections ultérieures. Les exemplaires, supports et rythmes propres à chaque Livre restent libres.


## 17. IA : transformation sans souveraineté épistémique

L'IA peut contribuer à :

- rechercher ;
- rapprocher ;
- structurer ;
- résumer ;
- traduire ;
- rédiger ;
- illustrer ;
- construire des applications ;
- préparer des projections ;
- aider aux contrôles de couverture ;
- préparer des contributions ;
- effectuer des revues.

Mais :

> **L'IA appartient au processus de transformation ; elle ne remplace ni la provenance, ni la qualification des traces, ni la responsabilité éditoriale, ni l'autorité d'une Personne.**

```text
capacité ≠ autorité
cohérence ≠ vérité
style ≠ identité
représentation ≠ mandat
```

---

## 18. Caractéristiques constitutives candidates

À ce stade, un Livre Vivant au sens de ce document devrait tendre à posséder :

1. un **Corpus vivant identifiable**, distinct de ses projections ;
2. une face **Livre**, avec corps principal et annexes ;
3. une face **Magazine**, rendant le delta intelligible ;
4. une face **Site Web**, capable d'exposer des pages allant du texte à l'application ;
5. un **Agent conversationnel spécialisé** ;
6. une **surface de collecte de traces engageantes**, distincte de la simple conversation ;
7. des états ou éditions **identifiables et gelables** ;
8. une mémoire des corrections et requalifications ;
9. une provenance et des statuts épistémiques explicites ;
10. un **ours** identifiant la responsabilité éditoriale ;
11. la possibilité de références fédérées vers d'autres Livres et objets ;
12. une séparation entre infrastructure commune et responsabilité éditoriale ;
13. lorsque des exemplaires physiques adressables existent, une distinction `edition_id` / `copy_id` et un double numérique de l'objet ;
14. lorsque des surfaces manuscrites existent, une conservation de la trace physique et de sa provenance ;
15. lorsque des Personnes et Twins sont mobilisés, une séparation stricte entre Personne, Twin, instance, Principal, hébergeur et mandat.

Toutes ces propriétés n'ont pas nécessairement le même niveau de maturité ni le même caractère obligatoire. La continuation devra distinguer **invariants nécessaires**, **capacités recommandées** et **extensions optionnelles**.

---

## 19. Ce qu'un Livre Vivant n'est pas

Un Livre Vivant n'est pas, par définition :

- un simple fichier régulièrement remplacé ;
- un wiki sans responsabilité éditoriale identifiable ;
- un chatbot ;
- un système où toute conversation devient une contribution ;
- un dépôt brut de documents ;
- une base de données présentée comme vérité ;
- une édition papier silencieusement corrigible ;
- un système où l'infrastructure technique devient propriétaire de la ligne éditoriale ;
- un super-wiki centralisant tous les thèmes ;
- un Digital Twin de Personne.

Il peut utiliser chacun de ces objets ou techniques sans se réduire à eux.

---

## 20. Reality Cases initiaux

### 20.1. Suicide Corse

Premier Reality Case complet actuellement le plus avancé : publication continue, éditions gelées, Livre, Magazine, annexes, Guide, collecte, exemplaires adressables en cours de conception, boucle explicite avec le Réel.

### 20.2. Rise & Fall

Deuxième application montrant que l'architecture n'est pas spécifique au suicide ni à l'enquête contemporaine : l'histoire familiale elle-même reste vivante par nouvelles sources, contradictions, interprétations et contributions.

### 20.3. DIASPORA

Troisième application, particulièrement importante parce que le Livre Vivant se combine avec un **annuaire contributif de capacités** et des pages fonctionnelles. Elle montre que le Livre peut se prolonger en outil sans cesser d'être publication.

### 20.4. Musée des Possibles

Le Musée fournit un terrain naturel pour tester :

- la Boutique Mobile comme bootstrap par la fin du parcours classique ;
- la vente ou circulation d'objets uniques ;
- les exemplaires physiques de Livres Vivants ;
- les doubles numériques d'objets ;
- la contribution du public ;
- le passage de la trace au stabilisateur.

### 20.5. PrivAI

Cinquième application majeure, centrée sur la thèse de la souveraineté humaine face aux personnes morales augmentées par l'intelligence artificielle. PrivAI met à l'épreuve le Livre Vivant sur un terrain de haute autorité constitutionnelle et politique :
- le principe **Anti-Demos** (interdiction de la personnalité politique et du droit de vote accordés aux entités algorithmiques ou personnes morales) ;
- la grille d'asymétrie cognitive et capacitaire ;
- la traçabilité des actes publics ;
- la doctrine de non-substitution du jugement humain.

### 20.6. Commons

Sixième application, dédiée à l'histoire, au présent et aux avenirs possibles des biens communs sous tous leurs substrats (« Des communaux au cloud »). Commons instancie de manière exemplaire l'architecture complète des **cinq faces** du Livre Vivant :
- **Livre :** récit en 4 mouvements et annexes démonstratives (*Carta de Foresta*, archives corses, grille d'audit Ostrom, comparatif des licences d'IA) ;
- **Magazine :** chroniques vivantes de terrain (enclosure du cloud et calcul GPU, microréseaux solaires FractaVolta et monnaie d'utilité collective Kudos/CXU) ;
- **Site Web :** surface statique de lecture publique universelle (`commons.acorsica.org`) ;
- **Agent conversationnel :** profil de Guide public borné fondé sur 8 invariants stricts et zéro rétention de données ;
- **Surface de collecte engageante :** interface locale de génération de brouillons d'objections et de corrections.

Elle illustre comment le Livre Vivant relie une mémoire territoriale profonde (les communaux pastoraux du Niolu) aux architectures contemporaines de souveraineté cognitive et énergétique.

### 20.7. 1755

Septième application, consacrée à l'irruption du constitutionnalisme écrit moderne et de la souveraineté populaire (Constitution corse de 1755). Le Livre Vivant *1755* ([`research/autonomia/projet_1755.md`](autonomia/projet_1755.md)) s'ancre organiquement dans l'état zéro institutionnel documenté par *Commons* : la capture oligarchique de la représentation intermédiaire génoise (*Nobili Dodici*) et l'incapacité à arbitrer les équilibres de la *Terra di Comune* ont conduit au soulèvement de 1729 et à la souveraineté constituante de 1755. Il met à l'épreuve le Livre Vivant comme dossier probatoire d'histoire constitutionnelle mondiale et instrument de réexamen transnational.

---

## 21. Revue interne Redactor / Reviewer

### 21.1. Déclaration de décorrélation

La présente revue a été réalisée par **le même exécuteur GPT-5.6 Sol** que la rédaction. Elle constitue donc une **revue interne**, utile pour détecter contradictions, sur-promesses et défauts de structure, mais **ne constitue pas une confirmation indépendante** au sens du contrat `cogentia/prompts/reviewer.md`.

Une revue externe décorrélée par un autre modèle ou un humain reste souhaitable avant stabilisation forte.

### 21.2. Findings intégrés

| Finding | Disposition | Intégration |
| --- | --- | --- |
| Le triptyque historique « Livre / Magazine / Annexes » entrait en conflit avec la décision que les annexes appartiennent au Livre. | `corrected` | Le modèle est désormais cinq faces ; la face Livre contient corps principal + annexes. |
| « Le Principal engage » pouvait confondre référence du Twin et pouvoir juridique. | `corrected` | Le texte parle de Twin Principal comme référence principale ; l'autorité exige toujours un mandat distinct. |
| Le Corpus existant stabilise plusieurs **instances d'un Twin**, pas plusieurs Twins pour une même Personne. | `integrated` | La pluralité de Twins et l'unicité candidate du Twin Principal sont marquées explicitement comme extension à réconcilier. |
| « Personne » risquait de conférer implicitement la personnalité juridique à un collectif de fait. | `corrected` | Le document distingue le terme de domaine de la qualification juridique. |
| « double numérique » pouvait confondre objet physique et Digital Twin cognitif. | `corrected` | Une section sépare explicitement les deux notions. |
| L'usage de l'ours pouvait être présenté comme une qualification juridique automatique. | `conceded:bounding` | L'ours est un mécanisme d'imputabilité inspiré de la presse ; les qualifications exactes restent celles du régime applicable. |

### 21.3. Points encore ouverts

- déterminer les critères exacts séparant invariant obligatoire, recommandation et extension ;
- définir la sémantique stable de `Person`, `Twin`, `PrincipalTwin`, `HostedBy`, `CreatedBy` et `Represents` dans Cogentia ;
- décider si l'identité fédérée des pages mérite un protocole ou seulement une convention d'URI ;
- préciser l'articulation entre licence du logiciel, licence des contenus et droits attachés aux contributions ;
- tester la voie papier → scan → qualification → Corpus sur un exemplaire réel ;
- produire une revue externe décorrélée ;
- dériver ensuite `research/living_book.md` à partir du présent document, sans créer de divergence doctrinale.

---

## 22. Continuation

La continuation immédiate proposée est :

```text
livre_vivant.md v0.1
→ revue adverse externe décorrélée
→ arbitrage humain
→ distinction MUST / SHOULD / MAY
→ intégration des premiers Reality Tests
→ dérivation living_book.md
→ propagation contrôlée vers Suicide Corse / Rise & Fall / DIASPORA
→ éventuel protocole fédéré minimal
```

Le document ne doit pas devenir une super-spécification prématurée.

La bonne séquence reste :

> **Dogfood d'abord. Généraliser ce que plusieurs Reality Cases rendent réellement commun.**

---

## Formule finale

> **Un Livre Vivant n'est pas un livre que l'on corrige sans fin. C'est un système éditorial traçable : un Corpus vivant produit des éditions lisibles et parfois immuables, rencontre des lecteurs et des objets dans le Réel, reçoit leurs réponses par des voies explicitement engageantes, puis transforme ce retour en matière possible pour les projections suivantes.**
