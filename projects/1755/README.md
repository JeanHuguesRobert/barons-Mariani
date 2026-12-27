---
title: 1755 — Livre Vivant du constitutionnalisme démocratique moderne
description: Point d'entrée du Livre Vivant 1755 sur la Constitution corse de 1755 et sa réintégration dans l'histoire constitutionnelle mondiale.
author: Jean Hugues Noël Robert, baron Mariani
affiliation: Institut Mariani / C.O.R.S.I.C.A., 1 cours Paoli, F-20250 Corte, Corsica
date: '2026-10-04'
last_modified_at: '2026-11-20'
version: '0.1'
status: working-paper
license: CC BY-SA 4.0
language: fr
canonical_url: https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/1755/README.md
document_role: source
document_kind: project-readme
visibility: public
lifecycle_state: working
update_policy: UP-DEFAULT-REVIEWED
target_audience:
  - historiens
  - constitutionnalistes
  - citoyens
  - contributeurs
document_function: point d'entrée canonique du projet 1755
ai_assisted_by:
  - Antigravity — project bootstrap, 2026-10-04
provenance:
  origin_type: repository
  origin_method: synthesis
  origin_repository: JeanHuguesRobert/barons-Mariani
  origin_ref: unknown
  origin_date: '2026-10-04'
  derived_from:
    - research/autonomia/projet_1755.md
    - research/autonomia/1755.md
    - research/livre_vivant.md
    - projects/commons/annexes/nobles-douze-et-gouvernance-corse.md
review:
  status: unreviewed
  reviewed_by: []
related_documents:
  - projects/1755/corpus.yml
  - projects/1755/architecture.md
  - projects/1755/editorial-architecture.md
  - research/autonomia/projet_1755.md
changelog:
  - v0.1 (2026-10-04) — initial candidate bootstrap of Living Book 1755 under five-face architecture.
---


# 1755 — La Constitution de Pascal Paoli et le constitutionnalisme moderne

[Notre Corpus vivant](https://corpus.fractavolta.com/) · [Guide pour les agents IA](https://corpus.fractavolta.com/llms.txt)

**Accéder au Livre Vivant :** [1755 — site public](https://1755.acorsica.org/).


**1755** est un **Livre Vivant** consacré à la révolution constitutionnelle corse de 1755 et à sa réintégration argumentée dans l'histoire mondiale de la démocratie représentative moderne.

Il ne s'agit ni d'un repli mémoriel insulaire ni d'une sanctification anachronique, mais d'une **enquête probatoire ouverte** :

> **La Constitution votée à Corte en novembre 1755 est-elle l'un des premiers textes constitutionnels écrits de l'histoire moderne fondant la légitimité politique sur la souveraineté populaire, la séparation des pouvoirs et la désignation élective des magistrats par les chefs de famille ?**

---

## Rang historique : les qualifications attestées

La Constitution votée à Corte en novembre 1755 appartient au noyau des expériences fondatrices du **constitutionnalisme démocratique écrit moderne**. Deux institutions publiques vont plus loin : la [Cour des comptes](https://www.ccomptes.fr/fr/chambres-regionales-et-territoriales/crc-corse/histoire-et-patrimoine) parle de la première constitution écrite au monde fondée sur la séparation des pouvoirs ; le [Musée de la Corse](https://www.museudiacorsica.corsica/fr/expositions/pasquale-de-paoli-1725-1807/) présente l'État paolien comme le premier État démocratique de l'Europe des Lumières. Il faut **attribuer exactement** ces deux qualifications, plutôt que les remplacer sans raison par une simple antériorité vague.

Le point constitutionnel démontrable est l'affirmation du **peuple comme source de la souveraineté**, l'organisation de représentants élus et de mécanismes de contrôle des gouvernants ; sa mise en œuvre et les limites du corps électoral sont aussi des objets historiques. La qualification de « première constitution démocratique écrite » est défendable sous des critères définis, à comparer avec les autres expériences constitutionnelles préalables sans prétendre que l'enquête comparative mondiale est close. Sources et distinctions : [registre de preuves, § 3](sources/README.md#3-sources-vérifiées-pour-la-qualification-constitutionnelle-et-les-prolongements-17891943-20-novembre-2026) ; [Carrington, 1974](https://www.persee.fr/doc/ahrf_0003-4436_1974_num_218_1_4183) ; [Tomasi, *Sindacato*](https://lumi.univ-corse.fr/le-sindacato-une-institution-republicaine-la-constitution-corse-de-1755-et-la-question-de-la-reddition-de-compte-des-gouvernants/).

La [chronologie synoptique](chronology/README.md) suit aussi les jalons du **30 novembre 1789** et du **30 novembre 1943**, lorsque la Corse libérée commémore le décret révolutionnaire : ce rapprochement est historiquement documenté et peut éclairer, sans les confondre, les propositions civiques contemporaines.

---

## 1. Origine et articulation avec Commons

Le Livre Vivant 1755 est le prolongement politique direct du Livre Vivant **Commons** ([`projects/commons/`](../commons/README.md)) :
- La démocratie paolienne prend sa source dans la défense de la *Terra di Comune* (communaux pastoraux, forêts indivises et droits d'usage collectifs institués en 1358).
- C'est l'effondrement et la trahison oligarchique de la médiation corporatiste génoise — les **Nobles Douze** (*Nobili Dodici*, analysés dans [`annexes/01-nobles-douze-et-faillite-corporatiste.md`](annexes/01-nobles-douze-et-faillite-corporatiste.md)) — qui a poussé les communautés paysannes à briser le cadre colonial en 1729 et à instituer leur propre souveraineté constituante à Corte en 1755.

---

## 2. L'architecture des Cinq Faces

Conformément à la spécification canonique du Livre Vivant ([`architecture.md`](architecture.md)), **1755** s'articule autour de cinq faces publiques :

1. **Le Livre & les Annexes ([`manuscript/n1/`](manuscript/n1/) & [`annexes/`](annexes/)) :** Le récit fondamental en 4 mouvements et ses dossiers probatoires (texte critique de la Constitution, analyse des Nobili Dodici, inventaire archivistique, pistes de reconnaissance internationale).
2. **Le Magazine ([`magazine/`](magazine/)) :** Chroniques de vulgarisation et débats historiographiques vivants (le vote des femmes en 1755, l'écho américain et les *Sons of Liberty*).
3. **Le Site Web ([`site/`](site/)) :** Surface de lecture publique universelle statique, sans cookie ni pistage, conforme aux standards du Web ouvert et aux spécifications `llms.txt`.
4. **Le Guide Conversationnel ([`guide-profile.yml`](guide-profile.yml) & [`site/guide.html`](site/guide.html)) :** Agent d'exploration publique borné par 8 invariants stricts et le respect des 4 niveaux de preuve (Level A à C).
5. **La Collecte Engageante ([`site/contribuer.html`](site/contribuer.html)) :** Interface citoyenne locale de génération d'objections, de transcriptions archivistiques et de propositions d'amendements.

---

## 3. Plan du dossier

```text
projects/1755/
├── corpus.yml                  # Manifeste canonique du corpus 1755
├── architecture.md             # Spécification des 5 faces et des invariants
├── editorial-architecture.md   # Cadrage narratif et double temporalité janusienne
├── guide-profile.yml           # Invariants de l'agent conversationnel borné
├── README.md                   # Le présent fichier d'orientation
├── manuscript/n1/              # Les 4 mouvements du livre fondamental
├── annexes/                    # Pièces d'archives et traductions critiques
├── magazine/                   # Chroniques d'actualité et vulgarisation
├── chronology/                 # Chronologie comparée 1729–1769–présent
├── sources/                    # Registre des sources d'archives et bibliographie
├── editions/                   # Spécification de la Release Candidate 1 (RC1)
├── projections/                # Spécification de projection n1-working
├── deploy/                     # Cadrage d'hébergement pour 1755.acorsica.org
├── journals/                   # Journal d'amorçage et audit trails
└── site/                       # Surface statique de lecture universelle
```

---

## Passerelle éditoriale — « Révolutions lumineuses » (26 octobre 2026)

Le prochain numéro annoncé du Livre Vivant [*Rise & Fall*](../rise-and-fall/README.md), intitulé **« Révolutions lumineuses »**, prépare pour la séquence du **26 octobre 2026** (séance inscrite à l'ordre du jour du Sénat ; calendrier à recontrôler le jour même) une lecture croisée : révolutions corses ouvertes en 1729, moment constitutionnel de 1755, figures de Gaffori et de Paoli, héritages napoléoniens, mémoire patrimoniale du couvent des Capucins de Corte, et processus contemporain d'autonomie.

Cette articulation renvoie au document source [*Autonomia*](../../research/autonomia.md). Elle compare **des régimes historiques distincts**, sans attribuer aux acteurs de 1755 les positions des débats de 2026. Les preuves relatives à la sépulture de Gaffori restent un chantier archéologique et archivistique autonome. Le numéro est **en préparation, non gelé** ; le Livre Vivant 1755 conserve son propre mandat, son corpus et ses niveaux de preuve.

## Repère biographique — Gaffori et la révolution avant 1755

**Enquête OSINT du 17 novembre 2026 :** [sources génoises, correspondance, meurtre et transmission du projet universitaire](sources/enquete-osint-gaffori-2026-11-17.md). Cette enquête corrige la simplification du meurtre en « commande génoise certaine » et documente une piste concrète de transfert de papiers du général à Paoli.

La chronologie de la révolution corse ne commence pas avec Paoli : la [notice biographique critique de Jean-Pierre Gaffori](sources/notice-jean-pierre-gaffori.md) établit les repères de son action, les consultes et les expérimentations institutionnelles des années 1740–1753, ainsi que les divergences documentaires sur sa naissance (1704 ou 1710) et son assassinat (1753). Elle distingue continuité institutionnelle, hypothèses de transmission et mémoire funéraire des Capucins. Cette notice est un document de travail sourcé, non une biographie définitivement arrêtée.

**Nouvelle pièce politique majeure :** [projet de gouvernement de Gaffori, manuscrit attribué à 1753 et vendu en 2018](sources/gaffori-projet-gouvernement-vente-2018.md), contenant des propositions sur la magistrature, le trésor, la loi, l'impôt et l'enseignement. Une transcription complète et la preuve de son adoption restent à obtenir.

**Descendance et histoire familiale :** le général Gaffori a au moins un fils historiquement attesté, François-Antoine (1744–1796). Une [enquête généalogique critique](sources/gaffori-descendance-enquete-2026-11-18.md) examine la branche historique Orenga de Gaffory, avec le mariage de 1886 et le relèvement du nom de 1910, tout en distinguant les liens documentés des arbres secondaires. Les liens des personnes vivantes ne sont pas publiés sans autorisation.

## 4. Cadre institutionnel et licence

- **Porteur éditorial :** Institut Mariani, émanation R&D de l'association C.O.R.S.I.C.A., en lien avec le futur Fonds de dotation Barons Mariani.
- **Licence :** Creative Commons Attribution - Partage dans les Mêmes Conditions 4.0 International (CC BY-SA 4.0).
- **Gouvernance :** Projet ouvert non lucratif orienté vers le bien commun documentaire mondial.

---

## Écho constitutionnel contemporain — état au 9 octobre 2026

L'examen en octobre 2026 du projet de loi constitutionnelle pour une Corse autonome au sein de la République est un **point de comparaison contemporain**, et non une preuve historique relative à la Constitution de 1755. La commission des lois du Sénat a référencé l'audition ministérielle du 7 octobre ; la séance du 26 octobre est programmée. Le [Sénat identifie Muriel Jourda comme rapporteure du texte](https://www.senat.fr/travaux-parlementaires/textes-legislatifs/la-loi-en-clair/projet-de-loi-constitutionnelle-pour-une-corse-autonome-au-sein-de-la-republique.html). Ne pas anticiper les conclusions de la commission du 21 octobre ni le résultat de la séance du 26 octobre.

- [Observatoire contemporain de l'autonomie](../../research/autonomia/observatoire_processus_autonomie_corse.md)
- [Continuité parlementaire](../../research/autonomia/note_continuite_parlementaire_autonomie_2026-09.md)

Conserver la distinction entre sources primaires historiques, interprétations historiographiques et processus constitutionnel contemporain.


---

## Actualisation des preuves — audition Gatel (9 octobre 2026)

Le [registre canonique des traces](../../research/autonomia/observatoire_processus_autonomie_corse.md) distingue désormais l’annonce de l’audition du 7 octobre, l’accès ultérieurement défaillant à sa fiche officielle (404), l’absence de compte rendu pour la semaine du 5 octobre sur la page consultée et le replay non vérifié. Il serait injustifié d’attribuer à la ministre un propos sur l’effectivité du projet n° 782 sans source primaire. Cette incertitude demeure ouverte et corrigible ; les éditions datées restent inchangées.


## Journal du 9 octobre 2026 — manuscrit de 1755

La cote **1 J 7/1** est repérée dans un catalogue patrimonial de la Constitution du 18 novembre 1755, attribuée aux Archives de Corse–Pumonti ; confrontation archivistique au manuscrit décrit par Carrington encore ouverte. Deux demandes documentaires ont été adressées le 9 octobre 2026 aux Archives de Corse (Ajaccio et Bastia). [Nouvelle chronique du Magazine](magazine/2026-10-09-une-cote-pour-la-constitution.md) ; [dossier probatoire](../../research/autonomia/1755-manuscrit-1j7-1-enquete.md).


## ⛔ INTERDICTION ABSOLUE D'ENVOYER DES COURRIELS SANS VALIDATION EXPRESSE

**Règle impérative de Jean Hugues Noël Robert (9 octobre 2026).** Tout agent travaillant pour ce Corpus **N'EST PAS AUTORISÉ À ENVOYER** des courriels ou autres messages sortants en son nom, même lorsqu'une instruction générale demande « envoyer des mails », « contacter », « relancer » ou « faire les démarches ». **Le mandat ordinaire se limite à préparer des BROUILLONS (drafts) et à les SOUMETTRE à l'utilisateur pour relecture et décision.**

- **INTERDIT PAR DÉFAUT :** `send_email`, `send_draft`, réponses, transferts, campagnes d'envoi, relances automatisées ou tout outil équivalent qui expédie effectivement un message.
- **AUTORISÉ :** rédiger le texte, créer un brouillon non envoyé, fournir destinataires vérifiés, objet, pièces et URL, puis présenter ce brouillon à l'utilisateur.
- **Exception éventuelle :** seulement si l'utilisateur donne **une autorisation explicite, spécifique et actuelle d'expédier le ou les messages déterminés**, après présentation des brouillons. Une demande générale de lancement d'un projet ou un ancien accord n'est PAS une autorisation d'envoi.
- La création d'un brouillon ne vaut **jamais** envoi. Dans tous les journaux, distinguer `DRAFT_CREATED`, `SUBMITTED_FOR_REVIEW`, `APPROVED_FOR_SENDING` et `SENT` sur preuves distinctes.
- **Incident documenté le 9 octobre 2026 :** deux messages envoyés par erreur aux Archives de Corse Pumonti et Cismonte sans validation préalable ; ne pas réitérer.

## Expérimentation Musée Janus — MJ-1755-01

Le Livre Vivant **1755** fait partie du périmètre scientifique du **Musée Mariani des Possibles**. Il accueille une [mission pilote proposée](missions/mj-1755-01.md) sur la transmission d'une disposition de la Constitution corse : retour aux sources, interprétations, corrections et enquête reproductible. Il s'agit d'un **protocole non encore exécuté**, non d'un résultat démontré. La [note fondatrice Musée Janus](../../musee-mariani/musee_janus_note_fondatrice.md) expose les hypothèses communes ; 1755 conserve son corpus souverain et sa responsabilité éditoriale.

## Reconstitution critique : deux chantiers indépendants

- [Chantier A — histoire des éditions et variantes](sources/chantier-a-transmission-editions.md) : Rossi 1900, Fontana 1907, Carrington et Costanzo ; première matrice du préambule avec statuts de vérification.
- [Chantier B — établissement du texte adopté](sources/chantier-b-etablissement-manuscrit.md) : provenance du manuscrit, cote candidate 1 J 7/1, vérification matérielle, transcription diplomatique et critique.

Les résultats d'un chantier éclairent l'autre **sans jamais être substitués silencieusement**. La réception de reproductions de manuscrit ne vaut pas, à elle seule, authentification matérielle du document original.

**Point de situation consolidé au 14 octobre 2026.** Selon le [dossier du chantier B](sources/chantier-b-etablissement-manuscrit.md), les Archives du Pumonti ont confirmé par écrit que la cote **1 J 7/1** correspond au manuscrit étudié par Dorothy Carrington ; une reproduction comportant onze TIFF a également été reçue et inventoriée, sous réserve de contrôle des feuillets, lacunes, statut matériel et conditions de réutilisation. Dans le [chantier A](sources/chantier-a-transmission-editions.md), Fontana 1907 est désormais consulté sur fac-similé pour les pages 161–164 ; Rossi 1900 reste un témoin éditorial non directement consulté. **Priorité effective : partir du manuscrit désormais localisé et documenté, en confronter un segment précis à Fontana et Carrington, puis approfondir Rossi seulement lorsque cela permet de résoudre une variante attribuable.** Les états anciens de ces dossiers sont des traces datées, pas l'état actuel.

## Campagne contributive partagée

La campagne historique et documentaire 1755 est associée à ce Livre et à Diaspora par une [liaison explicite](projections/campaign-bindings.json), sans dupliquer missions ni exemplaires. [Choisir une mission](site/campaigns.html).
