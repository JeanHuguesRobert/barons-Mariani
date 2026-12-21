---
title: "PrivAI n°1 — Chapitre 5 : La pathologie du secret"
subtitle: "Quand l'algorithme dilue mandat, responsabilité et imputabilité"
author: "Jean Hugues Noël Robert, baron Mariani"
affiliation: "Institut Mariani / C.O.R.S.I.C.A., 1 cours Paoli, F-20250 Corte, Corsica"
date: "2026-10-04"
version: "0.1"
status: "working-paper"
license: "CC BY-SA 4.0"
language: "fr"
canonical_url: "https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/privai/manuscript/n1/05-pathologie-du-secret.md"
document_role: "source"
document_kind: "manuscript-chapter"
visibility: "public"
lifecycle_state: "working"
ai_assisted_by:
- "Antigravity (Gemini 3.8 Flash High) — drafting assistance, 2026-10-04"
provenance:
  origin_type: "corpus-derivation"
  origin_repository: "JeanHuguesRobert/barons-Mariani"
  origin_ref: "research/pathologie_du_secret.md"
  origin_date: "2026-05-20"
---

# Chapitre 5 : La pathologie du secret

## 1. L'axiome de symétrie : posséder ou gouverner

Les décisions relatives à DABUS distinguent l'inventeur humain d'un système artificiel. La [Cour suprême du Royaume-Uni, le 20 décembre 2023](https://www.supremecourt.uk/cases/uksc-2021-0201), a confirmé qu'une machine ne pouvait être désignée comme inventeur au sens de la loi britannique applicable. Il faut distinguer cette qualité de la titularité d'un brevet, laquelle peut appartenir à une personne morale.

PrivAI propose, par analogie avec cet état du droit, l'axiome fondateur formulé dans le document source *La pathologie du secret* :

> **« On ne peut pas exiger un humain pour posséder, puis accepter une machine pour gouverner. »**

Si l'ordre juridique refuse catégoriquement d'accorder la personnalité juridique à l'algorithme dès lors qu'il s'agit de s'approprier un actif privé, comment pourrait-il tolérer qu'une bureaucratie ou une corporation se retranche derrière l'opacité d'un modèle algorithmique pour trancher des destins humains, allouer des aides publiques, tarifer des assurances ou censurer l'expression citoyenne ?

L'asymétrie est ici morale et politique : les profits et les brevets sont jalousement attribués aux maîtres humains du capital ; les fautes, les discriminations et les erreurs de jugement sont opportunément rejetées sur l'infaillibilité supposée ou l'inscrutabilité de la machine.

---

## 2. Secret tactique contre opacité structurelle

Il importe de dissiper un malentendu fréquent entretenu par les défenseurs des systèmes fermés : tout secret n'est pas illégitime.

Il faut distinguer rigoureusement :
- **Le secret tactique ou opérationnel :** temporaire, proportionné et finalisé. C'est la confidentialité d'une négociation diplomatique en cours, le secret d'une instruction pénale pour protéger la présomption d'innocence, ou la clé cryptographique d'un coffre-fort numérique personnel. Ce secret protège une liberté ou une stratégie légitime sans modifier les règles générales du droit.
- **L'opacité structurelle :** permanente, systémique et institutionnalisée. C'est la dissimulation des paramètres de pondération d'un algorithme de sélection universitaire (type Parcoursup en France), le refus de publier le code source d'un système de notation du risque social, ou l'invocation du « secret des affaires » pour empêcher l'audit d'un modèle prédictif d'assurance santé.

L'opacité structurelle ne protège pas la sécurité du système contre les pirates : elle protège les gestionnaires du système contre l'examen démocratique et l'obligation de rendre des comptes. Elle constitue une véritable pathologie politique, en restaurant sous des dehors technocratiques le principe absolutiste du *secretum imperii* (le secret d'État échappant à la loi commune).

---

## 3. La leçon démocratique du précédent DataJust

Le précédent français de **DataJust** (analysé en détail dans le *Reality Case 02* de PrivAI) offre une démonstration magistrale de cette dérive et des moyens de la conjurer.

Créé par décret en mars 2020, DataJust était un projet du ministère de la Justice visant à concevoir un algorithme de traitement automatisé des décisions judiciaires pour établir un référentiel indicatif d'indemnisation des préjudices corporels. Bien que paré des meilleures intentions managériales (harmonisation des jurisprudences, aide à la négociation amiable, documentation des magistrats), le projet a immédiatement suscité l'inquiétude légitime du Conseil national des barreaux, des syndicats de magistrats et des associations de victimes :
- crainte d'un barème officieux contraignant standardisant la douleur humaine ;
- opacité des critères d'extraction sémantique et des coefficients appliqués aux séquelles des victimes ;
- risque majeur de voir les compagnies d'assurance exploiter ce modèle indicatif pour imposer des transactions au rabais aux accidentés isolés.

Le [décret n° 2020-356 du 27 mars 2020](https://www.legifrance.gouv.fr/eli/decret/2020/3/27/JUST1930979D/jo/texte) prévoyait une expérimentation de deux ans. L'abandon du développement interne du projet a été rapporté en [janvier 2022 par Acteurs publics](https://acteurspublics.fr/articles/exclusif-le-ministere-de-la-justice-renonce-a-son-algorithme-datajust/). Les controverses ont accompagné cette expérimentation ; leur rôle causal exact dans son abandon n'est pas établi ici.

Un citoyen a le droit imprescriptible de savoir quel esprit humain a pesé sa peine, sur quelles bases de droit explicites, et devant quelle juridiction vivante il peut en appeler.

---

## 4. De DataJust à Parcoursup : les limites de la transparence

L'expérience DataJust montre qu'un projet institutionnel peut être remis en question. Parcoursup pose une question distincte : celle de l'accès aux critères et modalités d'évaluation des candidatures.

Dans sa [décision n° 2020-834 QPC du 3 avril 2020](https://qpc360.conseil-constitutionnel.fr/2020-04-03/decision-2020-834-qpc-3-avril-2020), le Conseil constitutionnel a admis la protection du secret des délibérations sous réserve d'une publicité, à l'issue de la procédure, des critères d'examen et de la place éventuelle des traitements algorithmiques. Le candidat peut également demander, après la décision, les informations relatives aux critères et modalités d'examen de sa candidature.

La question capacitaire est celle de l'utilité effective de ces informations : permettent-elles de comprendre et, le cas échéant, de contester une décision individuelle ? L'existence de droits d'accès ne démontre ni leur exercice effectif ni leur insuffisance dans chaque établissement.

PrivAI propose d'aller plus loin que cette transparence encadrée : **toute décision publique ou parapublique automatisée doit être intégralement opposable et auditable.** Refuser le secret algorithmique, ce n'est pas être hostile au progrès technique ; c'est rappeler qu'en démocratie, aucune autorité ne peut exercer un pouvoir légitime sur un être humain sans être capable d'en expliquer les motifs et d'en assumer publiquement la responsabilité.
