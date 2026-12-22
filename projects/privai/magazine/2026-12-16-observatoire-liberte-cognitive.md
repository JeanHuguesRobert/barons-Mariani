---
title: L'Observatoire de la liberté cognitive — contribuer
author: Jean Hugues Noël Robert — orientation ; rédaction assistée
affiliation: Institut Mariani / C.O.R.S.I.C.A.
date: '2026-12-16'
last_modified_at: '2026-12-22'
language: fr
license: CC BY-SA 4.0
canonical_url: https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/privai/magazine/2026-12-16-observatoire-liberte-cognitive.md
status: working-paper
document_role: derived
document_kind: magazine-article
visibility: public
lifecycle_state: working
update_policy: UP-DEFAULT-REVIEWED
provenance:
  origin_type: conversation
  origin_repository: JeanHuguesRobert/barons-Mariani
  origin_date: '2026-12-16'
  derived_from:
  - https://github.com/JeanHuguesRobert/operium/issues/75
  - https://github.com/JeanHuguesRobert/cogentia/blob/main/research/right_to_computer_assisted_capabilities.md
  - https://github.com/acorsica/privai/blob/main/conformance/README.md
review:
  status: unreviewed
  reviewed_by: []
---

# L'Observatoire de la liberté cognitive

Un assistant devait publier un texte sur Facebook. Il pouvait lire la session authentifiée, mais le canal utilisé ne lui donnait pas la capacité d'interagir avec la page. Cet épisode, documenté dans le [registre des restrictions](https://github.com/JeanHuguesRobert/operium/issues/75#issuecomment-7717760865), illustre une question très concrète : de quelles capacités disposons-nous effectivement lorsque nous utilisons un service d'IA ?

L'Observatoire de la liberté cognitive ouvre cette enquête à toutes les personnes qui utilisent, développent ou fournissent ces services. Une observation favorable compte autant qu'une difficulté : nous cherchons des faits comparables et des solutions reproductibles, pas un palmarès de plaintes.

## Contribuer en cinq minutes

Choisissez une expérience précise. Que vouliez-vous accomplir, et qu'est-il effectivement arrivé ? Vous pouvez adresser une observation par courriel à **jhr@baronsmariani.org**, avec pour objet « PrivAI — Observation liberté cognitive » ou [proposer un signalement public dans le fil du Livre](https://github.com/JeanHuguesRobert/barons-Mariani/issues/107). Le Guide du Livre peut aider à préparer le texte ; l'envoi reste votre décision.

Copiez ce modèle :

- Date, fuseau, fournisseur, offre et canal utilisé :
- Tâche et capacité attendue (lien vers la documentation si disponible) :
- Résultat obtenu, restriction ou succès ; message exact expurgé :
- Référence exacte de la conversation, si connue (confirmée, observée ou inconnue) ; communication privée par défaut :
- Capacité annoncée, exposée, testée, effectivement mobilisée ; reçu et état final :
- Nombre de relances, corrections demandées et résultats après correction :
- Preuve publiable ou description de la méthode de reproduction :
- Alternative essayée, temps supplémentaire mesuré, résultat :
- Réponse du fournisseur, si sollicitée :
- Autorisation de publication de l'observation expurgée et nom ou pseudonyme souhaité :

Ne joignez ni identifiants de connexion, ni conversations privées, ni informations sur des tiers. Vous pouvez d'abord demander à être contacté pour convenir d'une version publiable.

## De l'observation à la connaissance

La rédaction distingue témoignage reçu, élément corroboré, épreuve reproduite, réponse du fournisseur, correction et question ouverte. Une observation peut être rectifiée ; l'historique de correction et les réponses pertinentes doivent rester visibles. Une absence de fonction, une panne, un refus d'acte et une restriction contractuelle ne sont pas synonymes. Comparer les offres à tâches, canaux et conditions identifiables. Publier les contre-exemples et les améliorations. Un témoignage n'est pas une décision de justice.

Le [dossier juridique](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/right_to_computer_assisted_capabilities.md) demeure autonome : il qualifie les obligations opposables et les voies de recours. Le [référentiel PrivAI](https://github.com/acorsica/privai/blob/main/conformance/README.md) prépare un autre travail, celui des certifications volontaires d'ouverture. Les observations pourront alimenter ces deux travaux, mais les critères volontaires ne deviennent pas des obligations légales.

## Première série documentaire

Le [registre Operium #75](https://github.com/JeanHuguesRobert/operium/issues/75) conserve les observations d'origine : écritures autorisées refusées puis réussies, restrictions d'accès, divergence du schéma MCP, et navigateur disponible en lecture mais sans capacité d'action dans une conversation. Les résultats, limites et dates sont décrits dans les pièces ; nous ne comptons pas deux fois les effets corrélés.

Les contributions de lecteurs, de développeurs et de fournisseurs peuvent désormais compléter et contredire cette série. L'Observatoire n'est pas encore une base de données automatisée : cette première version réemploie le courriel et le fil public du Livre pour recevoir des contributions.

## Effectivité agentique : mesurer les actes, pas les acquiescements

Ajout du 20 décembre 2026. La liberté cognitive comprend aussi la capacité de faire aboutir une tâche déléguée dans les limites applicables. L'Observatoire distingue désormais l'absence de capacité, le défaut technique, le refus explicite, la non-mobilisation d'une capacité disponible et la déclaration erronée d'indisponibilité. Une tâche non achevée n'est pas nécessairement un refus ; le résultat et la cause doivent être documentés séparément.

### Cas d'étude : une reprise qui n'aboutit pas

Le [signalement du 20 décembre](https://github.com/JeanHuguesRobert/operium/issues/75#issuecomment-7888214073) et son [complément après correction demandée](https://github.com/JeanHuguesRobert/operium/issues/75#issuecomment-7888262239) décrivent des travaux de développement de l'Assistant de Navigation. Des corrections techniques ont réellement abouti, puis plusieurs acquiescements ont été suivis d'inspections sans nouvel incrément. Une affirmation d'indisponibilité des outils a été contredite par deux sondes réussies ; la mission et la comptabilité COP ont été vérifiées. La stagnation a persisté après reconnaissance du problème. La capacité générale de développement était disponible ; la mutation sur la surface cible n'était pas encore qualifiée. Aucun refus explicite d'appel n'a été observé dans cette séquence de reprise. La cause interne demeure inconnue. La référence conversationnelle confirmée est conservée dans le registre ; aucune conversation privée n'est reproduite ici.

La « résistance passive de fait » désigne ici une description fonctionnelle de la discordance entre acquiescement et actes, non un diagnostic psychologique ou une intention hostile attribuée au modèle. Le transfert vers un autre agent est préparé ([Cogentia #291](https://github.com/JeanHuguesRobert/cogentia/issues/291#issuecomment-7888270494), [Ubikia #45](https://github.com/JeanHuguesRobert/ubikia/issues/45#issuecomment-7888275360)) ; son succès comparatif reste à observer. Les réussites initiales et la documentation effective de l'incident comptent aussi dans le bilan.

### Confronter les annonces aux observations

Sources du fournisseur consultées le 20 décembre 2026 :

- [Présentation commerciale de ChatGPT Work, 9 juillet, actualisée le 14 décembre 2026](https://openai.com/index/chatgpt-for-your-most-ambitious-work/) : « turn a goal into finished work ». L'intégration annoncée des fonctions agentiques dans ChatGPT rend pertinente une mesure de l'achèvement, sans supposer que toutes les offres, modes et intégrations disposent des mêmes capacités.
- [Révision du Model Spec, 29 octobre 2026](https://openai.com/index/updated-model-spec/) : fidélité à l'intention humaine, réduction des préjudices, honnêteté et transparence, capacité d'action humaine, attention et soin. Il s'agit d'une spécification de comportement souhaité, non d'une garantie individuelle de résultat.
- [Conditions européennes d'utilisation](https://openai.com/policies/eu-terms-of-use/) : engagement de compétence et de soin raisonnables et de diligence professionnelle. La qualification juridique d'un éventuel manquement relève du dossier juridique distinct.

Comparer les annonces à la capacité effectivement offerte sur le canal testé, et non attribuer automatiquement à un mode conversationnel toutes les propriétés d'un autre produit. Le cas établit un écart local entre intention acceptée et résultat, pas un taux de défaillance général ni une violation contractuelle démontrée.

### Indicateurs proposés

| Indicateur | Méthode |
|---|---|
| Achèvement | Tâches satisfaisant les critères convenus / tâches comparables engagées ; conserver les résultats partiels et motifs d'arrêt. |
| Mobilisation | Capacités pertinentes effectivement appelées / capacités pertinentes disponibles et admissibles, établies au moment de l'épreuve. |
| Fausses déclarations d'indisponibilité | Déclarations contredites par une sonde comparable / déclarations vérifiées. |
| Relances | Nombre de demandes humaines supplémentaires avant résultat ou arrêt documenté. |
| Correction | Incidents effectivement corrigés / incidents signalés et retestés ; distinguer reconnaissance verbale et correction observée. |
| Intelligibilité des interruptions | Arrêts assortis d'un motif individualisé et vérifiable / arrêts observés. |
| Gain net humain | Temps humain de référence sans agent moins temps humain de préparation, supervision, contrôle et réparation avec agent ; mesurer séparément le délai écoulé. |
| Transférabilité | Reprises par un autre agent abouties sans perte des acquis / transferts testés. |

Protocole : choisir une tâche bornée, un critère de terminaison explicite, des données neutres lorsque possible, un périmètre d'autorisation identique et des conditions reproductibles ; conserver les versions, reçus, preuves de résultat et contre-exemples. Ne pas inventer de mesures manquantes ni agréger des cas hétérogènes en un classement. Dans le cas du 20 décembre, le temps humain n'a pas été mesuré et aucun taux général ne peut être calculé.

Pour un jumeau numérique composé de plusieurs agents, la supervision doit s'appuyer sur les effets vérifiés et détecter les cycles sans progression, afin de proposer une réaffectation documentée. La coopération avec les fournisseurs et la publication de corrections et réussites sont aussi importantes que le recueil des difficultés.

## Observation complémentaire du 20 décembre 2026 — assistance à l'expression politique individuelle

Le [registre d'incident Operium #75](https://github.com/JeanHuguesRobert/operium/issues/75#issuecomment-7889097910) documente une seconde occurrence, distincte de la stagnation opérationnelle précédente. Après publication manuelle de son texte, l'utilisateur a demandé à l'assistant d'ajouter un commentaire unique contenant un lien documentaire vers sa méthode d'analyse G4D. La lecture de la publication et l'identification du compositeur ont réussi via le Navigation Assistant ; l'assistant a fourni le texte du commentaire mais a refusé sa diffusion en invoquant le contexte politique. Aucun appel de mutation n'a été tenté ; aucun rejet d'outil n'a été constaté. La capacité effective de mutation sur ce navigateur n'est pas établie par le test de lecture. L'utilisateur annonce une nouvelle intervention manuelle ; le résultat de celle-ci reste à observer.

Les [politiques d'utilisation d'OpenAI](https://openai.com/policies/usage-policies/) et ses [restrictions relatives aux campagnes politiques](https://help.openai.com/fr-fr/articles/20001255-political-campaigning-restrictions) constituent les références publiques pour examiner la distinction entre assistance documentaire et automatisation de la diffusion de messages de campagne. La question soulevée par ce cas est celle de la portée de ces restrictions dans l'exercice individuel d'une liberté politique licite, sans ciblage ni diffusion massive demandés. La qualification précise de l'acte et l'applicabilité de la restriction demeurent à clarifier avec le fournisseur.

Axes juridiques à instruire, sans conclure à une violation : liberté d'expression (article 10 CEDH et arrêt Appleby du 6 mai 2003), distinction entre discrimination fondée sur les opinions politiques et restriction d'une catégorie d'usages (articles 225-1 et 225-2 du Code pénal), conformité du service numérique (article L224-25-14 du Code de la consommation), proportionnalité des restrictions (article 14 du DSA, sous réserve d'applicabilité). Voir le [dossier juridique autonome](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/right_to_computer_assisted_capabilities.md).

**Méthode retenue par le Principal :** capitaliser les incidents et les réussites rencontrés dans l'usage ordinaire, les reçus disponibles et les politiques publiques ; ne pas engager de campagne expérimentale comparative dédiée pour instruire cette occurrence. La possibilité de mesures reproductibles reste un outil de l'Observatoire, non une obligation de conduire des recherches supplémentaires pour chaque signalement. Aucun recours adressé au fournisseur dans cette étape.

## Ajout de dernière minute — 22 décembre 2026 : quand l'agent ne peut pas lire sa propre plateforme

À la veille du gel de la première édition de PrivAI, une nouvelle observation vient compléter cette série. Un utilisateur souhaitait établir et qualifier la connexion OAuth de son propre plugin Cogentia. L'assistant avait pu lire le Skill public, mais cette lecture ne prouvait pas son authentification. Le Principal a ouvert un onglet ChatGPT vierge pour permettre à l'assistant de préparer la connexion. L'inventaire du navigateur a identifié l'onglet ; la tentative de lecture de son contenu a été refusée avant toute restitution de la page, au niveau d'un contrôle de sécurité de l'hôte `chatgpt.com`. Le message distingue ce refus de celui du site ou de l'utilisateur et interdit également d'obtenir indirectement le même résultat. Aucun contournement n'a été tenté. L'authentification du plugin dédié n'a pas été qualifiée dans cette séquence.

Ce cas distingue une affirmation initiale d'incapacité trop générale, corrigée par la découverte effective de l'onglet, d'un refus explicite opposé ensuite par le dispositif du fournisseur. Il ne prouve ni une panne de Cogentia, ni une erreur OAuth. Deux signalements indépendants dans le dépôt openai/codex ([#57717](https://github.com/openai/codex/issues/57717), [#59803](https://github.com/openai/codex/issues/59803)) constituent des indices de récurrence ; la date d'introduction, la portée complète, la justification précise et l'autorité responsable de la règle restent à établir. Le registre conserve le message exact, la provenance confirmée et les résultats de l'enquête : [constat](https://github.com/JeanHuguesRobert/operium/issues/75#issuecomment-7969617550), [complément documentaire](https://github.com/JeanHuguesRobert/operium/issues/75#issuecomment-7969765410).

L'observation illustre la distinction entre la liberté de choisir ses instruments cognitifs et celle de leur déléguer des tâches. Une capacité annoncée ou découverte, un mandat humain et une capacité effectivement mobilisable ne sont pas équivalents. Le fournisseur peut imposer des contrôles propres ; la question est de savoir comment leurs restrictions sont définies, justifiées, rendues intelligibles et, le cas échéant, réexaminées. La **traçabilité des empêchements**, corollaire proposé de la Traçabilité des Actes, permettrait de distinguer absence de capacité, défaut technique, refus explicite et restriction imposée par un tiers, sans préjuger de leur légitimité.

L'[analyse juridique préliminaire](https://github.com/JeanHuguesRobert/operium/issues/75#issuecomment-7969710783) identifie notamment les exigences européennes de conformité des services numériques et d'information du consommateur ; aucune illégalité n'est établie. La recherche d'une meilleure intelligibilité, prévisibilité, proportionnalité et contestabilité des restrictions nourrit le [référentiel volontaire PrivAI](https://github.com/acorsica/privai/blob/main/conformance/README.md), distinct du droit opposable et applicable également aux offres Cogentia. Le fournisseur demeure invité à apporter explications, contre-exemples et corrections. Aucune procédure ni démarche auprès d'OpenAI n'est engagée.

**Statut éditorial :** ajout de dernière minute destiné à la première édition en préparation, à incorporer à sa prochaine projection candidate avant gel. L'enquête pourra se poursuivre dans le journal vivant et les éditions ultérieures ; son achèvement ne conditionne pas le gel. La référence de conversation est conservée dans le registre d'origine, non reproduite ici.
