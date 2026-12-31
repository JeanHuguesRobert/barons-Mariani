---
title: "L'Atelier du Livre Vivant"
subtitle: "Guide de conception, de création et d'édition à l'usage des humains et de leurs agents"
description: "Une méthode de création évolutive et multimédia, de l'intention aux réalisations, avec des opérations communes aux humains et aux agents IA."
author: "Agent John — proposition éditoriale issue des orientations de Jean Hugues Noël Robert, baron Mariani"
affiliation: "Institut Mariani / C.O.R.S.I.C.A."
date: "2026-12-24"
last_modified_at: "2026-12-28"
version: "0.1.6"
status: working-paper
language: fr
license: CC BY-SA 4.0
canonical_url: "https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/research/atelier_du_livre_vivant.md"
document_role: derived
document_kind: methodological-guide
visibility: public
lifecycle_state: working
update_policy: UP-DEFAULT-REVIEWED
target_audience:
  - auteurs et éditeurs
  - agents artificiels assistant les auteurs et éditeurs
  - contributeurs et concepteurs d'outils
provenance:
  origin_type: conversation
  origin_repository: "JeanHuguesRobert/barons-Mariani"
  origin_ref: "https://github.com/JeanHuguesRobert/barons-Mariani/issues/185"
  origin_date: "2026-12-24"
  derived_from:
    - "https://github.com/JeanHuguesRobert/barons-Mariani/blob/66c6357e1b2f7f21a00c1300542af2c79b3ac2eb/research/livre_vivant.md"
    - "https://github.com/JeanHuguesRobert/cogentia/blob/e3bd400e5c1edf5ef3efc615f58142efba94ff40/research/intent.md"
    - "https://github.com/JeanHuguesRobert/cogentia/blob/e3bd400e5c1edf5ef3efc615f58142efba94ff40/research/derived_products.md"
    - "https://github.com/JeanHuguesRobert/cogentia/blob/e3bd400e5c1edf5ef3efc615f58142efba94ff40/research/living_book_factory.md"
    - "https://github.com/JeanHuguesRobert/operium/blob/dec4b3eb4ec2f3677b3167015c909868425deee9/docs/living-books-deployment.md"
review:
  status: unreviewed
  reviewed_by: []
---

# L'Atelier du Livre Vivant

*Guide de conception, de création et d'édition à l'usage des humains et de leurs agents.*

Version de travail 0.1.5 — 24 décembre 2026.

## 1. Une œuvre que l'on peut cultiver

Imaginez un livre que vous commencez aujourd'hui et auquel vous revenez demain, non seulement pour ajouter quelques pages, mais pour le remodeler. Vous pourriez le condenser, le développer, en changer le plan, le raconter autrement, le transformer en bande dessinée, en récit sonore, en film ou en expérience interactive. Vous pourriez travailler seul ou avec des collaborateurs, humains et artificiels.

C'est l'ambition du Livre Vivant. Il ne se définit pas par un support, mais par une œuvre reliée à un ensemble vivant de connaissances, à des intentions créatrices, à ses lecteurs et au monde qui lui répond. Il peut s'incarner dans un ouvrage imprimé, une publication numérique ou un ensemble de formes complémentaires.

Un auteur peut achever une édition sans achever son œuvre. L'édition fixe un état ; l'œuvre demeure ouverte. Le passé nourrit l'avenir sans le capturer.

Nous construisons les instruments de cette ambition par étapes. Ce guide expose une méthode utilisable dès maintenant avec un agent conversationnel et des documents ordinaires, ainsi que les capacités que nous voulons progressivement rendre plus effectives. Il est lui-même un produit décliné et évolutif de la [doctrine du Livre Vivant](livre_vivant.md), non une seconde doctrine souveraine.

## 2. Un atelier pour deux sortes de collaborateurs

Ce guide s'adresse autant à la personne qui conçoit l'œuvre qu'aux agents qu'elle mobilise. Une personne peut lire une section, décider et agir ; un agent peut lire la même section, identifier une opération et l'exécuter dans le cadre de son mandat. Nous cherchons une parité de compréhension et d'accès aux capacités, non une identité des responsabilités.

La CAO littéraire est la conception assistée par ordinateur appliquée aux œuvres de l'esprit. L'auteur reste l'auteur. Comme un architecte ou un maître d'atelier, il peut dessiner lui-même, confier une réalisation à d'autres, apprécier les variantes et réviser son projet. L'agent peut aussi prendre des initiatives utiles dans l'espace qui lui est confié.

Pour une personne, les paragraphes de ce guide expliquent le sens des opérations. Pour un agent, les contrats de la section 6 en précisent les entrées, les transformations et les résultats attendus. Les exemples structurés sont des conventions de travail lisibles, pas un format logiciel obligatoire ni une autorisation d'agir.

L'éditeur fixe les décisions de publication et les responsabilités de l'œuvre. Un auteur, un éditeur, un documentaliste, un illustrateur et un lecteur peuvent être des personnes distinctes. Les agents peuvent assister ces fonctions sans se les attribuer automatiquement.

### Rendre l'assistance visible

Application de la [décision du Principal du 28 décembre 2026](livre_vivant.md#102-rendre-visible-lassistance--décision-du-28-décembre-2026) : dans ses Livres Vivants, la part substantielle, parfois prépondérante, de recherche et de rédaction effectuée par les agents doit être visible comme composante de la démonstration de l'Autonomie de Capacité. Ne pas présenter une direction éditoriale humaine comme une rédaction intégralement humaine.

En préparant une présentation, un ours ou un dossier de méthode, distinguer les intentions et décisions humaines, la production des agents, les opérations automatiques, la voix exprimée, les vérifications et la responsabilité éditoriale. Utiliser les traces effectivement disponibles, sans pourcentage inventé ni validation implicite. Adapter le détail à la compréhension du lecteur, et renvoyer au Corpus pour les traces de production. Une formulation possible, à adapter aux faits de chaque livre :

> Ce Livre Vivant est réalisé sous la direction éditoriale de Jean Hugues Noël Robert avec une contribution substantielle d'agents d'intelligence artificielle à la recherche, à la rédaction et à la réalisation. Cette coopération fait partie de la démarche : rendre accessibles aux individus des capacités de production intellectuelle augmentées.

Cet exemple n'est ni une mention juridique obligatoire ni l'affirmation que toutes ces contributions existent pour chaque livre. La première personne d'un témoignage ou d'un texte rédigé sur mandat ne dispense pas de rendre visible la contribution réelle des agents. La règle des possessifs de l'interface concerne la voix du service, non la voix authentiquement attribuée à une personne.

## 3. Le Quoi et le Comment

Trois objets sont à distinguer :

- **Le Corpus** : les connaissances, traces, sources, concepts, incertitudes et, pour une fiction, les éléments d'univers et conventions narratives disponibles.
- **L'intention** : ce que l'auteur veut dire, faire comprendre, faire ressentir ou donner à explorer.
- **La réalisation** : la manière dont cette intention prend forme dans un contexte, pour un public et sur un support.

Les connaissances disponibles excèdent ce que l'auteur choisit d'exprimer. Une même intention peut recevoir plusieurs réalisations. Une réalisation peut faire découvrir à l'auteur une intention qu'il n'avait pas encore formulée.

Le Quoi et le Comment sont relatifs à l'échelle : un plan réalise une intention générale, mais la fonction attribuée à chaque chapitre devient une intention locale pour sa réalisation.

Il faut pouvoir modifier indépendamment, autant que leur interdépendance le permet, les intentions, la structure, les connaissances mobilisées, l'épaisseur des développements, les formes d'expression et leur présentation. Une formulation précise peut être une propriété que l'auteur tient à conserver. Elle ne le devient pas simplement parce qu'elle existe.

### 3.1 La liberté de recommencer autrement

L'atelier doit permettre aussi bien de reprendre l'existant que de repartir des intentions et des sources sans être lié à une réalisation antérieure. Il doit également permettre de changer les intentions elles-mêmes.

Conserver l'histoire permet de prendre des risques créatifs réversibles. La réutilisation économise des ressources ; elle ne doit pas réduire par défaut l'espace des Possibles. Ce principe rejoint [FractaCognition, transmission sans capture du futur](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/fractacognition_principles.md#83-transmission-against-capture-of-the-future-by-the-past-7-november-2026).

## 4. Modeler l'œuvre à différentes résolutions

Un livre peut être traité comme une structure de Lego que l'on recompose, et comme de la pâte à modeler dont on change progressivement les formes.

Commencer par une esquisse si cela aide. Décrire un plan, les fonctions des parties, les intentions d'un chapitre ou la substance d'une section. Développer seulement ce qui mérite de l'être à ce stade. Il est également possible de commencer par un texte existant, un croquis, une scène ou un enregistrement, puis d'en analyser les propriétés.

À chaque échelle, une unité de l'œuvre peut comporter une intention, des sources, des relations avec d'autres unités, des propriétés à préserver, des degrés de liberté et une ou plusieurs réalisations. Il n'est pas nécessaire de décomposer tout le livre jusqu'au paragraphe avant de commencer. Détailler au niveau où cela augmente la capacité de conception.

L'analyse remonte de la réalisation vers une description ; la synthèse descend d'une description vers des réalisations possibles ; la traduction transforme une réalisation en une autre. Ces mouvements peuvent être répétés, combinés et interrompus. L'analyse n'est pas l'inverse mathématique exact de la synthèse : plusieurs intentions peuvent expliquer un même texte et plusieurs textes satisfaire une même intention. Distinguer une intention déclarée d'une intention reconstruite.

Une modification locale peut avoir des conséquences ailleurs : transitions, chronologie, références, personnages, cohérence d'un argument. Vérifier ces dépendances, sans imposer une régénération générale lorsqu'elle n'apporte rien.

## 5. La traduction généralisée

Traduire, au sens large, c'est transposer un contenu vers un autre espace d'expression. La langue n'est qu'une dimension parmi d'autres : registre, genre, style, point de vue, niveau d'abstraction, degré de détail, densité sémantique, répertoire culturel et média.

Détailler et délayer sont deux opérations différentes. Détailler peut ajouter des informations ; délayer peut expliciter les mêmes idées pour faciliter leur compréhension. Condenser peut préserver beaucoup de sens en peu de mots ou omettre des informations : annoncer ce qui change. Les références d'un lecteur expérimenté ne sont pas celles d'un lecteur novice.

Par défaut, imaginer un lecteur qui ne connaît rien de nos travaux. Adapter l'expression à ses connaissances, sans supposer qu'il a lu un autre Livre Vivant. Les mêmes informations peuvent être reprises et enrichies par d'autres points de vue ; les liens entre œuvres complètent leur autonomie de lecture. Unité des sources, pluralité des expressions.

L'œuvre peut être purement textuelle, illustrée, sonore, audiovisuelle ou interactive. Un récit peut engendrer une adaptation, un récit parallèle, une suite ou une préquelle. Distinguer une nouvelle expression de la même intention et une nouvelle intention qui partage certains éléments de l'univers. Les cartes, langues, chronologies et variantes de Tolkien, puis les adaptations de son œuvre, constituent un exemple fécond de cette pluralité.

## 6. Le vocabulaire opérationnel commun

Les opérations suivantes sont des capacités à exercer, pas des étapes imposées dans un ordre unique. L'humain peut les demander en langage naturel ; l'agent peut les combiner dans le cadre de l'objectif confié. Une même opération s'applique à un Livre, une partie, un chapitre, un passage ou une scène.

| Opération | Entrée | Résultat et vérification |
| --- | --- | --- |
| Concevoir | Intention, Corpus, public | Esquisse ou plan ; vérifier la pertinence pour l'intention |
| Analyser | Réalisation existante, axes d'analyse | Description, intentions inférées et incertitudes ; distinguer ce qui est constaté de ce qui est interprété |
| Réaliser | Description, sources, liberté créative | Une ou plusieurs expressions ; vérifier la couverture des intentions |
| Traduire | Réalisation, profil cible, invariants | Nouvelle expression ; identifier les changements de sens ou de couverture |
| Remodeler | Unité, changement demandé, propriétés à préserver | Révision ou recomposition ; vérifier les dépendances affectées |
| Explorer | Intention, sources, contraintes maintenues | Possibles alternatifs, éventuellement indépendants de l'existant |
| Consolider | Réalisations, arbitrages, nouvelles connaissances | Œuvre cohérente ; conserver les acquis et traiter les contradictions |
| Évaluer | Réalisation et critères pertinents | Observations, objections et améliorations proposées |
| Capitaliser | Décision, découverte ou correction | Retour attribuable vers l'intention, les sources ou la méthode |
| Fabriquer | Sélection éditoriale, formats, révision des entrées | Artefacts identifiables et reçu de fabrication |
| Publier / geler | Candidat, décision et autorité applicables | État public vérifié / édition immuable identifiable |

**Contrat minimal de transformation.** Avant un travail significatif, identifier l'objet et l'intention, les sources effectivement mobilisables, les propriétés à préserver, les libertés confiées et le résultat attendu. Le contexte existant peut déjà fournir ces éléments : ne pas imposer à l'auteur de remplir un formulaire. Ne demander un arbitrage que si une ambiguïté matérielle ne peut être résolue dans le mandat.

Exemple de demande, formulable à l'identique par un humain ou un agent :

```yaml
operation: traduire
objet: "Genèse d'un Jumeau — passage d'introduction"
intention: "Expliquer comment un projet de Jumeau se constitue progressivement."
sources:
  - "Mémoires, chapitre Genèse d'un Jumeau, version de travail"
preserver:
  - "Distinction entre projet annoncé et capacité démontrée."
  - "Caractère progressif de la démarche."
liberte: "Changer les mots, la progression et les analogies."
public: "Lecteur qui découvre entièrement le sujet."
expression:
  media: texte
  registre: courant
  detail: bref
effet_demande: proposition
```

Le résultat doit rendre l'expression consultable et permettre de retrouver les sources, les choix significatifs, les éventuelles divergences et les questions encore ouvertes. Une proposition n'est pas une décision de publication. Les champs sont illustratifs : leur absence n'interdit pas de travailler si le sens et l'autorité sont clairs. Ne pas transformer cet exemple en nouveau schéma obligatoire avant d'en avoir éprouvé l'utilité.

## 7. Un premier exercice réalisable aujourd'hui

Prenons [Genèse d'un Jumeau](../projects/une-vie-parmi-les-possibles/manuscript/n1/03-genese-d-un-jumeau.md), chapitre de Mémoires en préparation. Le texte de départ décrit une construction progressive et l'objectif formulé le 4 juillet 2026 de transformer un corpus personnel en capacité d'action sous mandat. Il distingue cet objectif daté de la preuve de sa réalisation.

À partir de ce matériau, voici deux réalisations nouvelles préparées pour ce guide, et non des citations de l'auteur.

**Expression narrative accessible :**

> Le Jumeau Numérique ne s'est pas construit d'un seul coup. Des écrits, des outils et des conversations ont peu à peu pris place dans un projet commun. En juillet 2026, un objectif se précise : ne plus seulement conserver des connaissances, mais pouvoir les mobiliser pour agir, selon des missions confiées par la personne concernée. L'objectif annoncé ne dit pas encore dans quelle mesure cette capacité est devenue effective. C'est l'histoire de ce passage que nous voulons raconter.

**Expression conceptuelle condensée :**

> La construction du Jumeau est une genèse progressive : des traces et instruments dispersés vers un Corpus mobilisable par une capacité d'action sous mandat. L'objectif explicité le 4 juillet 2026 ne constitue pas, en lui-même, une preuve d'effectivité.

La première expression privilégie une progression accessible. La seconde explicite plus directement la distinction entre intention et effectivité. Les deux préservent cette distinction, qui faisait partie des invariants de la demande. Elle avait été insuffisamment exprimée dans la première variante de la version initiale du guide : la correction illustre la nécessité de contrôler chaque invariant dans chaque réalisation. Aucun de ces passages ne remplace le chapitre complet. L'auteur peut choisir, corriger ou combiner leurs propriétés ; l'atelier peut faire remonter les corrections vers une description de ce qu'il souhaite exprimer.

Cette expérience est réalisable dans une conversation ordinaire. Elle ne dépend pas encore d'une interface de CAO spécialisée. L'étape suivante est de mesurer la fidélité des variantes, leur utilité et le coût de leur production ; cette section montre des résultats textuels, pas un benchmark d'inférence.

### 7.1 Retour d'expérience — Atelier 001

La [première expérience complète sur Mémoires](../projects/une-vie-parmi-les-possibles/journals/atelier-001/README.md) a produit une description reconstruite du chapitre, deux réalisations de genres différents, puis une intention locale révisée et sa propagation dans les deux textes. Comparer les passages hors périmètre permet de vérifier leur conservation mécanique ; contrôler les invariants de sens relève d'une revue éditoriale, distincte. Un même agent a réalisé et revu l'essai ; l'arbitrage de l'auteur et une reproduction par d'autres agents restent ouverts. Il n'a fallu ni schéma nouveau ni modification du manuscrit sélectionné.

### 7.2 Retour d'expérience — recomposition et reconception

[Atelier 002](../projects/une-vie-parmi-les-possibles/journals/atelier-002/README.md) a fabriqué deux ordonnancements des mêmes chapitres sans nouvelle inférence sur leur contenu. [Atelier 003](../projects/une-vie-parmi-les-possibles/journals/atelier-003/README.md) fait varier l'intention générale : distinguer le squelette envisagé (qui peut comprendre des unités inexistantes), la composition réalisable (références aux unités disponibles) et sa matérialisation. Un changement du Quoi invite à examiner la fonction, la couverture et les dépendances des réalisations : conserver, déplacer, remodeler, subdiviser ou créer selon la nouvelle intention. Les lacunes de sources deviennent des besoins documentaires, non une permission d'inventer. Il peut suffire de réaliser un fragment témoin pour apprécier une conception ; ne pas fabriquer systématiquement toutes les œuvres imaginées. Les deux essais restent des propositions et expériences, non des choix éditoriaux adoptés.

## 8. Fabriquer et faire vivre le Livre

Les cinq faces de la doctrine décrivent des fonctions complémentaires. Le Livre transmet une œuvre intelligible, ses annexes permettent d'approfondir et vérifier ; le Magazine raconte le changement ; le Site donne accès aux ressources et interactions ; le Guide conversationnel facilite l'exploration ; la collecte permet de recevoir des contributions attribuables.

Le présent guide s'adresse aux créateurs et aux agents de création. Il ne se confond pas avec le Guide conversationnel destiné aux lecteurs d'un Livre particulier. Un agent peut exercer plusieurs fonctions.

Dans l'état actuel de la Factory, des manuscrits Markdown, un manifeste et une sélection explicite alimentent les projections HTML, PDF et EPUB. La rédaction et le jugement peuvent mobiliser l'inférence ; la fabrication de ces formats est informatique et déterministe quant au contenu, sous réserve des particularités des moteurs de rendu. Consulter une publication statique ne demande pas une nouvelle inférence.

Pour les agents et opérateurs disposant de la Factory, les commandes existantes sont notamment :

```sh
node scripts/living-book.js validate /chemin/du/livre/living-book.yml
node scripts/living-book.js inspect /chemin/du/livre
node scripts/living-book.js render /chemin/du/livre --out /chemin/candidat-neuf --date 2026-12-24
```

Les chemins sont à adapter. Exécuter depuis le dépôt Cogentia avec ses dépendances disponibles et une destination nouvelle pour le rendu. Lire la [spécification de la Factory](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/living_book_factory.md) pour les options effectives. La fabrication, la revue, le gel et le déploiement sont des effets distincts. Vérifier les résultats plutôt que déduire une publication du succès de la fabrication.

### 8.1 L'édition papier, un débouché à part entière

Le Principal réaffirme le 24 décembre 2026 que les éditions imprimées constituent un objectif du Livre Vivant, notamment pour alimenter la [Boutique du Musée Mariani des Possibles](../projects/musee/boutique/README.md) et contribuer à terme au financement de ce musée privé. Cette orientation prolonge sa décision du 10 décembre sur les exemplaires imprimés personnalisés ; elle ne subordonne pas la publication numérique à la disponibilité immédiate du papier.

Distinguer le rendu de travail, l'édition éditorialement achevée et gelée, le fichier maître qualifié pour l'impression, et l'exemplaire physique effectivement fabriqué. La rapidité de fabrication observée dans nos essais ne démontre ni la qualité littéraire ni la qualité graphique, typographique et matérielle d'un livre destiné à la vente. La production actuelle est encore insuffisante pour cet objectif selon le Principal. Ne pas confondre une réalisation intermédiaire intéressante avec un produit commercialisable.

**Parcours de qualification proposé.** Choisir une œuvre et un format de référence ; apprécier la cohérence du contenu, la lisibilité et la composition des pages ; vérifier les illustrations, les polices, les marges, la couverture et les spécifications du procédé retenu ; produire une épreuve physique en petite quantité ; apprécier le résultat et les coûts réels ; corriger avant d'étendre la fabrication. L'imprimeur, la reliure et la finition font partie du Comment. Il peut exister des expressions imprimées sobres et accessibles ainsi que des objets d'art ou de collection plus élaborés, issus de la même Œuvre. Ces possibilités ne constituent pas encore des offres.

Le papier doit rester intelligible sans interaction numérique obligatoire. Une carte interactive peut devenir une carte imprimée, une vidéo une série d'images commentées, un parcours à embranchements une composition choisie. Les renvois et identifiants peuvent enrichir l'objet physique, notamment permettre au lecteur de contribuer à l'édition suivante. Réutiliser la distinction entre édition et exemplaire, le registre 3Code et la [Living Book Press](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/living_book_press_architecture.md), sans reproduire leurs fonctions dans la Factory.

La boucle économique (prix effectivement perçu, coût de fabrication, distribution, résultat net) reste distincte de la boucle documentaire (lecture, circulation, contributions). L'objectif économique est de contribuer à la viabilité du Musée, non de confondre chiffre d'affaires et financement net. Une politique de petits tirages ou de fabrication à la demande mérite d'être éprouvée pour réduire les stocks physiques, comme la rétention sélective réduit les stocks numériques. Conserver les maîtres des éditions gelées et les spécifications utiles à leur reproduction. Aucune commande, dépense, fixation de prix ou mise en vente ne résulte de ce guide.

### 8.2 Contrôle des fuites éditoriales

Le Principal réaffirme le 24 décembre 2026 la nécessité de séparer le contenu destiné à un lecteur qui découvre l'œuvre des commentaires de l'atelier. Appliquer la consolidation du [corps principal](livre_vivant.md#31-corps-principal) : les instructions aux rédacteurs, décisions de composition, états de fabrication et continuations restent dans les notes éditoriales ; les faits, récits, explications et incertitudes utiles au lecteur prennent place dans l'œuvre. Un récit de la genèse d'une œuvre peut être du contenu à part entière si cette genèse est son sujet ; un journal des tâches ne le devient pas pour autant.

Utiliser la séparation existante dans la sélection de travail : chapters, magazine, annexes et editorial_notes. Les notes éditoriales sont des entrées de fabrication, non des chapitres. Vérifier la lisibilité par un lecteur vierge, puis la non-projection effective des notes dans les formats rendus ; la séparation des fichiers n'est pas à elle seule une preuve d'absence de fuite dans le texte rédigé. L'inachèvement d'une œuvre ne dispense pas de consolider chaque édition.

### 8.3 Perspectives du Magazine

Appliquer la [rubrique des travaux futurs et priorités agiles](livre_vivant.md#41-travaux-futurs-et-priorités-agiles) à chaque Livre Vivant. Lors de la préparation du Magazine, relire les sources et paquets pertinents, dégager les travaux envisagés utiles au lecteur, indiquer leurs priorités actuelles et expliquer les dépendances significatives. Distinguer une priorité éditoriale d'un engagement de livraison. Proposer des contributions concrètes quand elles sont utiles ; actualiser la rubrique au fil des découvertes et des réponses, sans attendre une nouvelle édition pour enrichir celle qui est en préparation. Le registre de travail reste dans le Corpus ; utiliser les articles de Magazine et leurs sélections existantes pour la projection publique.

Pour fermer la boucle, partir de la dernière chronique prospective datée, retrouver ses paquets via les liens et la provenance existants, puis confronter les reçus CPS et les modifications versionnées depuis ce jalon. Le diff Git et les nouveaux reçus sont des signaux de découverte de delta, non des résultats éditoriaux en eux-mêmes. Ne retenir que les acquisitions, changements de priorité, corrections et dépendances utiles au lecteur. Si aucun delta significatif n'est établi, ne pas fabriquer de chronique. La chronique suivante référence la précédente et les sources ou reçus pertinents ; le paquet conserve le point de reprise et les preuves de publication. Exemple de première boucle : [Corti, de Benson à Lear](../projects/corti/magazine/2026-12-31-de-benson-a-lear.md). Aucune nouvelle file de tâches ni registre de priorités n'est nécessaire.

## 9. L'interactivité et le coût

L'ambition est de rapprocher progressivement la conception littéraire du rendu interactif graphique. Pouvoir apprécier un plan, une esquisse, une variante ou un développement partiel avant le rendu intégral ; pouvoir changer d'avis sans perdre les réalisations utiles.

L'atelier peut produire par anticipation, sur sollicitation, par révision incrémentale, par adaptation individuelle ou avec l'agent du lecteur. Aucune stratégie ne convient à tous les cas. Persister les résultats réutilisables, préserver leurs dépendances et leur provenance ; ne pas confondre cache et autorité. Une modification de mise en page ne devrait pas nécessiter de réécrire le texte. Une transformation radicale de l'œuvre peut au contraire justifier un investissement important en inférence.

Mesurer séparément le volume d'inférence effectivement observé, son coût, le délai jusqu'au premier rendu utile, le délai jusqu'au résultat complet et l'attention humaine. Un modèle de coût estimé n'est pas un relevé de consommation. Le parallélisme, les rendus progressifs, les continuations et l'annulation des travaux devenus inutiles sont des pistes à qualifier ; ne pas inventer une nouvelle infrastructure lorsqu'une composition des moyens existants suffit.

### 9.1 Rétention des artefacts — proposition de politique, 24 décembre 2026

Le Principal demande d'éviter l'explosion des besoins de stockage lors de la multiplication des réalisations génératives. La politique de la Factory conserve déjà les entrées souveraines, les éditions gelées, la version publique active et les reçus durables, et élimine les matérialisations temporaires devenues inutiles. Le présent approfondissement propose d'appliquer cette règle à la CAO d'œuvres multimédias, en réutilisant [FractaCache, refroidissement et adressage des dérivations](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/locality_principle.md), ainsi que la [politique de cycle de vie des artefacts](../AGENTS.md#living-books-common-editorial-architecture). Il ne constitue pas une autorisation générale d'effacement.

**Conserver la capacité de produire plutôt que systématiquement tout ce qui a été produit.** Distinguer la valeur propre d'une réalisation, sa valeur de preuve, son rôle dans un travail en cours et son coût de reconstitution. Un prompt, une graine ou une empreinte ne garantissent pas la récupération exacte d'une création générative. Lorsque les octets précis, ou une expression particulière, constituent un acquis à préserver, conserver la réalisation elle-même. Ne pas confondre reconstruction exacte, équivalence fonctionnelle ou sémantique suffisante pour l'usage, et création d'une nouvelle variante.

| Classe de rétention proposée | Exemples | Règle de conservation |
| --- | --- | --- |
| Patrimoine | Sources originales, intentions et décisions significatives, réalisations retenues, éditions gelées, preuves nécessaires | Conservation durable selon leur politique propre ; emplacement plus froid si compatible avec l'accès et les obligations |
| Travail actif | Variantes à arbitrer, éléments d'une composition en cours, candidat de publication, dépendances d'une continuation | Conserver jusqu'à la décision ou la fin de la dépendance ; revoir ensuite leur classe |
| Cache reconstructible | Rendus HTML/PDF/EPUB non historiques, vignettes, transcodages, sorties intermédiaires dont l'équivalence est suffisante | Budget borné ; conserver si la réutilisation attendue justifie stockage et maintenance ; évincer sinon |
| Éphémère | Aperçus non retenus, essais sans enseignement distinct, staging redondant | Supprimer les matérialisations propres au travail après évaluation et capitalisation utile, dans le mandat effectif |

La classe est déterminée par la fonction de l'objet, pas par son extension, son origine humaine ou artificielle, ni par son âge seul. Une variante refusée peut porter un enseignement précieux sans que tous ses octets méritent conservation ; une réalisation non sélectionnée peut, au contraire, avoir une valeur créative ou probante propre. Conserver alors le résultat ou l'extrait pertinent, selon le besoin. Une édition déjà gelée et une réalisation encore référencée ne deviennent pas jetables parce qu'elles sont peu consultées.

**Contrat de cycle de vie.** Avant une production significative, résoudre la finalité, le responsable, le lieu de matérialisation, le budget et la condition de réexamen ou de fin de rétention. Après appréciation, promouvoir les acquis utiles, conserver les traces et recettes nécessaires, puis retirer les copies temporaires dont aucune dépendance ne subsiste. Rechercher une matérialisation admissible déjà disponible avant de régénérer. Le reçu ou paquet existant peut porter ces informations ; éviter un second registre ou un nouveau schéma obligatoire. Pour une dérivation reconstruisible, identifier les versions des entrées, la recette, l'environnement pertinent, le niveau d'équivalence requis, et, si nécessaire, les références des dépendances et l'empreinte du résultat observé. Une empreinte seule ne conserve pas le résultat.

**Économie de rétention.** Comparer le coût total de conservation (volume, durée, redondance nécessaire, maintenance, transfert) au coût attendu de récupération ou de recalcul (inférence, énergie, latence, attention humaine), en tenant compte de la probabilité de réutilisation et de la valeur irremplaçable. Les budgets et la durée de rétention doivent être adaptés à la localité et au type de travail ; ne pas imposer de durée universelle. Les caches peuvent être évincés selon leur utilité et leur coût de reconstruction, sous les garanties d'accès requises. Distinguer éviction locale, déplacement vers une conservation froide ou glaciaire et effacement effectif de la dernière copie.

**Git et objets volumineux.** Git convient aux textes, descriptions, recettes, sélections et traces de décisions ; il conserve aussi les anciens blobs après suppression d'un fichier du répertoire courant. Ne pas committer systématiquement les fichiers binaires générés, ni toutes les variantes éphémères. Pour les médias lourds qui méritent conservation, privilégier les capacités existantes de stockage d'objets ou d'archivage adressable, avec références stables, intégrité et récupération vérifiées. La déduplication exacte évite les copies identiques, non l'accumulation de variantes distinctes. Ne pas réécrire l'histoire Git pour appliquer une politique de cache.

**Iconographie — décision du Principal, 28 décembre 2026.** GitHub conserve les références, descriptions, droits, identités de contenu et recettes de matérialisation des images, plutôt que les fichiers image entiers. Réutiliser les manifestes existants et l’adressage par dérivation ; privilégier une copie locale admissible vérifiée, sinon récupérer ou reconstruire à la demande. Pour un document photographique ou historique, ne pas confondre récupération des octets exacts et génération d'une illustration équivalente. Lorsque l'original est unique ou non reconstructible, garantir sa conservation dans un stockage patrimonial adressable hors Git, plutôt que présumer qu'un descriptif le restitue. Les éditions gelées et projections publiées conservent leur propre politique de rétention. Premier cas qualifié : [couverture de Corti](../projects/corti/press/epreuve-et-couverture.md#adressage-par-dérivation--décision-du-principal-28-décembre-2026), récupération exacte des deux sources et régénération de la maquette à partir de la recette ; pas de réécriture de l'historique Git.

**Premier cas.** Atelier 001 a conservé deux textes distincts, leur description, leur évolution et le reçu de fabrication. Les six sorties HTML/PDF/EPUB temporaires ont été supprimées après vérification ; les textes et le relevé restent dans Git. Cette décision n'implique pas que les octets des PDF puissent être reproduits à l'identique. Le dossier de travail occupe 32 Kio de blocs sur Fracta2 au constat du 24 décembre ; ce n'est pas une mesure de son coût historique Git. Les futures expériences devront suivre séparément les octets uniques retenus, les matérialisations actives, les caches, les sorties évincées et les coûts de reconstruction lorsque mesurables.

Cette politique reste une proposition à éprouver, notamment sur des médias volumineux et des générations non déterministes. Aucun nettoyage global, nouveau service de stockage, quota ou délai automatique n'est introduit par ce texte.

## 10. Où en sommes-nous ?

État de référence au 24 décembre 2026, susceptible de changer. Les preuves détaillées restent dans les documents et reçus opérationnels, non dans ce tableau.

| Capacité | État |
| --- | --- |
| Sources et manuscrits versionnés, choix éditoriaux explicites | Utilisés dans nos projets |
| Fabrication HTML/PDF/EPUB, sélection de ressources, reçus | Réalisée par la Factory |
| Réutilisation des sorties, convergence locale sur Fracta2 | Éprouvée sur plusieurs Livres |
| Sites publics et publication de travail | Éprouvés notamment sur PrivAI et Capable |
| Mémoires, premier manuscrit et variantes de travail | En préparation ; domaine DNS provisionné, site HTTPS non encore activé au dernier constat |
| Analyse et synthèse à différentes échelles | Pratiquées dans des conversations ; méthode à éprouver systématiquement |
| Modèle éditorial fractal persistant, modelage visuel et propagation sémantique | Orientation de recherche, non une interface opérationnelle qualifiée |
| Composition audiovisuelle et interactive complète | Horizon de développement ; ne pas confondre des outils partiels avec un atelier intégré |
| Éditions papier destinées à la Boutique du Musée | Objectif explicite ; qualité éditoriale et graphique, épreuve physique et économie de fabrication à qualifier |

Le [registre de déploiement d'Operium](https://github.com/JeanHuguesRobert/operium/blob/dec4b3eb4ec2f3677b3167015c909868425deee9/docs/living-books-deployment.md) rapporte, le 22 décembre, sur un lot de douze sorties, des fabrications en 2,82 secondes avec formats compagnons disponibles, 7,13 secondes avec rendu PDF/EPUB à froid et 2,14 secondes en réutilisation. Ces durées concernent la fabrication, pas la création du contenu par IA.

Nous pouvons montrer les résultats intermédiaires sans attendre de disposer de tout l'atelier. Une prochaine expérience proposée : décrire le squelette d'un chapitre de Mémoires, en réaliser deux expressions de même intention, modifier une intention locale, puis vérifier les conséquences sur les expressions existantes. Utiliser les documents et mécanismes actuels avant d'introduire un modèle de données spécialisé. Généraliser ensuite ce qui a démontré son utilité.

## 11. Le Livre de ma vie — une ambition partageable

Mémoires est le cas expérimental d'une personne qui entreprend d'écrire le Livre de sa vie en construisant aussi son Jumeau Numérique. Nous voulons rendre la méthode progressivement accessible à chacun, sans exiger d'être informaticien ni de publier ses données personnelles.

Le Livre accompagne l'existence, conserve des traces et permet d'explorer les possibles. Après la mort de l'auteur, il peut évoluer autrement par le travail de ses contributeurs et de son Jumeau selon les capacités et mandats réellement transmis. Une nouvelle interprétation ou réalisation reste attribuée à son véritable auteur.

Le projet avance en Design in the Open : rendre le cheminement intelligible, montrer les réalisations intermédiaires, recueillir les objections et coopérer. La transmission de la capacité de créer importe autant que la création elle-même.

**Réalisation ouverte — décision du Principal, 28 décembre 2026.** La coopération demeure possible, mais sa sollicitation et l'adhésion des institutions ne sont plus un préalable à la réalisation. Poursuivre les travaux, accélérer lorsque possible et partager les instruments qui permettent à chacun d'agir indépendamment. Le partage de capacité implique le partage du pouvoir d'agir. Appliquer la discipline [Never complain, never explain — remain accountable to those you serve](never_complain_never_explain_accountability.md#réalisation-ouverte--décision-du-principal-28-décembre-2026), sans renoncer à la transparence ni à la responsabilité.

**Précision du Principal — 28 décembre 2026.** L’imperfection est normale dans les réalisations intermédiaires ; ne pas restreindre leur accès public au seul motif qu’elles sont inachevées ou non validées. Distinguer visibilité, maturité, provenance et validation. Rendre lisible le processus de revue : ce qui est connu ou demeure inconnu, ce que le Principal a expressément validé (et à quel niveau), la contribution humaine et celle des agents, les fabrications automatiques, les contrôles et les objections. La publicité ne vaut ni validation, ni gel, ni attribution d’une approbation humaine non attestée. La revue demeure accessible séparément du texte de lecture ; les incertitudes substantielles restent dans le texte quand elles changent sa compréhension. Première application : [Corti, dossier de revue](../projects/corti/press/review-a5.md).

### Navigation et pieds de page communs — expérimentation Corti (28 décembre 2026)

Chaque page publique de travail doit être une porte d’entrée dans le Livre Vivant, et non une impasse. Un menu principal compact oriente la lecture ; le pied de page permet de lire et conserver, explorer, contribuer, comprendre la provenance et la revue. Les liens de lecture et les pages éditorialisées priment sur les chemins techniques ; les sources canoniques restent accessibles. Le livre conserve la maîtrise de ses parcours, des libellés, des crédits et des liens locaux.

**Adresse de lecture et adresse de provenance.** Le Principal confirme le 28 décembre 2026 que les liens destinés au grand public doivent privilégier la représentation éditorialisée effectivement accessible, lorsqu’elle existe et correspond à l’objet visé. Vérifier la destination et sa correspondance, y compris les ancres si pertinentes ; ne pas substituer une page générale à une source précise. Conserver les liens GitHub versionnés dans les références de provenance, les reçus et les dossiers de revue, ainsi que pour les documents techniques ou sources sans représentation de lecture adéquate. Les liens ne sont pas remplacés indistinctement : leur finalité éditoriale détermine la représentation. Les publications gelées ne sont pas réécrites.

La composition publique commune possède désormais un composant [living-book-site-shell.py](../scripts/ops/living-book-site-shell.py), activable dans le fichier existant `site/homepage.json` du livre via `"site_shell": {}`. Les liens génériques sont sélectionnés parmi les routes réellement présentes dans la release, et les liens déjà déclarés dans `navigation`, `footer.links` et `community` sont conservés. Une instance peut définir `primary` (liste de `{label, href}`), `groups` (liste de `{title, links}`), `keep_original_footer` (vrai par défaut ; faux si les crédits utiles sont repris dans la déclaration), et `exclude_pages` (pages nécessitant leur propre présentation). Les groupes et le menu locaux sont facultatifs. Les liens locaux explicites doivent exister dans la release, les liens externes sont des HTTPS déclarés, les doublons sont rejetés dans chaque menu et entre groupes. Les liens internes utilisent des chemins racine, indépendamment de la profondeur de la page ; `aria-current` identifie la page active.

Ce composant intervient après vérification des projections de travail et avant publication de la release, sans modifier le contenu du manuscrit ni ses PDF/EPUB. Il traite les pages HTML gérées à la source, le lecteur courant et les ressources documentaires ; il exige que l’accueil soit renouvelé par la chaîne de composition. Les reçus distinguent les empreintes des pages avant et après composition. Les éditions gelées et le namespace `tract/`, dont les octets sont associés à leur propre modèle et empreintes, ne sont pas modifiés par ce composant. Le premier pilote est [Corti](../projects/corti/site/homepage.json) ; étendre ensuite aux autres livres après vérification de leurs routes, crédits et interfaces spécifiques. Pas de changement silencieux des pages historiques ni de déploiement global.

### Atlas interactif — premier pilote Corti (28 décembre 2026)

Le composant [living-book-atlas-layer.py](../scripts/ops/living-book-atlas-layer.py) compose une interface cartographique sur la page de ressource sélectionnée, à partir de deux jeux de données JSON de travail explicitement publiables. L'activation est locale et déclarative dans `projections/atlas-working.json` : schéma `living-book.atlas-projection/v1`, visibilité publique, chemins corpus-relatifs `atlas_page`, `chronology_page` (ressources sélectionnées), `places`, `chronology` (données du livre). Le reçu de release conserve les empreintes des trois entrées, de l'implémentation, du rendu intermédiaire et des octets servis après composition du menu commun.

Le premier pilote réutilise le principe carte/liste synchronisées de DIASPORA et d'Inseme, sans imposer leur pile applicative. Le rendu SVG autonome présente exclusivement les points WGS84 sourcés ; les notices non localisées restent filtrables et consultables. Recherche, filtre de nature et de localisation, choix d'un point et zoom sont des interactions locales ; aucune requête de fond cartographique ni transmission automatique à un service externe en mode autonome. Chaque point propose un lien volontaire vers OpenStreetMap. Les notices présentent les dates, sources et chapitres pertinents ; les liens de lecture exploitent les ancres de source stables présentes dans le lecteur vérifié. Le rendu ne remplace ni les données originales, ni les PDF/EPUB, ni les éditions gelées. Il n'invente aucune position ni limite historique. **Fonds de carte facultatifs.** Le même fichier déclaratif accepte `basemap` : objet `{"default":"ign-plan","layers":["ign-plan","ign-ortho","osm"],"cadastre":true}`. Choix autorisés : `ign-plan`, `ign-ortho`, `osm` et, pour la vue par défaut, `schematic`. La vue autonome demeure toujours disponible. Leaflet 1.9.4 est réutilisé comme dans Inseme ; les deux ressources CSS et JavaScript sont référencées par URL versionnée et contrôlées par SRI, sans copie binaire dans Git. Les tuiles sont demandées seulement pour le fond visible, dans le navigateur, auprès de la Géoplateforme IGN ou d'OpenStreetMap, avec attribution et sans préchargement massif. La couche cadastrale actuelle est une superposition optionnelle. Son opacité est indépendante du fond historique (90 % par défaut, réglable de 0 à 100 %). Son activation porte le zoom à 16 au minimum : certaines tuiles IGN aux zooms inférieurs sont entièrement transparentes, même lorsque leur chargement HTTP réussit. La matrice native PM_0_19 est utilisée ; si le lecteur dézoome, un message explique la disparition des parcelles. La vue SVG autonome est masquée par son attribut HTML/SVG `hidden` lorsque Leaflet est actif, et non par une propriété JavaScript non réfléchie sur SVGElement. Les contrôles de rendu vérifient la géométrie effectivement visible et les pixels du cadastre, pas seulement les propriétés logiques ou le succès du réseau. Les filtres et la sélection restent synchronisés entre carte et notices. Si la bibliothèque ne peut être chargée, retour à la vue autonome ; si certaines tuiles manquent, choix d'un autre fond. Les repères `representative-area` sont visuellement évidés et la méthode de localisation figure dans la notice. Les fonds contemporains ne sont pas des reconstitutions historiques. **Comparaison temporelle.** Trois fonds historiques supplémentaires sont activables dans la liste `basemap.layers` : `ign-etatmajor` (1820–1866), `ign-scan50` (1950), `ign-ortho-historique` (1950–1965). Les matrices WMTS PM_6_15, PM_3_15 et PM_0_18 et leurs limites natives sont respectées ; les tuiles sont agrandies au-delà de leur zoom natif sans demander de niveaux inexistants. Un curseur d'opacité superpose le fond historique au fond contemporain correspondant (plan ou orthophoto), sans changer le centre ni le zoom. Lors d’un changement de fond géographique, le cadrage (centre et zoom) est explicitement conservé ; le retour de la vue autonome restaure le dernier cadrage géographique. Les commandes de transparence et les messages variables se trouvent sous la carte afin de ne pas la déplacer dans la page. Les coordonnées du centre de la vue sont affichées sous la carte (WGS84, latitude puis longitude, six décimales), mises à jour lors des déplacements et des zooms, y compris dans la vue SVG autonome par inversion de sa projection locale. Un bouton les copie dans le presse-papiers, avec confirmation effective et possibilité de copie manuelle en cas d'échec. Les notices peuvent référencer d’autres Livres Vivants par `related_links` (libellé et URL de lecture vérifiée), distincts des sources de preuve. Les dates sont celles de collections IGN et non nécessairement du document local ; la présence d'un marqueur n'atteste pas l'existence de l'objet à la date du fond. Les couches sont optionnelles et doivent être éprouvées sur le territoire concerné avant activation. Le pilote Corti a chargé les trois séries historiques dans le navigateur, et contrôlé visuellement des tuiles de Corte. Cassini et la série 1965–1980 ont échoué lors de l'essai local : non activées. Deux autres fonds optionnels `ign-terrier-v1` et `ign-terrier-v2` (Corse, XVIIIe siècle) ont été qualifiés sur Corte : WMTS PM_6_18 avec style `nolegend`, PNG, zoom natif 6–18, superposition au plan contemporain. Les versions restent distinctes et la précision locale n'est pas déduite du géoréférencement général.

## 12. Commencer

Pour une personne : choisir un sujet, dire ce que l'on aimerait exprimer, réunir quelques traces, demander à son agent une première esquisse, la modeler et conserver ce qui mérite de l'être. Un document, une conversation et un lieu de conservation suffisent pour ce premier geste.

Pour un agent : lire le présent guide et la doctrine source pertinente, retrouver l'intention et l'état de travail existants, proposer ou réaliser la transformation utile dans le mandat, vérifier son résultat, conserver les acquis au bon endroit. Indiquer ce qui est nouveau, ce qui a été modifié, ce qui reste à éprouver et les éventuels arbitrages de l'auteur. Ne pas inventer un mandat ni un état de publication.

Le guide lui-même doit évoluer par l'expérience de ceux qui l'utilisent, humains ou agents. Ses opérations, exemples et descriptions sont des instruments corrigibles. Les acquis utiles pourront devenir des capacités réutilisables de la Factory.

**Une œuvre, des intentions, des expressions multiples : la liberté de créer, assistée par ordinateur.**

### Voix de l’interface — décision du 28 décembre 2026

Les intitulés et instructions s’adressent au lecteur : « Avec votre IA », « Votre contribution », « Vos annotations ». Préférer un intitulé neutre lorsque le possessif est redondant. Les textes que le lecteur est invité à transmettre en son nom (prompts, consentements), les citations, titres d’auteur et récits autobiographiques conservent leur voix propre. Appliquer la [politique d’ingénierie commune](https://github.com/JeanHuguesRobert/cogentia/blob/main/instructions/AGENTS.policy-engineering.md#interface-voice-and-possessives-principal-decision-2026-12-28), corriger les générateurs puis les configurations et projections de travail ; ne pas réécrire les éditions gelées.
