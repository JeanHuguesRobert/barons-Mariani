---
last_modified_at: "2026-12-21"
title: "PrivAI n°1 — Chapitre 10 : L'infrastructure est l'AI Safety"
subtitle: "Compute, données, énergie, modèles et dépendances"
author: "Jean Hugues Noël Robert, baron Mariani"
affiliation: "Institut Mariani / C.O.R.S.I.C.A., 1 cours Paoli, F-20250 Corte, Corsica"
date: "2026-10-04"
version: "0.1"
status: "working-paper"
license: "CC BY-SA 4.0"
language: "fr"
canonical_url: "https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/privai/manuscript/n1/10-infrastructure-est-ai-safety.md"
document_role: "source"
document_kind: "manuscript-chapter"
visibility: "public"
lifecycle_state: "working"
ai_assisted_by:
- "Antigravity (Gemini 3.8 Flash High) — drafting assistance, 2026-10-04, 2026-10-05"
provenance:
  origin_type: "corpus-derivation"
  origin_repository: "JeanHuguesRobert/barons-Mariani"
  origin_ref: "research/democratic_ai_safety.md"
  origin_date: "2026-05-11"
  derived_from:
    - "barons-Mariani/research/potentics_of_compute.md"
    - "barons-Mariani/projects/privai/annexes/matrice-asymetries-personnes-morales.md"
    - "barons-Mariani/research/the_network_is_the_learning_computer.md"
---

# Chapitre 10 : L'infrastructure est l'AI Safety

## 1. La matérialité d'acier et de watts

L'idéologie numérique a longtemps propagé l'illusion d'une informatique désincarnée. Les métaphores évanescentes du « cloud », du « cyberespace » ou des « algorithmes virtuels » occultent la réalité physique la plus brutale : l'intelligence artificielle est **l'une des industries les plus lourdes, les plus centralisées et les plus énergivores de l'histoire humaine**.

L'intelligence artificielle contemporaine, c'est :
- des centaines de milliers d'accélérateurs graphiques (GPU, TPU) fabriqués au sein de chaînes industrielles fortement concentrées, notamment à Taïwan selon des procédés nanométriques extrêmes ;
- des centres de données dont les besoins électriques varient fortement selon leur taille et leur utilisation ;
- des besoins en eau pour certains systèmes de refroidissement et pour la production d'électricité ;
- des câbles sous-marins transocéaniques contrôlés par les oligopoles de la connectivité mondiale.

Prétendre concevoir une « AI Safety » qui se limiterait à des filtres de conversation éthiques, à des comités de déontologie ou à des déclarations de bonnes pratiques, tout en abandonnant la possession du matériel et de l'énergie à trois ou quatre conglomérats transnationaux, est une hypocrisie politique insoutenable.

La règle d'acier posée par PrivAI est limpide : **l'infrastructure est l'AI Safety.** La maîtrise et la substituabilité des moyens de calcul contribuent à la liberté effective.

---

## 2. Dépasser le modèle du pod : PrivAI et le protocole Solid

Dans l'histoire de la résistance au Web centralisé, le projet **Solid** initié par Tim Berners-Lee a représenté une avancée conceptuelle majeure : rendre à l'utilisateur le contrôle de ses données personnelles en les hébergeant dans des espaces décentralisés (*Personal Online Data Stores* ou *Pods*), la plateforme devant demander l'accès à ces données pour chaque service.

PrivAI salue cet effort pionnier mais constate ses limites face à l'âge des modèles génératifs et agentiques.

| Dimension | Approche Solid (Web décentralisé) | Approche PrivAI (Souveraineté cognitive) |
|---|---|---|
| **Objet central** | Les données statiques (fichiers, contacts, profils). | L'agence, les représentations, le calcul et les actes opposables. |
| **Lieu d'action** | Où sont stockées les données (Pod personnel). | Qui exécute l'inférence et sous quelle chaîne de mandat. |
| **Modèle d'accès** | Autorisation de lecture/écriture via API. | Projection cognitive bornée KYS et non-substitution politique. |
| **Imputabilité** | Gestionnaire de clés cryptographiques. | Reçus probatoires, traçabilité des actes et chaîne de responsabilité. |

PrivAI ne se contente pas de sanctuariser le lieu du stockage : il sanctuarise **le moteur d'inférence et la chaîne de décision**. Avoir ses données dans un coffre personnel ne protège de rien si, pour les analyser ou répondre à une convocation administrative, on est obligé de les envoyer dans le modèle propriétaire d'un tiers dont les conditions de traitement et de conservation doivent être examinées.

---

## 3. Le salut par les modèles ouverts et le calcul local

La ligne de défense de la souveraineté humaine repose sur le développement vigoureux et non négociable de **l'écosystème open-weights et local-first** :

1. **L'émancipation du modèle local :** L'optimisation algorithmique, la quantification (4-bit, 2-bit) et les progrès des puces grand public permettent désormais d'exécuter des modèles de plusieurs dizaines de milliards de paramètres sur des ordinateurs individuels ou des serveurs locaux associatifs.
2. **La réduction des dépendances distantes :** Un modèle effectivement exécutable hors ligne réduit l'exposition aux changements de conditions d'un service distant et aux coupures de réseau. Il reste dépendant du matériel, de l'énergie et des logiciels nécessaires à son fonctionnement.
3. **La transparence intégrale des poids :** Les poids publics facilitent l'inspection indépendante, mais ne prouvent pas à eux seuls l'absence de portes dérobées, de comportements indésirables ou de télémétrie extractive. L'ensemble du système et ses dépendances doivent être éprouvés.

La souveraineté cognitive n'est pas un slogan : c'est un poste de calcul personnel, relié à une énergie maîtrisée, exécutant un modèle inspectable, au service d'un esprit libre.

---

## 4. La géopolitique du silicium et les économies d'échelle

Les modèles de frontière mobilisent des investissements importants en calcul, énergie et compétences. Cette concentration peut créer des barrières à l'entrée et des dépendances envers un nombre limité de fournisseurs. Elle ne démontre pas à elle seule une intention concertée de monopoliser la cognition humaine.

Les chaînes de production des accélérateurs avancés présentent des points de concentration, notamment dans la lithographie EUV (ASML) et la fabrication de puces avancées (TSMC, entre autres). La dépendance varie selon les composants, les procédés et les usages. La maîtrise des infrastructures ne suppose pas de produire localement chaque composant : elle exige de pouvoir identifier les dépendances critiques, choisir des alternatives et organiser la continuité de service.

PrivAI propose donc une informatique cognitive proportionnée aux besoins réels, associant moyens personnels, services substituables et mutualisation coopérative.

---

## 5. Les petits modèles et la frugalité computationnelle

Les modèles à poids ouverts de quelques milliards de paramètres, associés à la quantification et à des moteurs adaptés, rendent certaines tâches d'assistance accessibles sur du matériel individuel. Leur pertinence dépend de la tâche : extraction documentaire, rédaction, raisonnement ou exécution d'outils ne requièrent pas nécessairement les mêmes capacités.

Un modèle de huit milliards de paramètres quantifié à quatre bits représente théoriquement environ quatre milliards d'octets de poids, hors métadonnées, cache de contexte et mémoire de travail. Cette estimation n'est ni une mesure de la mémoire totale requise ni une garantie de débit ou de consommation électrique. Les performances doivent être mesurées pour un modèle, un matériel, un moteur et un contexte identifiés.

L'enjeu est de déterminer quelles capacités peuvent être exercées localement à un coût acceptable, et lesquelles nécessitent encore des ressources complémentaires. PrivAI ne dispose pas, dans cette première édition, d'un banc d'essai comparatif suffisant pour fixer un seuil universel.

---

## 6. Fédérations de calcul citoyen et inférence vérifiable (RAIX)

Pour les tâches qui excèdent les moyens personnels, PrivAI explore la mutualisation coopérative, notamment à travers les travaux sur la Potentique du calcul et le protocole proposé RAIX (*Resource Allocation for Inferred eXecution*).

1. **Mutualiser les capacités disponibles :** agréger des ressources de calcul volontaires ou rémunérées, selon des règles de gouvernance et d'allocation explicites.
2. **Éprouver la vérifiabilité :** étudier les preuves cryptographiques d'exécution et les contrôles croisés. L'intégrité du calcul, la confidentialité des données et la justesse du résultat sont des propriétés distinctes, à démontrer séparément.
3. **Réduire les dépendances captives :** rendre les fournisseurs substituables et vérifier la continuité de service en cas de retrait ou de panne.

Ces propositions constituent un programme de travail, non une attestation de garanties déjà obtenues. Il reste à établir les modèles de menace, les coûts, les limites et les résultats reproductibles des mécanismes envisagés.
