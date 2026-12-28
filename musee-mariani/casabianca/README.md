---
title: Dossier Casabianca
author: unknown
affiliation: Institut Mariani / C.O.R.S.I.C.A., 1 cours Paoli, F-20250 Corte, Corsica
date: null
license: CC BY-SA 4.0
status: working-paper
document_role: index
document_kind: readme
visibility: public
lifecycle_state: working
language: fr
update_policy: UP-DEFAULT-REVIEWED
provenance:
  origin_type: unknown
  origin_repository: unknown
  origin_ref: unknown
  origin_date: unknown
  derived_from: []
review:
  status: unreviewed
  reviewed_by: []
---

# Dossier Casabianca

Parent: [Musée Mariani — préfiguration](../README.md).

Sous-corpus canonique consacré à la généalogie et à l'histoire familiale de Casabianca. Il alimente notamment la projection `projects/suicide-corse/manuscript/17-genealogie.md`.

## Source pivot retrouvée

Le 18 septembre 2026, une recherche Gmail en lecture seule a retrouvé le document complet de Rose-Marie de Casabianca (« Moussia »), **_La famille de Casabianca de 1400 à nos jours_ (2010)** : PDF de 192 pages, fichier `Histoire Famille de Casabianca.pdf`, 3 456 540 octets. La copie la plus ancienne actuellement repérée est jointe au message Gmail `12fdbed7e91375ba` du 10 mai 2011, objet « Fwd: Rose-Marie de Casabianca ». Des copies identiques sont encore présentes en décembre 2024.

L'avant-propos explique que l'ouvrage prolonge les recherches commencées en 1973 par Marguerite de Casabianca dite Guite (sœur Maria-Ancilla), sœur du père de Moussia, puis reprises et complétées par Moussia. Il cite notamment les tableaux de Nicolas Battestini, les recherches de Philippe Donati et des fonds d'archives civils et militaires.

L'ouvrage précise lui-même son statut : travail de vulgarisation familiale « sans prétention scientifique ». Il affirme toutefois qu'à partir du début du XVe siècle la filiation est établie par textes historiques et actes d'état civil. Chaque maillon important doit donc être contrôlé quand cela est possible.

## Organisation

- `sources.md` — provenance et critique des sources ;
- `arbre-travail.md` — arbre relationnel en cours de reconstruction ;
- `personnes.tsv` — futur relevé structuré personne/relations/source/preuve ;
- `questions-ouvertes.md` — maillons à fermer et contradictions ;
- `projection-marie-louise.md` — règles de sélection vers *Suicide Corse*.

## Livre Vivant Rise & Fall

Le chapitre [Les Casabianca — six siècles d’histoire corse](../../projects/rise-and-fall/manuscript/book/09-les-casabianca.md) et son [registre de couverture](../../projects/rise-and-fall/manuscript/annexes/casabianca-dossier-sources.md) prolongent ce dossier depuis le 28 décembre 2026. La phase de corroboration externe est ouverte ; les relations du graphe attribuées à Moussia conservent leur statut.

### Collation des tableaux du 28 décembre 2026

Les pages 139–143 (tableaux 1, 1 bis, 2 et partie historique du tableau 3) ont porté le graphe à 136 personnes et 201 relations. L’[annuaire documentaire](../../projects/rise-and-fall/projections/casabianca-personnes/casabianca-annuaire.md) en projette 134 fiches historiques, générées par `scripts/ops/render-casabianca-directory.py`. Les divergences figurent dans [questions-ouvertes.md](questions-ouvertes.md). Les tableaux ultérieurs, les actes et les descendants non encore représentés restent à dépouiller.

### Deuxième collation des tableaux

405 personnes et 633 relations, 403 fiches projetées. Les tableaux 5 à 12 apportent les branches d’en haut, sénatoriale, Ampugnani, Normandie, Bastia, Rossi, Rivarola, Vidau et Donati. Les tableaux 4 et 13–15 sont partiellement transcrits, 4 bis a été consulté mais reste à transcrire. Les relations nouvelles sont toutes rattachées à la source familiale ; les contradictions sont conservées dans questions-ouvertes.md.

### Premier enrichissement biographique

Le registre [biographies.tsv](biographies.tsv) contient 82 entrées pour 75 personnes : 70 notices d’après Moussia, 12 rapprochements documentaires externes, dont la Cour des comptes, Léonore et le catalogue japonais NII. Le générateur projette les deux familles de sources séparément. La collation biographique reste progressive : 328 des 403 fiches publiques ne comportent pas encore de notice biographique propre.

### Deuxième enrichissement biographique

409 personnes, 641 relations, 407 fiches publiques ; 120 entrées biographiques pour 106 personnes, dont 18 confrontations indépendantes. Les 14 enfants de François-Xavier IV sont représentés. Les tableaux 4, 4 bis et 13–15 ont été relus intégralement ; leur descendance contemporaine n'est pas intégralement transcrite publiquement. Reprendre par les pages originales et la provenance, non par la mémoire de conversation.

### Troisième tranche biographique et patrimoniale

138 personnes enrichies par 153 entrées biographiques (dont 18 externes). Collation des Rossi, des sept filles de Raphaël III et des Donati ; dossier patrimoine, titres et mémoire maritime : convention de 1839, association de 1988, inventaire des actes de noblesse, trois variantes d’armoiries et sept unités navales (la dernière annoncée). Le texte du chapitre est enrichi sur le Prieuré.

### Bibliographie et index de Moussia

- [Bibliographie structurée](bibliographie-moussia.tsv) : 59 références des pp.179–181, état documentaire et liens retrouvés.
- [Index structuré](index-moussia.tsv) : 100 entrées des pp.185–187 ; 47 identités du graphe rapprochées sans ambiguïté dans ce relevé, 3 entrées ambiguës, autres entrées contextuelles ou personnes externes. Le lien vers une identité ne constitue pas une preuve d’état civil.
- [Projection lisible](../../projects/rise-and-fall/manuscript/annexes/casabianca-bibliographie-index.md).

### Nouvelle tranche : collatéraux Neri, Pierre et Donati

177 personnes enrichies par 203 entrées biographiques. Pages 34–54 et 127–135 exploitées : carrières, transmissions et corrections de filiation. Les enquêtes longues sont différées dans les paquets #193–196 ; le relevé en largeur reste piloté par #64.

### Ampugnani, Normandie et Bastia — couverture en largeur

205 personnes enrichies, 236 entrées. Relecture p.54 (voix de Guite), pp.87–90 et 105–118 ; nouvelle section du chapitre, matrice de couverture mise à jour. Enquêtes longues #193–196 maintenues différées.

### Travail, ancrage corse et transmission

Le chapitre enrichi relie les biographies à l’analyse de Moussia sur les migrations professionnelles, et développe les contributions de Guite, Moussia et Paule (pp.5–6, 29–35, 132–134). 208 personnes enrichies par 245 entrées ; aucun nouveau nom contemporain ajouté.

### Rossi : alliances et transmission

Relecture pp.95–106 et 120–123 ; 224 personnes enrichies, 261 entrées. Médiation de Jean-Quilico, parcours de Pierre-François, sept filles de Raphaël et distinction entre extinction du nom et continuité des lignées.

### Neri : collation des premiers tableaux

420 personnes, 659 relations, 258 personnes enrichies par 299 entrées. Quatre personnes nommées dans le récit mais absentes des tableaux ajoutées ; variantes et dates contradictoires conservées. Voir le dossier des sources.

### Tableaux 5–10 bis : collation narrative

422 personnes, 661 relations, 304 personnes enrichies par 345 entrées ; 421 fiches sélectionnées. Deux personnes historiques ajoutées et contradiction p.112 explicitée. Voir dossier des sources.

### Rivarola et Donati : derniers tableaux

426 personnes, 666 relations, 425 fiches sélectionnées, 338 personnes enrichies par 379 entrées. Quatre ascendants Rivarola-Barbaggi ajoutés, 30 fiches existantes enrichies ; contradictions préservées. Voir le dossier des sources.

### Passe ciblée sur les notices restantes

426 personnes, 666 relations, 425 fiches, 362 personnes enrichies, 403 entrées. 63 fiches sans notice ; limites explicites de Moussia distinguées des lacunes de collation.

### Bilan de la première exploration en largeur

431 personnes, 672 relations, 430 fiches sélectionnées, 378 personnes enrichies, 419 entrées. 52 fiches sans notice qualifiées dans l'audit paginé. La couverture des générations récentes, les ambiguïtés de filiation et les images restent ouvertes.

### Deuxième exploration — manuscrits

Quatre entrées indépendantes ajoutées à Lucien Biadelli, dont deux passages de Masson, un index d'état civil et une piste généalogique. 423 entrées biographiques, 378 personnes enrichies ; personnes et relations inchangées. Voir le dossier manuscrits et provenance.

### Deuxième passe de provenance Biadelli

Quatre entrées indépendantes supplémentaires (427 au total), annuaires, sommaire de 1913 et notice CTHS. Graphe inchangé ; les descendants identifiés extérieurement sont documentés dans l’annexe avant extension de la provenance des fiches.

### Provenance extérieure des fiches — Biadelli-Zubiaurre

434 personnes, 677 relations, 433 fiches, 381 personnes enrichies, 435 notices. Trois fiches historiques hors Moussia, cinq liens dont trois hypothétiques. Le générateur résout les sources primaires extérieures dans les notices liées et indique la provenance des relations. Les nombres du bilan Moussia restent des instantanés de sa première exploration.

### Quatrième passe de localisation des manuscrits

Beaucour : Sudoc 086496123 et 040861554, exemplaires localisés par XML et multiwhere. Fleur : pp.34–42,129–130,158–166 à retrouver. Germiny : brouillon photocopié et lettres 1963–1964 attestés par Moussia. Aucun changement de graphe.

### Deuxième exploration — interventions parlementaires

LC01 : opinion de Luce, 28 nivôse an IV, Moniteur t. XXVII p.256 et pp.258–259, texte OCR consulté. 436 entrées biographiques (+1), graphe inchangé. Analyse et références dans l'annexe actes et correspondances.

### Notice approfondie de Guite

La fiche CAS-GUITE-1903 comporte 13 entrées : cinq issues du récit de Moussia, un témoignage familial attribué et sept références extérieures. Le générateur distingue désormais les témoignages familiaux non publiés ailleurs des sources documentaires, sans leur donner un lien fictif ni les attribuer à Moussia. Personnes et relations inchangées.
