---
title: "Revue interne — La Présomption d'Opacité Fautive"
description: "Contrôle interne corrélé selon les contrats Redactor/Reviewer et dispositions du Redactor."
author: unknown
affiliation: "Institut Mariani / C.O.R.S.I.C.A."
date: '2026-12-19'
last_modified_at: '2026-12-19'
version: '0.1'
status: "working-paper — revue interne corrélée"
license: CC BY-SA 4.0
language: fr
canonical_url: "https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/research/reviews/review_internal_presomption_opacite_fautive.md"
document_role: derived
document_kind: review
visibility: public
lifecycle_state: working
update_policy: UP-DEFAULT-REVIEWED
generated_by: "ChatGPT — même exécuteur que le Redactor"
source_document: research/presomption_opacite_fautive.md
provenance:
  origin_type: conversation
  origin_repository: unknown
  origin_ref: unknown
  origin_date: '2026-12-19'
  derived_from:
    - research/presomption_opacite_fautive.md
    - https://github.com/JeanHuguesRobert/cogentia/blob/031f1e54b1dcddf4745c2cff8363331cf5ba132e/prompts/reviewer.md
    - https://github.com/JeanHuguesRobert/cogentia/blob/031f1e54b1dcddf4745c2cff8363331cf5ba132e/prompts/redactor.md
review:
  status: unreviewed
  reviewed_by: []
---

# Revue interne corrélée et dispositions du Redactor

## Déclaration de décorrélation

M�me exécuteur ChatGPT que le rédacteur, ayant connaissance de tout l'échange, des sources et des résultats. Corrélation forte ; aucune indépendance revendiquée. Le contrôle applique les contrats [Reviewer](https://github.com/JeanHuguesRobert/cogentia/blob/031f1e54b1dcddf4745c2cff8363331cf5ba132e/prompts/reviewer.md) et [Redactor](https://github.com/JeanHuguesRobert/cogentia/blob/031f1e54b1dcddf4745c2cff8363331cf5ba132e/prompts/redactor.md), version 0.5 du Redactor, sans simuler un second agent. Le frontmatter de l'article reste `unreviewed`. Périmètre : texte, sources et tests des deux dépôts aux révisions indiquées, documentation METR, textes juridiques et références académiques citées, scan ciblé OCDS. Pas d'audit financier ni de reproduction par un tiers.

Le risque de corrélation principal est de confondre l'élégance des primitives, leur réussite sur le terrain de l'auteur et la facilité de déploiement dans une institution existante.

## 1. Résumé

Le texte présente un témoin d'existence, mesure la charge des opérations locales, vérifie une composition récursive, et en déduit une proposition réfutable de déplacement de la charge de justification. La proposition normative ne se déduit pas de l'expérience sans la prémisse du devoir de rendre compte.

## 2. Erreurs et dispositions

| ID | Observation | Disposition | Contrôle de clôture |
|---|---|---|---|
| E1 | Le premier brouillon qualifiait de « concurrente » une allocation testée séquentiellement. | corrected | Le texte dit « supplémentaire » ; aucune concurrence mesurée n'est revendiquée. |
| E2 | La première invocation du script avec un chemin relatif voisin a échoué, car les chemins réels des dépôts ne sont pas voisins. | corrected | Le script demande un chemin explicite ; l'expérience réussie utilisait un chemin absolu. La recette de reproduction clone deux dépôts voisins dans un environnement distinct. |
| E3 | La recette de tests Cogentia supposait un checkout qui n'était pas créé par la recette précédente. | corrected | Les commandes ajoutent le clone et le checkout immuable de Cogentia. |

## 3. Objections et concessions

| ID | Objection / limite | Disposition | Critère |
|---|---|---|---|
| O1 | Une empreinte locale ne résiste pas à elle seule à un administrateur qui réécrit contenu et empreinte. | conceded:bounding | Section 3.5 distingue le modèle de menace. La preuve d'existence n'en dépend pas. |
| O2 | Les références de mandat de l'acte expérimental sont synthétiques. | conceded:bounding | Sections 3.3 et 3.5 séparent imputation et suites de validation d'autorité. |
| O3 | La composition récursive ne suffit pas à démontrer le coût complet de migration de l'État. | conceded:load-bearing | Ouvert pour H4 dans sa version forte ; H1–H3 n'en dépendent pas. Exiger une intégration réelle et une comptabilité de coût. |
| O4 | La couverture des actes réels, la détection des omissions et l'accès effectif du mandant ne sont pas établis. | conceded:load-bearing | Ouvert pour la garantie de responsabilité de bout en bout ; programme expérimental section 7. |
| O5 | La modicité des ressources financières de l'auteur est un témoignage, pas un coût complet audité. | conceded:load-bearing | Ouvert pour une comparaison économique institutionnelle forte. |
| O6 | Une présomption de volonté ne constitue pas un résultat empirique sur une intention particulière. | integrated | Sections 5 et 6 : prémisse normative, contradictoire, réfutabilité. |

## 4. Symétrie, concepts stabilisés et dérives

Le document est lisible indépendamment de la connaissance de COP : preuve locale, composition, présomption normative et réfutation sont séparées. La reproduction technique requiert les dépôts externes indiqués. Concepts stabilisés : obligation attachée au rôle, trace / effet / imputation, contrôle pendant le mandat, différence entre absence de trace et volonté présumée. Concept fragile : « trivial » ne vaut pas mesure du coût complet d'intégration ; le texte en précise le sens. Aucune présomption pénale nouvelle n'est proposée.

## 5. Booster, blind spots et état de l'art

- B1 : partir d'un processus déjà informatisé, plutôt que réécrire tous les systèmes administratifs. **integrated** — section 4.4 ; test : mesurer une intégration limitée et la vérifiabilité de ses effets.
- B2 : les dispositifs publics existants constituent un terrain de coopération ; leur omission aurait réduit artificiellement l'espace des solutions. **integrated** — art. R2196-1 et OCDS dans la section 4.4. Scan ciblé au 19 décembre 2026 ; pas d'inventaire exhaustif du secteur.
- B3 : la croissance de l'horizon des tâches IA ne mesure pas directement une baisse du coût administratif. **conceded:bounding** — section 4.3, estimation METR et portée de l'indicateur. Aucun besoin d'extrapolation pour la preuve actuelle.

## 6. Continuation et rapport de rendement

Trois corrections (E1–E3) ; trois concessions de portée (O1, O2, B3), trois concessions restant ouvertes pour la version forte (O3–O5), une intégration normative (O6), deux intégrations méthodologiques (B1–B2). Risque de corrélation explicite. Aucun arbitrage de critique externe effectué. Le design In The Open implique une publication précoce de la version et du présent rapport, pas une certification. La revue adverse devra reproduire les tests, tenter de les réfuter, et examiner en priorité O3–O5. Les objections et réponses ultérieures devront rester consultables avec la révision à laquelle elles se rapportent.

## 7. Contrôle de livraison

Article et rapport en Markdown à noms stables, script de reproduction distinct. Vérification des frontmatters par le CLI canonique et vérification Git avant publication ; les résultats de cette dernière opération relèvent du reçu d'exécution, non d'une affirmation anticipée de cette revue.
