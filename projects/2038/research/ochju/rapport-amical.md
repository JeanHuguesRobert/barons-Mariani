---
title: Rapport amical à L’OCHJU — contributions et objections
status: working-paper
language: fr
date: '2026-12-20'
last_modified_at: '2026-12-20'
author: unknown
ai_assisted_by: [ChatGPT GPT-6.2]
document_role: derived
document_kind: research-report
visibility: public
lifecycle_state: working
provenance:
  origin_type: repository
  origin_ref: https://github.com/JeanHuguesRobert/barons-Mariani/issues/180
review:
  status: unreviewed
  reviewed_by: []
---

# Rapport amical à L’OCHJU

**Document de travail — non transmis — destiné à la relecture du Principal.**

Nous tenons à remercier les personnes qui rendent publiques les investigations de L’OCHJU. Dans le cadre de Corsica2038, nous examinons vos travaux afin d’en réutiliser les connaissances solides, de comprendre les problèmes territoriaux et de rechercher des solutions effectives. Nous appliquons à nos propres propositions les mêmes exigences qu’aux vôtres. Nos observations sont des contributions ouvertes à votre contradiction, non un jugement sur vos intentions.

## Dossier 02 — Fiscalité

Source : [enquête fiscale](https://fsucieta.github.io/enquetes/02-le-mythe-des-subventions/), version récupérée le 20 décembre 2026 à 13:22:44 UTC, SHA-256 `b9e8fe5af12d7c46573178c58beea435e6cf85dedc6c9f7c6ad35b2e40cb1c09`. [Registre de recherche](d02.yaml), [script reproductible](reproduce_d02.py).

| Référence | Observation | Proposition ou question |
|---|---|---|
| OCHJU-D02-O02, section 1 | Les chiffres IRCOM publiés correspondent à la somme des cellules communales disponibles. Le total officiel régional est 218 066 foyers et 418 797 894 EUR, contre 218 019 et 418 738 128 EUR. Sept effectifs et huit montants communaux sont non communiqués. | Employer le total régional. Nous avions initialement commis la même erreur de portée avant de renforcer notre test. |
| OCHJU-D02-O01, section 7 | 809 150 000 / 218 019 donne 3 711,37 EUR, et non 4 919. Le dénominateur implicite est environ 164 495. | Pourriez-vous préciser le nombre, la définition et le millésime des ménages ou foyers retenus ? |
| OCHJU-D02-O03, sections 2 et 7 | Les treize postes totalisent bien 809,15 M EUR. Le détail foncier totalise 77,92 M EUR, le tableau en indique 77,47 ; la CSI figure dans le détail et séparément au tableau. | Fournir la réconciliation des deux montants, la formule et le périmètre de chaque poste ; vérifier les chevauchements avec les 420 M EUR initiaux. |
| OCHJU-D02-O04, section 4 | Le gel de la dotation de base de 187 M EUR est documenté. Le CGCT L4425-26 prévoit une évolution comme la DGF, pas directement comme l’IPC. Les dotations exceptionnelles doivent être distinguées du montant de base. | Séparer scénario d’indexation sur les prix, règle juridique et crédits effectivement exécutés ; préciser la série d’inflation utilisée. |
| OCHJU-D02-O05, section 2 | CGI 1644 : les frais de 1641 s’ajoutent au produit destiné aux collectivités. Une recette brute de frais ne constitue pas en elle-même un bénéfice net. | Distinguer charge du contribuable, produit des collectivités, recettes de l’État et coûts/dégrèvements. Reconstituer les bases par taxe. |

Sources officielles des deux dernières observations, consultées via recherche Web le 20 décembre 2026 (pas de snapshot local de Légifrance, accès direct refusé) : [CGCT L4425-26](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000033451089/2026-08-01), [CGI 1644](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006306858), [Sénat rapport 488](https://www.senat.fr/rap/r22-488/r22-4886.html), [Sénat PLF 2026](https://www.senat.fr/rap/l25-312/l25-3129.html). Les crédits annoncés ne sont pas assimilés à des paiements exécutés.

### Actualisation de l’objection O04 — 20 décembre 2026

La contestation de la non-indexation est renforcée par l’actualité. Le [rapport sénatorial sur le PLF 2027 initial](https://www.senat.fr/rap/l26-156-326/l26-156-3264.html) relève la disparition du complément exceptionnel de 60 M EUR ; le [communiqué du Conseil exécutif du 15 décembre](https://www.isula.corsica/attachment/2939950/) et le [rapport sénatorial de nouvelle lecture](https://www.senat.fr/rap/r26-284/r26-28412.html) documentent le retour de seulement 20 M EUR dans le texte gouvernemental. Le [compte rendu de Corse Net Infos de la réunion du 17 décembre](https://app.corsenetinfos.corsica/lactu-regionale/i/99090475/dotation-de-continuite-territoriale-letat-maintient-finalement-la-rallonge-de-60-millions-deuros) rapporte ensuite une perspective de versement de 40 M EUR via le solde de gestion 2026 en complément des 20 M EUR. L’acte financier et le paiement ne sont pas encore vérifiés. Cette évolution postérieure au dossier de novembre n’est pas une erreur imputable à ses auteurs. Elle appelle une actualisation commune, notamment sur la pérennité des moyens et leur effet sur les services de transport.

### Deux observations complémentaires : recettes et PEI

**O06 — Réconciliation des recettes.** Dans la section 1, les quatre composantes annoncées donnent 750 + 418,74 + 240 + 170 = 1 578,74 M EUR, soit 128,74 M EUR au-dessus du total annoncé. Pourriez-vous préciser le passage entre les composantes et le total ? Cette question porte sur la cohérence interne, non sur la valeur réelle des recettes. Votre référence au rapport Autonomia 2023/E4/172 est utile : [la copie du rapport](https://politique.pappers.fr/commune/document/ded17da3b972a55ab625f02965e6f40c) précise que les 897 et 891 M EUR sont des estimations 2021 portant sur les recettes hors impôts affectés et les transferts courants aux collectivités, à corroborer. Ce périmètre ne suffit pas à établir un solde global.

**O07 — PEI.** Le rapport 420/70 = 6 est exact sous ses hypothèses, mais le solde de 420 M EUR n’est pas établi et le chiffre de 70 M EUR est une moyenne théorique fondée sur un plafond. Le [rapport de la Cour des comptes de juin 2023](https://www.ccomptes.fr/fr/publications/les-enseignements-du-programme-exceptionnel-dinvestissements-en-faveur-de-la-corse) distingue la fin du PEI et le PTIC qui lui succède à partir de 2021. Le [rapport routier de 2026](https://www.ccomptes.fr/fr/documents/83756) rappelle une programmation PTIC proche de 500 M EUR sur 2021–2027. Nous proposons de comparer des flux exécutés de mêmes années, en distinguant programmation, engagements et paiements, sans déduire une créance nette d’une comparaison de périmètres différents. Les deux sources Cour des comptes sont localisées ; dépouillement intégral des tableaux et rapprochement des paiements encore à faire.

**O08 — Publicité foncière.** Le taux global réduit de 0,715 % ne constitue pas un prélèvement uniforme de l'État sur toutes les ventes. Voir [CGI 1594 F quinquies](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000048864675/2024-11-22), [CGI 1647 en 2024](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048637972/2024-01-01) et [BOFiP du 17 juin 2026](https://bofip.impots.gouv.fr/bofip/3311-PGP.html/identifiant%3DBOI-ENR-DMTOI-10-20-20260617). Pourriez-vous préciser le traitement des différents régimes et bénéficiaires dans les 12,94 M EUR annoncés ? Le taux CSI de 0,10 % est documenté par le CGI 881 K, mais le produit effectivement encaissé et son éventuelle répétition restent à vérifier. Le compte financier de la Collectivité de Corse ([rapport 2025E3163, p. 36](https://www.isula.corsica/assemblea/docs/rapports/2025E3163.pdf)) rapporte 79,9 M EUR de DMTO et TPF encaissés en 2024 ; le [DOB 2027, p. 11](https://www.isula.corsica/assemblea/docs/rapports/2026O2-284-annexes.pdf) prévoit 92 M EUR de DMTO et intègre la hausse temporaire du taux standard à 5 %. Ces documents permettent de distinguer recettes locales exécutées et prévisions, sans déduire mécaniquement des recettes d'État. Nous n'avons pas encore reproduit l'assiette DVF.

### Complément DVF à O08 — comparaison de millésimes

Notre reproduction sur les fichiers géolocalisés disponibles le 20 décembre 2026 donne 7 511 mutations et 1 819 429 169,65 EUR pour les valeurs renseignées (35 mutations sans valeur), toutes natures confondues. Vos 7 320 mutations et 1,809 Md EUR sont proches. Nous ne qualifions pas l'écart d'erreur : les mises à jour rétrospectives et filtres peuvent l'expliquer. Pourriez-vous préciser le millésime et les filtres de votre extraction ? [Registre et empreintes](dvf2024.yaml), [script](reproduce_dvf2024.py). Le prix des mutations ne représente pas une assiette fiscale uniforme.

### Précision complémentaire à O08 — bénéficiaires de la TPF

L’article 1647 du CGI dans sa [version applicable en 2024](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048637972/2024-01-01) prévoit des frais d’assiette de 2,37 % du droit départemental normal ou 2,14 % du droit réduit à 0,70 %. Sur une base imposable de 100 000 EUR au taux réduit, 700 EUR correspondent au droit départemental et 14,98 EUR aux frais de l’État. Le taux global arrondi de 0,715 % ne peut donc être intégralement attribué à l’État. Notre [calcul conditionnel DVF](dvf-fiscal-scenario.py) illustre la distinction, sans prétendre reconstituer les recettes effectives : les régimes individuels et assiettes imposables ne sont pas établis. Nous proposons de distinguer explicitement les bénéficiaires et de documenter les encaissements.

## Convergences et coopération possible

L’accès citoyen aux sources territoriales, la transparence des calculs et la recherche d’une autonomie effective sont des sujets communs. Nous souhaiterions notamment examiner avec vous la possibilité de partager des méthodes de reproduction des agrégats, de mieux distinguer constats, hypothèses causales, finalités et mécanismes de solution, et de rendre les corrections réciproques faciles à intégrer. Toute objection à notre propre analyse est bienvenue.

Ce rapport est cumulatif : les nouvelles observations seront ajoutées au fil des dossiers, avec leur statut et les réponses éventuelles. Il ne prétend pas couvrir encore le dossier 02 intégralement.
