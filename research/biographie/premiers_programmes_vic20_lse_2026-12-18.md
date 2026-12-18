---
title: "Premiers programmes : VIC-20 et semi-graphisme en LSE au lycée Montaury"
author: "Jean Hugues Noël Robert, baron Mariani (témoignage recueilli et mis en forme par GPT-6.2)"
date: '2026-12-18'
status: working-paper
language: fr
license: CC BY-SA 4.0
document_role: source
document_kind: biographical-research-note
visibility: public
lifecycle_state: working
update_policy: UP-DEFAULT-REVIEWED
provenance:
  origin_type: conversation
  origin_repository: JeanHuguesRobert/barons-Mariani
  origin_ref: 'Témoignage autobiographique du Principal, conversation du 18 décembre 2026 sur Inox, TextBuffer, Unicode et les langages non anglophones'
  origin_date: '2026-12-18'
  derived_from: []
review:
  status: unreviewed
  reviewed_by: []
---

# Premiers programmes : VIC-20 et LSE au lycée Montaury

## Témoignage direct recueilli le 18 décembre 2026

Jean Hugues Noël Robert se souvient avoir programmé en LSE (Langage symbolique d'enseignement) en classe de seconde au lycée Montaury de Nîmes, au début des années 1980. Il savait déjà programmer, vraisemblablement après son apprentissage sur son Commodore VIC-20. Il pense avoir lu le manuel *LSE pour tous*, dont il se rappelle le faible volume. La date exacte, le modèle de machine du lycée et l'édition du manuel ne sont pas remémorés.

Sur le matériel du lycée, il a exploité des caractères graphiques d'un jeu étendu (qu'il appelle rétrospectivement ASCII étendu) représentant des motifs binaires dans une matrice de deux colonnes sur trois lignes. Un écran textuel de 80 colonnes sur 25 lignes devenait ainsi un écran logique de 160 × 75 points, soit 12 000 positions, pour tracer des courbes. Il se souvient de 32 codes disponibles. Lorsqu'il a expliqué à son professeur qu'il était possible de tracer des courbes avec une résolution supérieure à celle de la grille de caractères, celui-ci lui a soutenu que c'était impossible. Jean Hugues Robert se souvient avoir éprouvé un véritable sentiment d'injustice : il savait, par sa propre expérimentation sur le VIC-20, que cette possibilité existait. Il a effectivement programmé la solution en LSE. Il ne garde cependant aucun souvenir que le professeur ait vu le résultat, ni, a fortiori, qu'il l'en ait félicité.

Il précise avoir déjà employé l'astuce du semi-graphisme sur le VIC-20, dont le générateur de caractères était reprogrammable. Il se souvient de la possibilité de redéfinir environ 128 caractères et d'un écran initial d'environ 22 par 23 caractères. La quantité de mémoire disponible était particulièrement faible. Le nombre exact de caractères qu'il redéfinissait et les motifs employés ne sont plus connus.

## Contexte technique et pistes documentaires

- Le VIC-20 affiche normalement 22 colonnes × 23 lignes, soit 506 positions, avec des caractères de 8 × 8 pixels. Chaque motif programmable occupe huit octets ; 128 motifs nécessitent donc 1 024 octets. Sur la machine de base, 3 583 octets sont disponibles pour le BASIC. Un bitmap monochrome théorique couvrant 176 × 184 pixels occuperait 4 048 octets, sans le programme. Le recours à un dictionnaire de motifs est une manière de réduire ce coût. Sources : [Commodore, *VIC-20 Programmer’s Reference Guide*, chapitre Working with Graphics](https://www.manualslib.com/manual/1032653/Commodore-Vic-20.html?page=97) ; [*Visiting the VIC-20 Video*, COMPUTE!, 1983](https://www.atarimagazines.com/compute/issue39/254_1_PART_IV_VISITING_THE_VIC-20_VIDEO.php) ; [8Bit Computers, fiche VIC-20](https://8bit.gioorgi.com/docs/8bit/commodore/).
- Une matrice binaire 2 × 3 offre mathématiquement 64 motifs possibles. Le souvenir de 32 codes est conservé tel quel : une éventuelle inversion vidéo ou un jeu de motifs partiel sont des hypothèses, non des caractéristiques vérifiées du terminal du lycée.
- Le [profil autobiographique Copains d'avant](https://copainsdavant.linternaute.com/p/jean-hugues-jean-hugues-noel-robert-robert-2363144) situe la scolarité à Montaury entre 1981 et 1983. La seconde se situerait donc vraisemblablement en 1981–1982 ; l'épisode est daté approximativement de 1982, sans fixer de mois.
- Le manuel *LSE pour tous* a connu des éditions en 1981 et une coédition CNDP-EPI en 1982, avec des indications pour Micral et Logabax. Source : Jacques Baudé, [« Le système LSE », 1024, n° 7, 2015](https://1024.socinfo.fr/2015/11/1024_7_2015_41.pdf), bibliographie.
- Une trace locale postérieure : Christiane Mounoud, enseignante de lettres classiques au lycée Montaury, cosigne [« Jeux poétiques », Bulletin de l'EPI n° 39, 1985, p. 121–124](https://www.epi.asso.fr/fic_pdf/b39p121.pdf). La page 124 mentionne la compatibilité avec Logabax LX 529 et R2E Micral 8022/80226, LSE 3.2 ou 3.3. Ce sont des pistes pour identifier le matériel de Montaury, pas un inventaire de l'établissement en 1981–1983, ni une identification du poste utilisé par Jean Hugues Robert.

## Lecture rétrospective

Ce souvenir précède les autres jalons recensés dans [Logique capacitaire — de Forth et LinkOS à FractaNet](../logique_capacitaire_jhr_forth_linkos_fractanet.md). Il illustre concrètement l'exploitation de ressources limitées et la différence entre les possibilités exposées par une interface et celles effectivement accessibles par programmation. Le rapprochement avec le Possibilisme et la frugalité cognitive est une interprétation rétrospective de 2026, non une doctrine formulée à l'époque.

Le 18 décembre 2026, l'auteur rapproche lui-même cet épisode du thème [*In deserto*](../in_deserto.md), explicitement présent dans son [README public](https://github.com/JeanHuguesRobert/JeanHuguesRobert/blob/main/README.md) : poursuivre le travail, construire et éprouver l'outil même lorsque sa réalisation ne rencontre pas de reconnaissance. Il évoque à cette occasion la formule « Quand t'es dans le désert ». Le témoignage distingue ainsi la contradiction initiale du professeur, l'effectivité de la réalisation et l'absence de souvenir d'une reconnaissance ultérieure. Le lien avec *In deserto* est établi par l'auteur en 2026.

L'épisode a été remémoré à l'occasion de l'étude de la consommation de mémoire d'Inox, puis d'une discussion sur Unicode et les langages non anglophones. Il ne préjuge pas du langage exact utilisé pour le semi-graphisme sur le VIC-20, ni de la date de l'apprentissage de Forth.
