---
title: "DIASPORA — Rayonnement et missions contributives"
date: 2026-12-27
language: fr
status: working-paper
document_role: annex
visibility: public
license: CC BY-SA 4.0
provenance:
  origin_ref: https://github.com/JeanHuguesRobert/barons-Mariani/issues/96#issuecomment-8128598240
---

# Annuaire et Rayonnement

La décision du Principal est de réaliser les deux missions de DIASPORA : recenser et relier les Corses du monde entier et faire rayonner les savoir-faire locaux, en ouvrant la coopération aux Amis de la Corse. La mission proposée n'est pas un ordre. Un participant peut agir, transmettre l'exemplaire, le reproduire avec une identité distincte ou proposer un autre chemin. Le Réel Répond par les observations et les contributions, pas par des résultats supposés.

## Ressources et programmes initiaux

- **I Corsi** : [annuaire](../web/directory.html), [contribution volontaire](../web/contribute.html). Ne pas inférer l'origine d'un nom ; distinguer présence documentaire et inscription consentie.
- **1755** : [Livre Vivant spécialisé](https://1755.acorsica.org/), [mission scientifique Janus](../../1755/missions/mj-1755-01.md). Partager, traduire et discuter les textes en conservant la provenance ; la lecture ne suppose pas d'adhésion politique.
- **U Brucciu** : [filière AOP](https://aop-brocciu.com/), [document unique publié au JOUE en 2014](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=OJ:C:2014:316:FULL). Le savoir-faire comporte l'ajout de lait entier au lactosérum. L'hypothèse Booster du Principal (effet organoleptique disproportionné d'un petit apport) n'est pas établie : comparer sous contrôle professionnel plusieurs proportions et mesurer rendement, texture, goût à l'aveugle et conditions. Les adaptations locales ne revendiquent pas l'AOP. Rechercher la coopération avec les traditions voisines, notamment ricotta et myzithra. Constituer progressivement un dossier multilingue et les protocoles reproductibles.
- **U Figatellu** : [document unique IGP de 2021](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:52021XC1015(03)), [enregistrement de 2023](https://eur-lex.europa.eu/eli/reg_impl/2023/1546/oj), [ANSES — hépatite E](https://www.anses.fr/fr/article/lhepatite-e). Le savoir-faire de valorisation du foie inclut hachage, assaisonnement, fumage et séchage ; les produits au foie cru ne doivent pas être consommés crus et doivent être cuits à cœur. Les reproductions et adaptations sont à documenter avec des professionnels compétents ; aucune recette sanitaire validée par ce chantier n'est encore produite.

## Parcours procédural et généralisation

[Choisir une mission](../web/campaigns.html) → service contributif existant → déclaration d'exemplaire et QR → support imprimable → circulation volontaire → contribution en attente → revue → éventuelle intégration éditoriale → nouvelles projections.

Le modèle de campagne est lié au registre effectif par [data/campaigns.json](../data/campaigns.json). Les références d'exemplaire et les secrets restent dans les registres compétents ; pas de registre local parallèle. La [Bouteille à la Mer](../../../musee-mariani/methodes/bouteille_a_la_mer.md) porte une mission ; l'impression d'un PDF ne prouve pas sa fabrication ni sa circulation. La presse des Livres Vivants nécessite une édition précisément identifiée ; aucune édition Diaspora gelée n'est présumée. Le tract autonome permet un premier test sans attendre ce gel. La [Factory et ses liaisons contributives](https://github.com/JeanHuguesRobert/cogentia/blob/main/scripts/lib/living-book-factory/BIOGRAPHY.md) permettront de projeter les retours revus.

## Liaison générique Livre Vivant ↔ campagne

Le catalogue éditorial public `data/campaigns.json` représente les références et descriptions observées du service. Les sélections de chaque Livre sont explicites dans `projections/campaign-bindings.json` et les pages sont générées par la Factory. 1755 et Diaspora sélectionnent le même UUID de campagne, sans dupliquer les missions. L’association à un Livre n’attribue pas automatiquement la biographie des exemplaires : la liaison contributive individuelle demeure distincte.

## Mesure et seuils

Compter séparément missions disponibles, déclarations d'exemplaires, matérialisations attestées, contributions reçues, qualifiées et effectivement intégrées. Un résultat ignoré demeure inconnu. Pas de profilage des détenteurs. Une reconnaissance scientifique ou institutionnelle se documente par sa source ; une reproduction locale par son protocole et ses observations. Le 27 décembre, quatre campagnes et seize missions ont été créées et relues via l'API ; aucun résultat de terrain n'est allégué. Le service reste un pilote ; les expériences humaines et les coopérations réelles doivent orienter les prochains incréments.
