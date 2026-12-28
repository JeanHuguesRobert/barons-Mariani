---
title: "Travaux futurs — Olé Olé"
author: "Jean Hugues Noël Robert, baron Mariani"
affiliation: "Institut Mariani / C.O.R.S.I.C.A."
date: "2026-12-28"
last_modified_at: "2026-12-28"
status: "published-working-delta"
version: "0.1"
document_role: magazine
document_kind: roadmap-delta
visibility: public
lifecycle_state: working
language: fr
license: CC BY-SA 4.0
update_policy: UP-DEFAULT-REVIEWED
provenance:
  origin_type: issue-inventory
  origin_repository: JeanHuguesRobert/barons-Mariani
  origin_ref: "https://github.com/JeanHuguesRobert/barons-Mariani/issues/28"
  origin_date: "2026-12-28"
  derived_from:
    - "https://github.com/JeanHuguesRobert/inseme/issues/42"
    - "https://github.com/JeanHuguesRobert/inseme/issues/46"
    - "https://github.com/JeanHuguesRobert/inseme/issues/48"
    - "https://github.com/JeanHuguesRobert/inseme/issues/75"
review:
  status: unreviewed
  reviewed_by: []
---

# Travaux futurs — Olé Olé

La mise en production d'Olé Olé sur Fracta2 ne clôt pas le projet. Elle clôt seulement un premier chantier de portabilité : le service public fonctionne, l'identité pseudonyme fonctionne, les PresenceClaims sont persistés et le contexte territorial peut déjà être enrichi par une source météorologique en temps réel.

Le prochain travail ne devrait pas être un grand « redesign ». Les paquets cognitifs encore ouverts montrent au contraire une trajectoire par petites tranches.

## 1. Rendre le premier écran réellement utile — #48

[Olé Olé — desirability sprint](https://github.com/JeanHuguesRobert/inseme/issues/48) est le chantier le plus directement orienté vers l'expérience utilisateur. Son idée centrale est de traiter Olé Olé comme une **météo locale multidimensionnelle** : autour d'un lieu choisi ou de la position courante, montrer ce que l'on sait maintenant du territoire.

Les premières dimensions envisagées sont l'atmosphère, l'ambiance humaine, la mobilité, l'énergie, la recharge et les événements ou anomalies. Le principe important est de représenter honnêtement l'absence de source : « unknown » ou « no fresh source » valent mieux qu'une précision inventée.

Ce paquet formalise aussi une frontière fondamentale : **la localisation utilisée pour répondre à une question n'est pas une contribution de présence**. Il faut donc pouvoir utiliser sa position au premier écran sans créer silencieusement une PresenceClaim.

## 2. Amorcer la boucle réseau sans fabriquer une identité captive — #46

[Invitation, progressive identity and install loop](https://github.com/JeanHuguesRobert/inseme/issues/46) vise le passage : visite anonyme → interaction utile → continuité pseudonyme → partage → retour → éventuellement récupération par courriel → installation PWA.

Le paquet est volontairement étroit : il ne cherche pas à créer un nouvel identifiant Olé Olé, mais à réutiliser les couches communes de Cogentia/Inseme. Le partage doit rester simple — Web Share, lien copié, QR — sans accès au carnet d'adresses ni mécanismes de gamification.

## 3. Faire de l'humain un capteur sans transformer Olé Olé en réseau social — #75

[Photo contributions as buffered ephemeral evidence](https://github.com/JeanHuguesRobert/inseme/issues/75) pousse plus loin le principe « human as sensor ». Une personne peut photographier quelque chose qui lui paraît important, l'envoyer, puis laisser Cogentia effectuer plus tard l'analyse sémantique.

Le point intéressant n'est pas de conserver des photos : le modèle proposé est au contraire **photo privée et éphémère → extraction sémantique → observation/claim/provenance → suppression du brut**. Le résultat durable est la connaissance qualifiée, pas l'image.

Cette capacité ouvrirait un chemin vers des observations locales plus riches : article de presse, affiche, scène publique, infrastructure, anomalie ou événement. Les cas sensibles doivent rester séparés et pouvoir être routés vers VIGILIA-SIGNAL ou Auxilia selon leur nature.

## 4. Le chantier maître — #42

[Olé Olé MVP](https://github.com/JeanHuguesRobert/inseme/issues/42) demeure le paquet maître. Il rassemble notamment les dimensions que les autres paquets déclinent : données publiques sans contribution préalable, observation humaine, futures PresenceClaims, contexte territorial, intégration des données Corsica Digital Twin, signaux EDF et IRVE, routage VIGILIA-SIGNAL, intégration Auxilia, puis les différentes couches d'identité et d'installabilité.

Il ne faut pas lire cette issue comme une obligation de tout développer avant toute mise en service. Elle est désormais mieux comprise comme une carte des capacités à explorer, à découper en tranches et à vérifier une par une.

## Ordre de marche proposé

Le prochain incrément naturel est donc **#48 : rendre le premier écran local réellement utile**, en commençant par une seule boucle complète : lieu courant ou choisi → météo/contextualisation → affichage honnête de l'état → contribution simple.

Ensuite viennent la boucle de partage et de retour (#46), puis les contributions photographiques comme preuve éphémère (#75), pendant que #42 reste la carte d'ensemble.

Cette progression conserve la logique de Corsica2038 : une capacité territoriale n'est pas déclarée parce qu'elle est imaginable. Elle est décrite, mise à l'épreuve, mesurée, conservée avec ses preuves et améliorée par petites tranches.

Le chantier technique déjà réalisé est documenté dans [Inseme #47](https://github.com/JeanHuguesRobert/inseme/issues/47), qui reste clos.
