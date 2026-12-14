---
title: "Cas 09 : Protocoles de données souveraines décentralisées (Solid, IPFS, ATProto)"
movement: "IV — Futurs possibles"
status: "scenario-hypothesis-prototype"
visibility: public
---

# Cas 09 : Protocoles de données souveraines décentralisées (Solid, IPFS, ATProto)

## Modèle conceptuel

```yaml
resource: "Graphes de données personnelles, identités cryptographiques auto-souveraines (DIDs), archives textuelles/médias et flux de relations sociales (biens informationnels non-rivaux, mais vulnérables aux effets de réseau monopolistiques)."
community: "Utilisateurs citoyens, développeurs d'applications ouvertes, exploitants de serveurs de relais fédérés et coopératives d'hébergement de données."
access rules: "Détention d'une paire de clés cryptographiques asymétriques ; libre choix d'un hébergeur de capsule personnelle (Pod Solid, PDS ATProto) ou auto-hébergement local."
use rules: "Découplage strict entre stockage des données et applications : les applications demandent une autorisation granulaire et temporaire d'accès ; l'utilisateur conserve la propriété intégrale de ses données brutes."
maintenance: "Financement distribué du stockage et du transit réseau par les usagers (abonnements coopératifs, micro-frais d'infrastructure) ou mutualisation institutionnelle."
contribution: "Adoption de standards sémantiques ouverts (Linked Data, ActivityPub, schemas ouverts), hébergement de nœuds de relais, développement de clients interopérables."
exclusion: "Révocation cryptographique instantanée des autorisations accordées à une application défaillante ou abusive ; modération décentralisée par choix d'abonnements à des services d'étiquetage (labelers)."
rule-change authority: "Consortiums de standards ouverts (W3C, IETF), comités de gouvernance protocolaire polycentriques sans droit de veto corporatif."
cost distribution: "Paiement direct au coût réel d'hébergement ou mutualisation non-lucrative, éliminant le modèle opaque de monétisation publicitaire et d'extraction comportementale."
value capture: "Élimination des rentes monopolistiques des méga-plateformes ; conservation de la valeur sociale et créative au sein des communautés sans intermédiaire prédateur."
conflict resolution: "Droit de sécession et portabilité absolue (*exit rights*) sans perte de réseau ni d'archives ; sélection polycentrique des règles de modération par l'utilisateur."
transmission: "Identités persistantes indépendantes des serveurs et pérennité des archives personnelles transmises aux héritiers ou archivées publiquement sous mandat explicite."
failure/capture modes: "Recentralisation masquée des nœuds d'infrastructure chez les hyperscalers (AWS, Cloudflare) ; barrière cognitive de sécurité pour les utilisateurs profanes (perte de clé privée) ; réintroduction de silos propriétaires via des extensions non standard."
source status: "Spécifications de standards et protocoles vivants (Solid W3C, IPFS/libp2p, AT Protocol), articulés avec la doctrine de souveraineté humaine et de profilage borné KYS du Corpus (Robert 2026)."
```

## Analyse synthétique

Le cas des protocoles de données souveraines illustre la transposition des principes d'Elinor Ostrom à l'ère de l'enclosure algorithmique. Dans le modèle prédateur des plateformes centralisées (« capitalisme de surveillance »), les données personnelles et les graphes sociaux sont privatisés au sein de jardins clos étanches, interdisant toute sortie sans abandon de son capital relationnel.

Les protocoles comme Solid (conçu par Tim Berners-Lee) ou le triptyque DID / ATProto opèrent une dissociation salutaire : le protocole d'échange et d'interconnexion constitue un **commun public non rival**, tandis que la capsule de données (*Pod* ou profil KYS) demeure un **espace de souveraineté personnelle inaliénable**. Ce modèle prouve que le commun numérique ne consiste pas à collectiviser indistinctement les intimités, mais à fournir l'infrastructure ouverte permettant aux individus d'interagir sans maîtres.
