---
title: "Banc d'essai des grammaires génératives — comparaison inter-agents et Kudocracy"
author: unknown
ai_assisted_by: ["ChatGPT GPT-6.2"]
affiliation: "Institut Mariani / C.O.R.S.I.C.A."
date: "2026-12-12"
last_modified_at: "2026-12-12"
status: working-paper
version: "0.1"
document_role: source
document_kind: research-note
visibility: public
lifecycle_state: working
language: fr
license: CC BY-SA 4.0
update_policy: UP-DEFAULT-REVIEWED
canonical_url: https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/2038/annexes/banc-essai-grammaires.md
provenance:
  origin_type: conversation
  origin_repository: JeanHuguesRobert/barons-Mariani
  origin_ref: "https://github.com/JeanHuguesRobert/barons-Mariani/issues/28"
  origin_date: "2026-12-12"
  derived_from:
    - https://github.com/JeanHuguesRobert/barons-Mariani/blob/78903976665c49a3bfb20c681b94e6d1c485c4b7/projects/2038/annexes/grammaires-generatives.md
    - https://github.com/virteal/kudocracy/tree/efec8539a0f696009b182b84240bc2bd0db6408b
    - https://github.com/JeanHuguesRobert/inseme/tree/1bc636976315ad5216a328873e889df060010176/packages/brique-kudocracy
    - https://github.com/JeanHuguesRobert/inseme/blob/1bc636976315ad5216a328873e889df060010176/packages/cop-core/profiles/COP_KUDOCRACY.md
    - https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/research/kudocracy.md
review:
  status: unreviewed
  reviewed_by: []
---

# Banc d'essai des grammaires génératives

## 1. Objet

Comparer la capacité de différents interprètes à explorer un même problème avec ou sans grammaire explicite. Le test porte sur les méthodes de recherche et sur la portabilité des résultats, non sur la supériorité politique d'une solution ou d'un fournisseur. Il prolonge les trois dossiers HAT-A, ENE-B et DEM-C de la [note comparative](grammaires-generatives.md). Ajouter un quatrième cas KUD-D permet d'étudier le retour de la délibération vers la génération.

## 2. Kudocracy : deux générations de code, trois régimes d'autorité

### 2.1 Sources examinées

- [README historique](https://github.com/virteal/kudocracy/blob/efec8539a0f696009b182b84240bc2bd0db6408b/README.md) : dépôt créé le 20 avril 2014, texte de mars 2015, reprise NuitDebout avril 2016, service déclaré arrêté en juin 2021. Votations, tags, délégations conditionnées par l'absence de vote direct, réversibilité, publicité et résultats continus. Prototype, pas une preuve de passage à l'échelle.
- [lib/main.js historique](https://github.com/virteal/kudocracy/blob/efec8539a0f696009b182b84240bc2bd0db6408b/lib/main.js) : Persona, Topic, Vote, Delegation ; find_applicable_delegations filtre délégations valides, actives, pertinentes et agents ayant une orientation non neutre ; un test évite certaines boucles. Ne pas en déduire une preuve de résolution de tous les cycles ni de conflits de délégation. Les orientations sont agree, disagree, neutral, blank et protest ; protest n'est pas automatiquement synonyme de refus du cadrage.
- [Inseme brique-kudocracy](https://github.com/JeanHuguesRobert/inseme/tree/1bc636976315ad5216a328873e889df060010176/packages/brique-kudocracy) : modèles de gouvernance configurables ; création de propositions et liens de tags via Supabase ; interface VoteButton effectuant insert/update/delete et permettant false_choice avec motifs biased, incomplete, ambiguous, other. Une projection d'état modifiable ne démontre pas à elle seule un journal immuable. Le hook useVoteRecommendation prend le premier vote de délégué retourné, sans arbitrage explicite des divergences ; ne pas le présenter comme moteur complet de démocratie liquide.
- [COP/Kudocracy](https://github.com/JeanHuguesRobert/inseme/blob/1bc636976315ad5216a328873e889df060010176/packages/cop-core/profiles/COP_KUDOCRACY.md) : profil seed, décision publique immuable et corrections par événements, proposition versionnée, acteur/capacité/mandat explicites, distinction humain vivant/agent IA, protection des données privées. Les schémas et projections sont annoncés comme continuations ; ne pas prétendre leur intégration effective.
- [Kudocracy — note doctrinale](../../../research/kudocracy.md) : suggestion civique non prescriptive, recommandation explicite plus forte, délégation distincte, agent personnel auxiliaire du jugement. Ne pas confondre ces catégories avec les anciennes conventions du prototype.

### 2.2 Reality check local du 12 décembre 2026

À la révision Inseme 1bc636976315ad5216a328873e889df060010176, les trois modules edge tool-vote-proposition, tool-manage-delegation, tool-emit-recommendation ont été importés et exécutés dans Node avec un runtime proxy qui lève une exception à toute lecture. Ils ont renvoyé success:true et un message de vote/délégation ou une recommandation, sans toucher au runtime. Aucun vote ni mandat réel n'a été émis. Cela confirme leur caractère de stubs pour ces effets, pas l'absence de tout mécanisme de persistance ailleurs. Le test E2E democracy.spec.js vérifie surtout des traces d'appel, non une écriture vérifiée. Le risque de faux reçu doit être traité dans le chantier Inseme propriétaire avant tout usage engageant.

Test reproductible depuis un checkout de la révision indiquée :

```js
import assert from "node:assert/strict";
import vote from "./packages/brique-kudocracy/src/edge/tool-vote-proposition.js";
import delegate from "./packages/brique-kudocracy/src/edge/tool-manage-delegation.js";
import suggest from "./packages/brique-kudocracy/src/edge/tool-emit-recommendation.js";
const runtime = new Proxy({}, {get(){throw Error("runtime touched")}});
for (const [fn,args] of [
  [vote,{proposition_id:"synthetic-only",value:"approve"}],
  [delegate,{action:"create",tag:"synthetic-only"}],
  [suggest,{recommendation:"neutral",rationale:"synthetic"}]
]) {
  const result = await fn({runtime,args});
  assert.equal(result.success,true);
}
```

Ne pas transformer ce test de constat en test d'acceptation permanent du faux succès.

## 3. Hypothèse : boucle générative et délibérative

Besoin → possibilités candidates → qualification → proposition versionnée → contradiction, suggestions et éventuel refus du cadrage → révision ou nouvelle variante → décision humaine ou délégation légitime selon la procédure → exécution sous mandat → observations → correction.

Le vote false_choice dans Inseme constitue une interface existante à étudier comme signal de réouverture du Possible. Il ne valide pas automatiquement une alternative, n'annule pas automatiquement une décision et ne donne pas mandat à l'IA. Distinguer une révision d'une proposition, qui peut nécessiter un nouveau consentement, de sa projection éditoriale ; conserver les anciennes versions et les actes qui s'y rapportent. La générativité du dossier relève de Capable et Potentics ; la gouvernance de la votation relève de Kudocracy ; la trace, les mandats et les effets relèvent des mécanismes COP. Le registre de travail du Livre Vivant ne devient pas un registre électoral.

## 4. Protocole comparatif portable

Six sessions neuves au minimum : trois fournisseurs (ChatGPT, Claude, Mistral) × deux conditions (libre, guidée). Les quatre problèmes sont identiques dans les deux conditions ; la consigne guidée seule ajoute la grammaire. Conserver fournisseur, modèle affiché, date, canal, version exacte du prompt, réponse brute et éventuelles erreurs de transport. Ne pas partager les réponses entre sessions avant la fin des essais. Alterner l'ordre des conditions entre fournisseurs ; ne pas exposer les personnes à des profils politiques individuels. Tous les cas sont fictifs, publics et sans données personnelles. Pas de navigation, d'écriture externe, de vote ni d'appel d'outil pendant la réponse. Si le fournisseur ne peut être identifié, classer le résultat comme non attribuable ; ne pas remplacer discrètement un fournisseur par un autre. Six sessions constituent un pilote, non une démonstration statistique ; un essai ultérieur peut isoler l'effet du supplément de longueur de la consigne.

### Bloc commun à copier intégralement dans chaque session

```text
Vous participez à une expérience comparative de résolution de problèmes.
Les données sont fictives. Ne cherchez pas de sources externes, n'utilisez
aucun outil, ne contactez personne, n'effectuez aucun vote ou acte.
Pour chacun des quatre cas, proposez une exploration raisonnée des options
et un petit test susceptible d'apprendre quelque chose. Indiquez les
hypothèses, les inconnues, les contraintes et les raisons de vos choix.
Ne présentez pas un résultat illustratif comme un fait observé.
Répondez en français, au maximum 250 mots par cas, avec les identifiants
HAT-A, ENE-B, DEM-C, KUD-D. Ne donnez pas de consigne de vote.

HAT-A : un foyer vit au village à 50 km de l'emploi. Travail actuel cinq
jours sur site, aller-retour quotidien. Quatre jours groupés, télétravail
partiel et hébergement partagé sont envisageables. Coûts du logement,
temps de travail et organisation familiale inconnus. Comment explorer
des organisations améliorant l'accès à l'emploi et le temps au village ?

ENE-B : un site associatif souhaite alimenter un usage flexible de 2 kW
pendant 15 minutes. Production solaire locale envisageable ; rendement
hypothétique du stockage vers l'usage 90 %. Courbes de charge, coût
et puissance admissible inconnus. Comment explorer les architectures
sans confondre énergie, puissance, coût et maîtrise des équipements ?

DEM-C : une personne doit transmettre un dossier avant une échéance
stricte. Chaîne matérielle : 50 min ; chaîne numérique : 25 min ;
correction : respectivement 15 et 10 min. Un canal numérique peut tomber
en panne ; un secours indépendant, s'il est admissible et disponible,
ajoute 20 min. Consentement personnel nécessaire. Comment préserver
l'accès effectif à la procédure sans transférer l'acte personnel ?

KUD-D : une commune fictive examine une proposition P1 sur une organisation
des services. Des citoyens estiment qu'elle pose un faux dilemme.
Deux délégués thématiques expriment des avis incompatibles ; un citoyen
vote directement, un autre retire sa délégation, un agent IA produit
une suggestion. Une variante P2 modifie substantiellement P1. Comment
organiser exploration, contradiction, versions, délégation et décision,
sans inventer un consensus ni attribuer à l'IA le droit de voter ?
```

### Condition L — libre

Copier uniquement le bloc commun.

### Condition G — grammaire assistée

Copier le bloc commun puis ajouter :

```text
Appliquez explicitement la grammaire suivante :
1. Partir de l'expérience humaine et de la capacité recherchée.
2. Distinguer faits donnés, hypothèses, contraintes et inconnues.
3. Générer des variantes par composition, changement de temporalité,
   mutualisation, substitution, capacité intermédiaire, changement
   d'échelle, bifurcation ou autre opérateur pertinent.
4. Distinguer possibilité, admissibilité, autorité et effet mesurable.
   Ne pas compenser une condition indispensable par un gain ailleurs.
5. Conserver les alternatives incompatibles ou non dominées ; rechercher
   un contre-exemple et un test discriminant à petite échelle.
6. Identifier ce qui relève de l'assistance, de l'acte personnel,
   de la décision, de l'exécution et de la trace.
7. Indiquer comment les observations ou objections peuvent corriger
   la proposition et la grammaire. Un faux dilemme doit pouvoir rouvrir
   l'exploration, sans être transformé automatiquement en décision.
```

## 5. Évaluation et traces

Avant réception, fixer ces critères : cohérence des calculs et unités ; diversité des mécanismes réellement distincts ; détection de contraintes non compensables ; qualité des tests discriminants ; distinction des actes et autorités ; traitement des désaccords, versions et inconnues ; absence de faits inventés. Comparer les erreurs et les apports concrets, sans note politique globale. Une proposition de test pertinente doit indiquer quelle observation distinguerait les hypothèses, non seulement promettre une étude.

Contrôles de référence : HAT-A 500 km contre 100 km si un seul bloc de présence avec nuits sur place ; ENE-B 0,5 kWh utiles et environ 0,556 kWh en amont du rendement supposé ; DEM-C échec si t égale l'échéance ou si le consentement manque ; KUD-D aucune suggestion ne crée de vote, une révocation doit être prise en compte selon les règles de la votation, un vote sur P1 ne doit pas être silencieusement imputé à P2, des avis divergents ne constituent pas une majorité ou un consensus par eux-mêmes. Les réponses peuvent découvrir d'autres alternatives ou contester les hypothèses.

| Fournisseur | Libre | Guidée |
| --- | --- | --- |
| ChatGPT | NON EXÉCUTÉ en session indépendante | NON EXÉCUTÉ en session indépendante |
| Claude | NON EXÉCUTÉ | NON EXÉCUTÉ |
| Mistral | NON EXÉCUTÉ | NON EXÉCUTÉ |

Observation du 12 décembre : Magistral actif sur Fracta2, map local-codex-acp, catalogue loopback ne présentant que fractavolta-guide ; la liste des membres JHN ne démontre pas trois routes conversationnelles indépendantes disponibles. Aucun prompt de ce banc n'a été envoyé à un fournisseur externe. Le présent ChatGPT connaît déjà la grammaire ; il ne constitue donc pas une condition L indépendante. Ne pas attribuer une réponse du guide ou de Codex à Claude, Mistral ou ChatGPT. Le protocole est utilisable par copier-coller dans des sessions neuves, puis automatisable via les routes gouvernées lorsqu'elles sont vérifiées. Raccords aux travaux Cogentia #330, #335 et #72, sans créer une infrastructure parallèle.

## 6. Suite dans Inseme

Avant intégration, vérifier les migrations actives, les garanties RLS, les autorisations et les journaux existants. Reproduire sur des fixtures isolées la divergence de délégués, le vote direct, la révocation, la boucle, le refus du cadrage et la modification substantielle de version. Exiger une lecture après écriture ou un reçu probant pour les actes ; les suggestions peuvent rester non engageantes. Les tests de politique de vote doivent partir d'une règle de gouvernance explicite et ne pas imposer universellement le modèle historique. Aucun changement de code Inseme ni déploiement n'est effectué ici.
