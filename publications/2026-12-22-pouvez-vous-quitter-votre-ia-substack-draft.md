---
title: "Pouvez-vous quitter votre intelligence artificielle ?"
subtitle: "Un test simple à comprendre, une liberté difficile à garantir : emporter son jumeau numérique"
description: "Proposition éditoriale PrivAI : distinguer export des conversations, portabilité de la mémoire et continuité vérifiable de l'agence personnelle."
author: "Jean Hugues Noël Robert, baron Mariani — attribution candidate, non validée"
date: "2026-12-22"
version: "0.1-candidate"
language: fr
license: CC BY-SA 4.0
document_role: adapted
document_kind: substack-article-draft
visibility: internal-draft
lifecycle_state: working
status: "package_prepared — not published, not sent"
update_policy: UP-DEFAULT-REVIEWED
human_validation_required: true
source_repository: JeanHuguesRobert/barons-Mariani
source_path: projects/privai/cases/case-01-migration-tested-twin.md
source_commit: 105ddb7c8bc60e2fb9bdd42da7de192638682a6b
derived_from:
  - https://github.com/JeanHuguesRobert/barons-Mariani/blob/105ddb7c8bc60e2fb9bdd42da7de192638682a6b/projects/privai/cases/case-01-migration-tested-twin.md
form: substack-essay
persona: "Principal — proposed editorial voice, subject to review"
audience: "Utilisateurs d'assistants IA souhaitant préserver leur mémoire et leurs capacités"
platform: substack
publication:
  destination: "Les Carnets du baron Mariani"
  subdomain: jeanhugues
  draft_status: package_prepared
  author_reviewed: false
  published: false
review:
  status: unreviewed
  reviewed_by: []
provenance:
  origin_type: repository
  origin_repository: JeanHuguesRobert/barons-Mariani
  origin_ref: 105ddb7c8bc60e2fb9bdd42da7de192638682a6b
  origin_date: "2026-12-22"
  derived_from:
    - https://github.com/JeanHuguesRobert/barons-Mariani/blob/105ddb7c8bc60e2fb9bdd42da7de192638682a6b/projects/privai/cases/case-01-migration-tested-twin.md
continuations:
  - https://github.com/JeanHuguesRobert/cogentia/issues/390
  - https://github.com/JeanHuguesRobert/ubikia/issues/45
---

# Pouvez-vous quitter votre intelligence artificielle ?

Imaginez que demain, pour une raison quelconque, vous décidiez de changer d'assistant d'intelligence artificielle.

Le nouvel assistant est excellent. Il est peut-être même meilleur que le précédent.

Mais il ne vous connaît pas.

Il ignore les projets sur lesquels vous travaillez depuis des mois, les décisions que vous avez prises, vos méthodes, les tâches que vous avez suspendues et les limites que vous aviez fixées à son prédécesseur.

**Changer d'intelligence artificielle ne devrait pas signifier recommencer sa vie numérique.**

## Posséder sa mémoire ne suffit pas

Exporter ses conversations est utile. Mais une archive de conversations n'est pas encore un assistant capable de reprendre un travail.

Imaginez que vous changiez de secrétaire. Lui remettre les archives de votre ancien secrétaire est une chose. Lui permettre de savoir ce qui est en cours, ce qui a été décidé, ce qu'il a le droit de faire et ce qu'il ne doit plus faire en est une autre.

La différence devient fondamentale lorsque l'assistant commence à agir en votre nom, avec des outils, des responsabilités et des limites.

C'est précisément le problème que nous étudions dans le cadre de PrivAI, à l'Institut Mariani.

L'objectif n'est pas de construire une intelligence artificielle qui serait la seule à pouvoir vous comprendre. C'est de vous permettre de mobiliser plusieurs intelligences artificielles sans abandonner votre propre continuité.

## Huit choses à emporter

Notre proposition expérimentale, PrivAI Migration-Tested v0.1, identifie huit éléments dont la conservation doit être vérifiée lorsque vous changez d'environnement :

- Votre identité et votre rôle : qui donne les instructions ?
- Vos mandats : ce que l'agent peut faire, dans quelles limites, avec quel budget et jusqu'à quand.
- La persona : les méthodes, préférences et instructions qui déterminent sa manière de vous assister.
- Votre mémoire source : les documents, leurs références et leur provenance.
- Les traces de ses actes : ce qui a réellement été fait, par opposition à ce qui a seulement été envisagé.
- Les travaux en suspens : ce qui doit pouvoir reprendre sans recommencer.
- Les capacités et les canaux : les outils disponibles et les permissions effectivement accordées.
- Les dépendances résiduelles : ce qui ne peut pas être transféré, ce qui doit être remplacé et ce qui sera perdu.

Il ne s'agit pas de rendre deux modèles identiques. Ils ne répondront pas nécessairement de la même façon.

Il s'agit de vérifier que le changement de modèle ne vous fait pas perdre votre mémoire, votre autorité ni votre capacité d'agir.

## Une épreuve à réaliser, pas une promesse à croire

Le test proposé est reproductible en principe : partir d'un agent synthétique, lui faire accomplir un acte réversible, suspendre un travail et révoquer une autorisation ; exporter son état ; le restaurer ailleurs ; vérifier l'intégrité de la mémoire, reprendre le travail et constater que l'autorisation révoquée demeure révoquée.

Les pertes et les dépendances non transférables doivent être déclarées, pas dissimulées.

À ce stade, le dossier public décrit le protocole candidat. Il ne contient pas encore de reçu attestant une migration complète réussie. C'est cette preuve que nous cherchons à obtenir, et à rendre reproductible par d'autres.

## Faites vous-même le premier pas

Si vous utilisez régulièrement un assistant IA, choisissez un projet sur lequel vous travaillez déjà. Demandez-lui de vous remettre, dans un format que vous pourrez conserver hors de sa plateforme, un état du travail : sources, décisions, tâches restantes et autorisations. Relisez cet état, retirez les informations confidentielles inutiles et essayez de le reprendre dans un autre environnement.

Qu'avez-vous conservé ? Qu'avez-vous perdu ? Qu'avez-vous dû réexpliquer ?

Ce petit exercice n'est pas la certification d'un jumeau numérique. Il permet de commencer à observer votre dépendance réelle.

Vous pouvez également demander à votre assistant d'explorer [notre Corpus public](https://corpus.fractavolta.com/) et de retrouver le protocole PrivAI Migration-Tested. Demandez-lui de distinguer ce qui est proposé de ce qui a été démontré, puis de rechercher les travaux voisins et les moyens de les faire coopérer.

- [Le cas de portabilité du jumeau numérique](https://github.com/JeanHuguesRobert/barons-Mariani/blob/105ddb7c8bc60e2fb9bdd42da7de192638682a6b/projects/privai/cases/case-01-migration-tested-twin.md)
- [Le protocole ouvert PrivAI Migration-Tested v0.1](https://github.com/acorsica/privai/blob/main/conformance/migration_tested_v0.1.md)
- [Contribuer à nos travaux](https://corpus.fractavolta.com/contribuer)

Si vous avez déjà expérimenté la migration d'un assistant ou une mémoire commune à plusieurs modèles, votre expérience nous intéresse. Nous cherchons des partenaires, des contre-exemples et des améliorations reproductibles.

**L'indépendance ne consiste pas à se passer des intelligences artificielles. Elle consiste à pouvoir en changer sans perdre ses propres capacités.**
