---
title: "Et si demain votre intelligence artificielle disparaissait ?"
subtitle: "Après les photos perdues et les téléphones volés, le risque de perdre sa mémoire de travail"
description: "Proposition éditoriale PrivAI : restaurer sa mémoire de travail et sa capacité d’agir après une perte soudaine d’accès à son assistant habituel."
author: "Jean Hugues Noël Robert, baron Mariani — attribution candidate, non validée"
date: "2026-12-22"
version: "0.3-candidate"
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

# Et si demain votre intelligence artificielle disparaissait ?

Presque chacun d'entre nous a connu, directement ou dans son entourage, cette mésaventure : un album de photos a disparu. Un disque dur est tombé en panne, un téléphone a été perdu ou volé. Et il n'existait pas de copie exploitable.

Racheter un téléphone est facile. Retrouver les photos de vingt années de vie l'est beaucoup moins.

Imaginez maintenant que demain matin, vous ne puissiez plus accéder à votre assistant d'intelligence artificielle habituel.

Une panne, un compte devenu inaccessible, un service interrompu : peu importe la cause. Vous ne pouvez même plus lui demander de vous remettre ce qu'il sait de vous.

Vous pouvez ouvrir un compte auprès d'un autre fournisseur. Le nouvel assistant est peut-être excellent.

Mais il ne vous connaît pas.

Il ignore les projets sur lesquels vous travaillez depuis des mois, les décisions que vous avez prises, vos méthodes, les tâches que vous avez suspendues et les limites que vous aviez fixées à son prédécesseur.

**Le jour où l'on perd l'accès à son intelligence artificielle, il est trop tard pour lui demander de sauvegarder sa mémoire.**

## Retrouver ses capacités, pas seulement ses fichiers

Lorsqu'un téléphone est correctement sauvegardé, son remplacement permet de retrouver une partie essentielle de son environnement familier : contacts, photos, applications et réglages. Encore faut-il pouvoir restaurer cette sauvegarde.

Pour un assistant personnel, le problème est plus vaste. Exporter ses conversations est utile. Mais une archive de conversations n'est pas encore un assistant capable de reprendre un travail.

Imaginez que vous deviez remplacer soudainement votre secrétaire. Lui remettre les archives de son prédécesseur est une chose. Lui permettre de savoir ce qui est en cours, ce qui a été décidé, ce qu'il a le droit de faire et ce qu'il ne doit plus faire en est une autre.

C'est précisément le problème que nous étudions dans le cadre de PrivAI, à l'Institut Mariani.

La sauvegarde doit exister avant la panne, rester accessible indépendamment du service perdu et permettre une restauration vérifiée.

Appelons cela le **Cognitive Backup**, ou sauvegarde cognitive : non pas seulement sauvegarder des fichiers, mais préserver ce qui permet de retrouver sa capacité de travailler avec une autre intelligence artificielle.

## Huit choses à sauvegarder

Notre proposition expérimentale, PrivAI Migration-Tested v0.1, identifie huit éléments dont la conservation doit être vérifiée lorsque vous changez d'environnement :

- Votre identité et votre rôle : qui donne les instructions ?
- Vos mandats : ce que l'agent peut faire, dans quelles limites, avec quel budget et jusqu'à quand.
- La persona : les méthodes, préférences et instructions qui déterminent sa manière de vous assister.
- Votre mémoire source : les documents, leurs références et leur provenance.
- Les traces de ses actes : ce qui a réellement été fait, par opposition à ce qui a seulement été envisagé.
- Les travaux en suspens : ce qui doit pouvoir reprendre sans recommencer.
- Les capacités et les canaux : les outils disponibles et les permissions effectivement accordées.
- Les dépendances résiduelles : ce qui ne peut pas être transféré, ce qui doit être remplacé et ce qui sera perdu.

Il ne s'agit pas de rendre deux modèles identiques. Il s'agit de retrouver vos propres capacités, sans que la restauration rétablisse par erreur une permission que vous aviez révoquée.

## Une épreuve à réaliser avant le sinistre

Le premier scénario à éprouver est celui de la perte soudaine d'accès. Un changement volontaire de fournisseur est un autre scénario, plus favorable puisque l'ancien assistant peut encore participer à la migration.

Pour simuler la disparition sans perdre réellement quoi que ce soit, partons d'un agent synthétique. Faisons-lui accomplir un acte réversible, suspendre un travail et révoquer une autorisation. Préparons une sauvegarde indépendante. Puis, sans consulter l'environnement d'origine, restaurons le paquet dans un autre environnement.

Vérifions l'intégrité de la mémoire, reprenons le travail et constatons que l'autorisation révoquée demeure révoquée. Mesurons aussi ce qui a été perdu et le temps nécessaire pour retrouver une capacité de travail utile.

À ce stade, le dossier public décrit le protocole candidat. Il ne contient pas encore de reçu attestant une migration complète réussie. La simulation d'une perte d'accès est une application proposée de cette épreuve, et non un résultat déjà obtenu.

## Faites le test avec votre propre assistant

Choisissez un projet sur lequel vous travaillez déjà. Demandez à votre assistant habituel de vous remettre un état du travail que vous pourrez conserver hors de sa plateforme : sources, décisions, tâches restantes et autorisations.

Relisez cet état, retirez les informations confidentielles inutiles et conservez-en une copie accessible indépendamment de votre compte. Essayez ensuite de reprendre le travail avec un autre assistant, sans solliciter le premier.

Combien de temps vous faut-il pour redevenir opérationnel ? Qu'avez-vous perdu depuis la dernière sauvegarde ? Que devez-vous réexpliquer ?

Ce petit exercice ne constitue pas une qualification complète de votre jumeau numérique. Mais il vous permet de mesurer dès aujourd'hui une partie de votre dépendance réelle.

Vous pouvez également demander à un assistant d'explorer [notre Corpus public](https://corpus.fractavolta.com/) et de retrouver le protocole PrivAI Migration-Tested. Demandez-lui de distinguer ce qui est proposé de ce qui a été démontré, puis de rechercher les travaux voisins et les moyens de les faire coopérer.

- [Le cas de portabilité du jumeau numérique](https://github.com/JeanHuguesRobert/barons-Mariani/blob/105ddb7c8bc60e2fb9bdd42da7de192638682a6b/projects/privai/cases/case-01-migration-tested-twin.md)
- [Le protocole ouvert PrivAI Migration-Tested v0.1](https://github.com/acorsica/privai/blob/main/conformance/migration_tested_v0.1.md)
- [Contribuer à nos travaux](https://corpus.fractavolta.com/contribuer)

Si vous avez déjà perdu l'accès à un assistant ou expérimenté une restauration indépendante, votre expérience nous intéresse. Nous cherchons des partenaires, des contre-exemples et des améliorations reproductibles.

**Votre assistant est remplaçable. Ce que vous avez construit avec lui doit pouvoir lui survivre.**
