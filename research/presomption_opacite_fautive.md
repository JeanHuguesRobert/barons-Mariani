---
title: "La Présomption d'Opacité Fautive"
subtitle: "De la faisabilité démontrée de la Traçabilité des Actes, des Mandats et des Budgets à une responsabilité renforcée des mandataires"
description: "Proposition normative réfutable, étayée par des expériences reproductibles sur COP et FractaLog, et programme de recherche sur le passage à l'échelle."
author: "Jean Hugues Noël Robert, baron Mariani"
affiliation: "Institut Mariani / C.O.R.S.I.C.A., 1 cours Paoli, F-20250 Corte, Corsica"
date: '2026-12-19'
last_modified_at: '2026-12-19'
version: "0.1"
status: "working-paper — revue interne corrélée ; revue adverse indépendante attendue"
license: "CC BY-SA 4.0"
language: fr
canonical_url: "https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/research/presomption_opacite_fautive.md"
last_stamped_at: unknown
document_role: source
document_kind: research-paper
document_function: research
visibility: public
lifecycle_state: working
update_policy: UP-DEFAULT-REVIEWED
ai_assisted_by:
  - "ChatGPT — Redactor, expérimentation instrumentée et revue interne corrélée"
provenance:
  origin_type: conversation
  origin_repository: unknown
  origin_ref: unknown
  origin_date: '2026-12-19'
  derived_from:
    - "research/traceabilite_des_actes.md"
    - "research/principe_effectivite.md"
    - "research/responsabilite_effectivite.md"
    - "research/souverainete_delegation_agents_mandates.md"
    - "https://github.com/JeanHuguesRobert/cogentia/blob/031f1e54b1dcddf4745c2cff8363331cf5ba132e/research/act_mandate_responsibility.md"
review:
  status: unreviewed
  reviewed_by: []
  internal_report: "research/reviews/review_internal_presomption_opacite_fautive.md"
changelog:
  - "v0.1 (2026-12-19) — première version publique de recherche ; résultats expérimentaux, script de reproduction, distinction de la preuve empirique et de la présomption normative."
---

# La Présomption d'Opacité Fautive

## Résumé

Les conditions matérielles de la reddition des comptes ont changé. Une infrastructure de traçabilité des actes engageants, des mandats et des budgets peut aujourd'hui être réalisée par un individu assisté d'agents artificiels, avec des ressources modestes, au moyen de logiciels libres et de primitives distribuées. La preuve constructive présentée ici repose sur du code existant : enregistrement persistant d'actes attribués, contrôle de leur intégrité, imputabilité d'un effet réel, refus d'élargissements de mandats, suivi des budgets et réconciliation récursive entre journaux locaux. Elle est accompagnée d'un programme exécutable et de tests référencés par leurs révisions Git.

L'auteur soutient que cette accessibilité, rapportée aux ressources des institutions publiques, ôte à l'insuffisance des moyens techniques ou financiers sa valeur d'excuse générale. Il en déduit une proposition éthique et institutionnelle : la **Présomption d'Opacité Fautive**, applicable exclusivement au mandataire dans l'exercice de son mandat. La présomption est réfutable ; elle n'est pas une présomption pénale de culpabilité. L'architecture récursive réduit la nécessité de centraliser les écritures ; la démonstration de composition ne constitue pas encore une mesure du coût de migration d'un État entier.

**Mots-clés :** reddition des comptes, traçabilité, mandat, budget, effectivité, architecture fractale, intelligence artificielle, preuve constructive, non-violence.

## 1. Le déplacement de la question

La question n'est plus seulement : « Faut-il que les mandataires rendent des comptes ? » Elle devient : « Quelle justification peut encore être donnée à l'absence de mécanismes vérifiables de reddition des comptes lorsque leur mise en œuvre est matériellement accessible ? »

L'article 15 de la Déclaration des droits de l'homme et du citoyen de 1789 reconnaît à la société le droit de demander compte aux agents publics. L'[article 1993 du Code civil](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006445286) impose au mandataire civil de rendre compte de sa gestion. Les régimes sont distincts : ces références n'établissent ni une identité juridique entre mandat parlementaire, mandat civil et délégation informatique, ni l'existence actuelle de notre présomption dans le droit positif.

Bovens (2007) distingue la transparence et une véritable relation de responsabilité : l'acteur explique ses actes à une instance capable de questionner et de juger. Strøm (2000) analyse les démocraties parlementaires sous l'angle des relations de délégation. Fox (2007) montre pourquoi la transparence seule ne garantit pas la reddition des comptes. Ces travaux fournissent des convergences utiles : le registre est un instrument de responsabilité, pas son substitut.

### 1.1. Asymétrie des rôles

La personne privée n'a pas d'obligation générale de justifier l'exercice de ses libertés. Le mandataire agit au titre d'une capacité confiée par autrui. L'obligation de rendre compte s'attache à ce rôle et aux actes qui en relèvent, non à la totalité de sa vie.

L'auteur avance une hypothèse explicative : la confusion entre ces deux régimes conduit des personnes à redouter, pour elles-mêmes, des obligations qui devraient concerner les seuls mandataires. Cette confusion peut contribuer à préserver l'autonomie du délégataire. L'intention de l'entretenir doit être établie dans chaque cas. L'alternance en fin de mandat n'est pas équivalente à une capacité de contrôle pendant le mandat ; il est possible de changer de personne sans modifier le système de responsabilité.

La distinction vaut aussi pour les fournisseurs de services : protéger les données personnelles du mandant n'est pas rendre opaque l'exercice du mandat. Dans PrivAI, la souveraineté informationnelle implique la possibilité de choisir des processeurs, y compris distribués, et de vérifier les traitements réellement effectués. La confidentialité renforcée d'un client commercial est un régime spécifique, non le principe universel de toute coopération cognitive.

### 1.2. Du déclaratif au procédural

Le déclaratif énonce ; le procédural organise une réalisation observable ; l'effectivité éprouve le résultat dans le Réel. Une procédure décorative, qui ne rend ni l'acte ni son résultat vérifiable, ne satisfait pas cette exigence.

La formule de l'auteur est : **« Toute déclaration sans effectivité garantie est désormais présumée trompeuse. »** Son domaine est celui des déclarations d'un mandataire relatives à son mandat, lorsqu'elles sollicitent la confiance sur leur effectivité. La garantie désigne ici une assurance procédurale contrôlable : moyens, suivi, preuve, détection de l'échec et correction ; elle n'est pas une certitude de succès de toute politique publique.

## 2. Démonstration constructive : un individu comme témoin d'existence

La démarche possibiliste ne postule pas seulement une solution : elle cherche à la réaliser.

L'auteur décrit son expérience comme celle d'un seul Principal humain, assisté d'agents IA, disposant de ressources financières très modestes. Ce témoignage est distinct d'une comptabilité auditée des coûts complets ; il ne signifie pas que les logiciels, agents, matériels et infrastructures utilisés ont été produits par une seule personne, sans apport de tiers. Les contributions libres sont précisément un moyen de réduire le coût de reproduction.

La démonstration technique s'appuie sur les primitives de COP (Cognitive Orchestration Protocol) et de FractaLog, non sur une future plateforme à financer. La reproduction des opérations élémentaires ci-dessous ne nécessite aucun service IA, compte payant, base externe ni infrastructure distribuée préexistante. Les agents IA contribuent à la conception, à l'intégration et à l'analyse ; l'enregistrement lui-même est déterministe.

### 2.1. Hypothèses et critères de réfutation

- **H1 — Accessibilité locale :** les opérations élémentaires de traçabilité et d'imputation présentent un coût marginal faible sur un matériel ordinaire. Réfutation : impossibilité de reproduire les opérations, coût ou latence incompatible avec un usage significatif.
- **H2 — Composition :** les primitives de délégation budgétaire peuvent être composées récursivement sans centraliser les écritures détaillées de chaque niveau. Réfutation : surallocation, double comptabilisation, perte de l'imputation ou obligation de recopier toute l'histoire locale au niveau racine.
- **H3 — Sûreté conditionnelle :** les contrôles effectivement testés refusent certaines altérations, extensions non autorisées et doubles dépenses. Réfutation : une opération interdite est acceptée dans le périmètre et le modèle de menace annoncés.
- **H4 — Accessibilité institutionnelle :** la faible charge des primitives et leur composition rendent l'excuse générale d'une impossibilité technique de traçabilité non recevable pour une institution disposant de moyens bien supérieurs. La quantification du coût d'intégration, des contraintes et des effets à l'échelle d'institutions existantes reste un objet de recherche.

H1 à H3 sont testées ici dans des périmètres explicités. H4 est une inférence à éprouver, non une mesure déjà effectuée à l'échelle nationale. La présomption normative de la section 5 n'est pas elle-même une hypothèse de physique ou d'informatique.

## 3. Protocole expérimental et résultats

### 3.1. Sources, environnement et reproduction

Révision Inseme : [c40942c529a83b8d15603b6d63da12846b2e6674](https://github.com/JeanHuguesRobert/inseme/tree/c40942c529a83b8d15603b6d63da12846b2e6674).

Révision Cogentia : [031f1e54b1dcddf4745c2cff8363331cf5ba132e](https://github.com/JeanHuguesRobert/cogentia/tree/031f1e54b1dcddf4745c2cff8363331cf5ba132e).

Les expériences du 19 décembre 2026 ont été exécutées sur Fracta2 : ARM64, 2 processeurs virtuels, 12 504 535 040 octets de mémoire, Node.js v26.13.1. Le serveur est partagé avec d'autres activités ; les temps sont des mesures empiriques, non des bornes garanties.

Le [script de reproduction](../scripts/ops/measure-mandat-traceability.mjs) utilise directement les sources Inseme, vérifie leur révision et l'absence de modifications dans les répertoires sources pertinents, utilise des journaux temporaires et les supprime à la fin. Les données sont synthétiques. Aucun secret, fournisseur d'IA ou état de production n'est requis.

Depuis un environnement Node compatible avec node:sqlite, Git et les deux dépôts publics :

```sh
git clone https://github.com/JeanHuguesRobert/inseme.git
git -C inseme checkout c40942c529a83b8d15603b6d63da12846b2e6674
git clone https://github.com/JeanHuguesRobert/barons-Mariani.git
node barons-Mariani/scripts/ops/measure-mandat-traceability.mjs "$(pwd)/inseme"
```

Le script a été exécuté avec le chemin absolu du dépôt Inseme sur Fracta2. Les données ci-dessous sont les sorties arrondies de cette exécution ; les résultats complets sont des mesures, et non des seuils codés dans les assertions.

### 3.2. Enregistrement, conservation, intégrité

[FractaLog](https://github.com/JeanHuguesRobert/inseme/blob/c40942c529a83b8d15603b6d63da12846b2e6674/packages/cop-core/src/fractalog.js) définit un document d'acte comprenant l'identité, le mandant, le mandat, la phase, les éléments d'effet et une empreinte SHA-256 du document canonique. Le [stockage SQLite](https://github.com/JeanHuguesRobert/inseme/blob/c40942c529a83b8d15603b6d63da12846b2e6674/apps/platform/mcp/cop/fractalogSqliteStore.js) valide les traces, déduplique les insertions et conserve séparément l'état de transmission.

Trois séries indépendantes de 1 000 documents ont été enregistrées, transaction par transaction, en mode journal DELETE et synchronisation FULL.

| Série | Initialisation (ms) | Durée (ms) | ms/document | Documents/s | Octets |
|---|---:|---:|---:|---:|---:|
| 1 | 40,01 | 8 856,14 | 8,86 | 112,92 | 1 351 680 |
| 2 | 61,38 | 9 125,66 | 9,13 | 109,58 | 1 351 680 |
| 3 | 39,28 | 8 683,58 | 8,68 | 115,16 | 1 351 680 |

Les 3 000 documents sont retrouvés et validés après réouverture des trois bases ; chaque réinsertion identique testée est reconnue comme doublon ; une altération de l'effet sans recalcul de l'empreinte est détectée et son insertion refusée. Chaque base conserve 1 000 entrées d'envoi en attente. Une première série exploratoire, distincte, avait mesuré 8,02 à 9,03 ms/document avec la même taille finale.

La médiane de la seconde expérience est de 8,86 ms/document. À titre d'ordre de grandeur, 10 000 documents de ce profil représentent environ 13,5 Mo de stockage brut par extrapolation linéaire ; cette extrapolation ne comprend ni répliques, ni pièces jointes, ni index supplémentaires, ni archivage réglementaire. Ce résultat mesure l'enregistrement d'une phase d'acte, pas le coût complet de traitement d'un dossier administratif.

### 3.3. Imputation d'un effet réel

La primitive [recordGovernedAct](https://github.com/JeanHuguesRobert/inseme/blob/c40942c529a83b8d15603b6d63da12846b2e6674/packages/cop-core/src/governed-act.js) produit quatre événements reliés : CapabilityInvocation, Act, Trace et Imputation. Le script écrit un fichier réel dans un répertoire temporaire, lit son contenu, calcule son empreinte et enregistre la chaîne par un appel à cette primitive avec les références de mandant, mandat, agent et exécutant.

Résultat : 4 événements en 12,64 ms pour l'enregistrement (19,59 ms dans la première expérience), vérifiés après réouverture. L'empreinte du fichier relu correspond à la trace ; les identifiants du reçu correspondent aux événements. La référence du mandat est synthétique dans ce test : il vérifie l'imputation d'un effet observé, non la validité juridique ou cryptographique du mandat.

Cette API permet d'instrumenter une opération existante sans réimplémenter son journal. Elle ne force pas toutes les opérations de l'organisation à passer par elle : la couverture des voies d'exécution doit être évaluée séparément.

### 3.4. Composition récursive et budgets

La primitive [reserveEventSourcedDelegatedBudget](https://github.com/JeanHuguesRobert/inseme/blob/c40942c529a83b8d15603b6d63da12846b2e6674/packages/cop-core/src/delegated-budget.js) réserve une capacité dans le budget parent avant d'accorder le budget enfant, puis réconcilie la consommation à la clôture. Un journal distinct peut conserver les microtransactions locales ; une synthèse porte une référence et une empreinte de la source.

L'expérience compose cette même primitive trois fois :

```text
Racine : 100 unités
  -> A : 60 unités
       -> B : 30 unités
            -> C : 10 unités
                 réservation : 5 ; consommation constatée : 3
  <- A <- B <- C : consommation réconciliée = 3
Racine : 97 unités disponibles ; 3 consommées
```

Quatre bases SQLite distinctes sur le même hôte sont utilisées, avec vérification de l'histoire budgétaire. Une allocation supplémentaire de 41 unités à la racine après la réservation de 60 est refusée ; une consommation demandée de 11 unités au dernier niveau est refusée ; la clôture avec une réservation non réglée est refusée. La consommation de 3 remonte exactement une fois lors des clôtures successives observées. Les quatre engagements de journal sont audités avec succès. La racine ne contient aucune écriture du topic budgétaire C. Résultat : 15 événements répartis 3/4/4/4 entre les journaux, 63,04 ms pour la séquence mesurée, hors création des quatre bases.

Les unités sont des étapes d'exécution, pas des euros. Cette preuve concerne trois niveaux, sur une machine ; elle ne mesure ni le débit d'un réseau national, ni la comptabilité publique en monnaie, ni toutes les formes de délégation.

### 3.5. Contrôles de sûreté complémentaires

Les suites de tests existantes, exécutées le même jour aux révisions indiquées, donnent :

| Suite | Tests réussis |
|---|---:|
| FractaLog : SQLite, récupération de bout en bout, HTTP par lots | 11/11 |
| COP : amendement de mandat, délégation de quota natif, historique budgétaire append-only | 8/8 |
| Cogentia : mandats enfants signés, atténuation, révocation, autorisations et récupération | 14/14 |

Soit 33 tests existants réussis, en plus des trois expériences du script. Les tests vérifient notamment le refus de modifications directes de l'historique budgétaire protégé, le refus d'une extension non approuvée, la non-transférabilité d'une autorisation d'issuer, la révocation d'un parent, la reprise après interruption, les accusés de réception perdus et la réconciliation des consommations incertaines. Des signatures SSHSIG effectives sont testées ; d'autres tests utilisent explicitement des fixtures de vérification. Il ne faut pas confondre ces deux modes de preuve.

Commandes de reproduction des suites (dépôts voisins aux révisions citées ; Node et ssh-keygen disponibles) :

```sh
cd inseme
node --test apps/platform/mcp/test/fractalogSqliteStore.test.js apps/platform/mcp/test/fractalogEndToEndRecovery.test.js apps/platform/mcp/test/fractalogHttpBatch.test.js
node --test packages/cop-core/test/native-delegation.node-test.mjs packages/cop-core/test/sqlite-append-only-budget.node-test.mjs packages/cop-core/test/mandate-amendment.node-test.mjs
cd ..
git clone https://github.com/JeanHuguesRobert/cogentia.git
git -C cogentia checkout 031f1e54b1dcddf4745c2cff8363331cf5ba132e
cd cogentia
node --test scripts/lib/john-child-mandate.test.js
```

Référence complémentaire : [test des mandats enfants Cogentia](https://github.com/JeanHuguesRobert/cogentia/blob/031f1e54b1dcddf4745c2cff8363331cf5ba132e/scripts/lib/john-child-mandate.test.js).

Une empreinte locale détecte une modification non accompagnée d'un recalcul ; elle n'empêche pas un administrateur malveillant de réécrire un document et son empreinte. Les engagements indépendamment conservés, signatures, droits d'accès, observations externes et vérifications de couverture sont nécessaires pour traiter des modèles de menace plus forts. Les tests démontrent des propriétés précises, non une invulnérabilité générale.

### 3.6. Réalité opérationnelle

Une lecture agrégée, en lecture seule, du registre COP d'Agent John le 19 décembre 2026 a constaté 5 402 événements, dont 148 portant une référence de mandat et 13 chaînes complètes CapabilityInvocation/Act/Trace/Imputation. Période des dates enregistrées : 6 novembre 2026 à 19 décembre 2026. Aucune donnée individuelle du registre n'est publiée ici.

Cette observation interne montre une utilisation effective, mais n'est pas une preuve indépendante de l'exhaustivité ni un corpus public reproductible. Les trois expériences synthétiques constituent la partie publiquement reproductible ; la statistique opérationnelle est un indice distinct, non nécessaire à leur reproduction.

## 4. Du témoin d'existence à l'échelle institutionnelle

### 4.1. Argument fractal

Un changement d'échelle n'implique pas nécessairement la construction d'un système centralisé proportionnel à l'ensemble des microtransactions.

Chaque unité de délégation peut gérer localement ses mandats, ses budgets, ses actes et ses preuves. Elle rend compte à son mandant selon les mêmes primitives ; celui-ci peut être à son tour mandataire. Dans une arborescence à degré borné, avec clôture par délégation, le nombre de transmissions de synthèses est proportionnel au nombre de clôtures des liens, non au produit du nombre de microtransactions par la profondeur. Le stockage détaillé demeure distribué. Les coûts de recherche transversale, de réplication, de supervision et de contrôle ne disparaissent pas ; la preuve est celle d'une composition locale sans centralisation obligatoire de toutes les écritures.

Cette analyse conditionnelle est confirmée à petite profondeur par l'expérience 3.4. Il faut encore mesurer les arbres plus larges, les réseaux intermittents, les délégations concurrentes, les conflits de responsabilités et le coût de vérifications indépendantes.

La différence entre un individu et une collectivité ou un État n'est donc pas à elle seule une réfutation : les ressources de ces institutions permettent de multiplier les unités locales. La mise en œuvre de chaque primitive n'exige pas de résoudre à nouveau l'ensemble du problème national. La démonstration porte sur l'accessibilité de la solution élémentaire et la composition des mécanismes ; elle déplace la justification vers les obstacles concrets propres à l'institution.

### 4.2. Ce que signifie « trivial »

Le terme exprime une disproportion entre la charge technique mesurée des primitives et les ressources disponibles pour leur déploiement, et non la prétention que la transformation de toute institution soit sans travail. Il faut distinguer :

- coût de la primitive : mesuré ;
- coût de son intégration à un processus particulier : mesurable, dépendant des interfaces ;
- coût de migration, gouvernance, sécurité, contrôle indépendant et formation : à mesurer ;
- coût complet de l'expérimentation individuelle : non audité ici.

L'existence de l'infrastructure et des logiciels ouverts constitue une preuve de possibilité qui suffit à réfuter l'impossibilité technique générale. Une affirmation plus forte, portant sur un coût total étatique négligeable, n'est pas démontrée par les microbenchmarks. Elle est ouverte à une épreuve de terrain. Une institution invoquant un obstacle précis doit pouvoir l'objectiver, le rapporter à une alternative et proposer un chemin de correction.

### 4.3. Obsolescence des justifications techniques

Le développement des agents IA accélère potentiellement la réduction des coûts cognitifs de conception, d'intégration et de contrôle. METR (20 novembre 2026) rapporte un temps de doublement de 3,6 mois de l'horizon des tâches sur ses séries TH1.1 et TH2, et mentionne une estimation de 3,8 mois sur des tâches de recherche internes d'OpenAI. L'étude de mars 2025 donnait environ sept mois sur sa série historique. L'indicateur concerne des familles de tâches et une probabilité de réussite, non l'ensemble de l'intelligence ni le coût de toute opération institutionnelle.

Ce constat motive un principe de réexamen : une justification technique doit être datée et réévaluée lorsque les capacités accessibles changent. Le raisonnement ne dépend pas de la poursuite d'une exponentielle ni d'un doublement exactement tous les quatre mois : les primitives démontrées aujourd'hui suffisent déjà à écarter une impossibilité générale ; des améliorations futures peuvent renforcer ce constat.

### 4.4. Terrains de coopération déjà accessibles

L'État n'est pas dépourvu de mécanismes de traçabilité. Le [Code de la commande publique, art. R2196-1](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000045739606), prévoit la publication des données essentielles des marchés à partir de 40 000 euros HT dans les deux mois de la notification ou modification. L'[Open Contracting Data Standard 1.1.5](https://standard.open-contracting.org/latest/fr/schema/reference/) fournit un modèle structuré pour le cycle de passation et d'exécution des contrats et la conservation des modifications. Ce sont des points de raccordement possibles, non des systèmes à remplacer d'emblée.

Un terrain d'épreuve minimal serait de sélectionner un processus public déjà numérisé, d'associer aux événements existants les références du mandat, du budget et de l'effet constaté, puis de mesurer la couverture et le coût d'un contrôle indépendant par un mandant. Il faudrait comparer la réutilisation des traces existantes à l'instrumentation nouvelle, sans supposer que la seconde est nécessaire.

## 5. Proposition normative : la Présomption d'Opacité Fautive

> Dès lors que la Traçabilité des Actes est matériellement accessible, son absence injustifiée dans l'exercice d'un mandat fait présumer une volonté fautive de ne pas rendre compte.

Cette proposition renverse la charge de la justification dans le rapport mandant-mandataire. Elle distingue le défaut observable, le manquement à l'obligation de rendre compte et la volonté de ne pas rendre compte, présumée et réfutable. Elle ne présume pas la culpabilité pénale : la présomption d'innocence de l'article 9 de la Déclaration de 1789 demeure applicable aux personnes, y compris aux mandataires.

La preuve de faisabilité ne démontre pas à elle seule la volonté de tel mandataire. Le caractère fautif découle de la prémisse normative du devoir de rendre compte, et de l'absence de justification recevable d'une carence établie. La présomption doit pouvoir être contestée dans une procédure contradictoire.

### 5.1. Procédure minimale d'application

1. Identifier le mandat, le mandant et les actes engageants qui relèvent du mandat.
2. Examiner les mécanismes réels de trace, d'accès, de contrôle et de correction.
3. Établir la carence significative et une solution matériellement accessible, éventuellement par une expérience de reproduction.
4. Demander au mandataire une justification circonstanciée, dans un délai adapté.
5. Rendre intelligibles les preuves, réponses, absences de réponses et limites. Permettre le contradictoire et la correction.
6. Réexaminer la justification à mesure que changent les capacités disponibles.

C'est une proposition de méthode de Révélation, pas un verdict automatique sur une personne. La mesure doit porter sur les mécanismes et leurs effets, et s'appliquer également à ceux qui les proposent.

### 5.2. Les secrets ne dispensent pas de rendre compte

La traçabilité n'implique pas la publication générale de toutes les données. Le secret des affaires, le secret de la défense nationale et les données de personnes privées posent la question de l'accessibilité de la preuve à des destinataires légitimes. Dans chaque cas, il faut distinguer trace conservée, accès contrôlé, contrôle indépendant, justification de l'exception et publication.

Un mandat express d'urgence peut prévoir une action immédiate, une durée, des pouvoirs bornés et une reddition de comptes ultérieure ; le secret peut modifier le mode de vérification, non abolir son principe. La sous-délégation ne doit pas servir à soustraire l'exercice du mandat au contrôle. Il s'agit ici d'exigences proposées, non d'une affirmation que le droit français actuel les impose toutes sous cette forme.

## 6. Révélation, exemplarité et non-violence

Le Révélateur rend visible l'écart entre discours, procédures et effets, mais aussi l'absence des moyens qui permettraient de mesurer cet écart. Le Stabilisateur Procédural propose les moyens de corriger la carence, selon l'Occam Procédural : le mécanisme le plus simple qui rende le droit effectivement exerçable et vérifiable.

La démarche de l'auteur vise à augmenter la force probatoire de cette critique par l'exemplarité : rendre la solution accessible, reproductible et améliorable par quiconque. Cette pression est non violente parce qu'elle s'adresse aux arguments et aux pratiques, demeure contradictoire, et ne repose pas sur une contrainte exercée sur les personnes. La démonstration scientifique établit les faits techniques ; le jugement moral et la proposition institutionnelle restent discutables comme tels.

L'exigence vaut symétriquement pour les agents humains et artificiels. PrivAI, COP, CPS et Agent John doivent rendre leurs propres promesses vérifiables. La confiance présumée accordée aux agents choisis n'est pas une dispense de rendre compte : elle est compatible avec des mécanismes de vérification et de révocation.

### 6.1. Design In The Open : rendre la contradiction visible

L'auteur choisit de publier tôt cette version de travail, avant la revue adverse indépendante. La possibilité d'observer le processus de contradiction et de correction fait partie de la démonstration procédurale : le lecteur doit pouvoir consulter l'état daté du texte, les objections formulées, les réponses, les dispositions motivées et les révisions successives, y compris les résultats négatifs. Le dépôt Git public rend les états antérieurs adressables ; le [rapport interne corrélé](reviews/review_internal_presomption_opacite_fautive.md) expose les corrections déjà opérées. Les critiques externes pourront être soumises sur le [dépôt GitHub](https://github.com/JeanHuguesRobert/barons-Mariani/issues) en indiquant le document et sa révision. Elles seront distinguées des arbitrages de l'auteur. Publier pour examen n'est pas prétendre avoir obtenu une validation scientifique : la visibilité du contradictoire est précisément une épreuve de notre propre exigence de transparence.

## 7. Programme de recherche et réfutation adverse

La revue adverse est invitée à tenter de reproduire les résultats, à chercher les voies d'exécution non instrumentées, à vérifier les chaînes de signature et d'imputation, et à identifier les conditions qui invalideraient l'argument de composition ou le transfert institutionnel.

Les expériences suivantes sont prioritaires :

- mesurer le coût complet d'intégration à un processus existant, sur au moins deux petites organisations ;
- augmenter la profondeur, la largeur, la concurrence et le nombre de journaux physiquement distincts ; comparer les coûts d'une collecte centralisée et d'une réconciliation locale ;
- injecter des omissions, des déclarations mensongères, des réécritures et des pannes ; mesurer la détection indépendante ;
- mesurer le temps nécessaire à un mandant non informaticien pour obtenir une réponse vérifiable, avec et sans assistance IA ;
- établir une comptabilité économique reproductible, comprenant l'intégration, l'exploitation, l'archivage, le contrôle et l'attention humaine.

Ces travaux ne sont pas un préalable à la publication de la preuve d'existence. Ils distinguent ce qui est déjà effectif de ce qui reste à éprouver.

## Conclusion

**Rendre le Possible incontestable pour rendre l'Inaction inexcusable.**

Le progrès technique rend possible une augmentation des exigences morales. L'accessibilité démontrée des primitives de traçabilité, de contrôle des mandats et de comptabilité des budgets, leur composition récursive et leur faible coût expérimental retirent à l'impossibilité technique générale sa valeur d'excuse.

La Présomption d'Opacité Fautive propose de tirer cette conséquence dans la relation de mandat : l'absence injustifiée de moyens de rendre compte devient une carence à révéler et à corriger. Le mandant ne doit pas perdre sa capacité de contrôle parce qu'il a délégué une capacité d'action.

## Références

- Déclaration des droits de l'homme et du citoyen (1789), art. 9 et 15 ; Code civil, art. 1993 ; Constitution de 1958, art. 27.
- Bovens, M. (2007), *Analysing and Assessing Accountability: A Conceptual Framework*, European Law Journal 13(4), 447–468. [DOI](https://doi.org/10.1111/j.1468-0386.2007.00378.x).
- Strøm, K. (2000), *Delegation and Accountability in Parliamentary Democracies*, European Journal of Political Research 37, 261–289. [DOI](https://doi.org/10.1111/1475-6765.00513).
- Fox, J. (2007), *The Uncertain Relationship between Transparency and Accountability*, Development in Practice 17(4–5), 663–671. [DOI](https://doi.org/10.1080/09614520701469955).
- METR (19 mars 2025), [Measuring AI Ability to Complete Long Software Tasks](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/).
- METR (20 novembre 2026), [AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure](https://metr.org/blog/2026-11-20-q4-2026-capability-update/).
- Robert, J. H. N. (2026), [Traçabilité des Actes](traceabilite_des_actes.md), [Principe d'Effectivité](principe_effectivite.md), [Responsabilité d'Effectivité](responsabilite_effectivite.md), [Souveraineté, délégation, agents et mandats](souverainete_delegation_agents_mandates.md).
- Inseme, [FractaLog Act catalogue](https://github.com/JeanHuguesRobert/inseme/blob/c40942c529a83b8d15603b6d63da12846b2e6674/docs/fractalog-act-catalog.md), [COP/FractaLog : mandats et continuité historique](https://github.com/JeanHuguesRobert/inseme/blob/c40942c529a83b8d15603b6d63da12846b2e6674/docs/mandates-fractalog-historical-continuity.md).
- [Revue interne corrélée et dispositions du Redactor](reviews/review_internal_presomption_opacite_fautive.md).

*Contribution de recherche publiée pour examen contradictoire ; aucune revue indépendante ni validation scientifique externe n'est revendiquée.*
