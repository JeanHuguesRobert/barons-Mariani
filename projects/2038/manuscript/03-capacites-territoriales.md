---
title: "Les capacités territoriales"
author: unknown
ai_assisted_by: ["ChatGPT GPT-6.2"]
affiliation: "Institut Mariani / C.O.R.S.I.C.A."
date: "2026-12-11"
last_modified_at: "2026-12-28"
status: working-paper
version: "0.3"
document_role: source
document_kind: manuscript-chapter
visibility: public
lifecycle_state: working
language: fr
license: CC BY-SA 4.0
update_policy: UP-DEFAULT-REVIEWED
canonical_url: https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/2038/manuscript/03-capacites-territoriales.md
provenance:
  origin_type: conversation
  origin_repository: JeanHuguesRobert/barons-Mariani
  origin_ref: "https://github.com/JeanHuguesRobert/barons-Mariani/issues/28"
  origin_date: "2026-12-11"
  derived_from: ["https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/research/autonomia/corsica2038_contre_rapport_pruspettiva2050.md", "https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/research/autonomia/corsica2038_capacite_experimentation_gouvernee.md"]
review:
  status: unreviewed
  reviewed_by: []
---

# Les capacités territoriales

L'autonomie de capacité articule plusieurs systèmes. Le contre-rapport Corsica2038 identifie notamment les capacités énergétique, hydrique et agricole, foncière et résidentielle, numérique et inférentielle, démocratique, financière, culturelle et patrimoniale.

Les travaux [MareNostrum](https://github.com/JeanHuguesRobert/marenostrum), [FractaVolta](https://github.com/JeanHuguesRobert/FractaVolta), [Diaspora](https://diaspora.acorsica.org) et [Mariani Village](https://village.acorsica.org) constituent des ressources de recherche complémentaires. Les scénarios économiques et techniques doivent conserver leurs hypothèses, leur provenance et leurs conditions de validité.

## Une Corse qui se connaît

Un habitant qui cherche un lave-linge ne veut pas seulement connaître le prix affiché : il veut connaître le prix livré à son domicile, sa durée de vie probable, les possibilités de réparation et le coût de son usage. Un artisan cherche des fournisseurs réellement disponibles ; une famille veut savoir à quel prix elle peut se déplacer ; une commune souhaite comprendre ce que coûte un service et ce qu'il apporte effectivement.

L'intelligence artificielle peut considérablement faciliter ces recherches. Mais elle ne peut exploiter des informations auxquelles elle n'a pas accès. La capacité de raisonner et l'accès à l'information sont complémentaires : un assistant puissant, ignorant les réalités locales, ne suffit pas.

Nous explorons donc la possibilité de constituer des **courtiers citoyens en information** (Citizen Data Brokers), accessibles aux personnes et à leurs assistants. Leur travail serait de connaître les besoins, trouver les sources, commander les observations manquantes, rapprocher les données, produire des analyses et rendre leurs résultats réutilisables. Ils ne décideraient pas à la place des citoyens. Un assistant personnel resterait au service de son mandant ; le courtier mutualiserait la connaissance du territoire.

Trois cartes vivantes permettraient d'organiser cette activité : les ressources disponibles, les capacités effectivement mobilisables et les besoins exprimés. Un véhicule disposant d'une place libre, une chambre disponible près d'un emploi, un artisan doté d'un outil particulier ou une toiture bien exposée n'ont de valeur pour autrui que si cette capacité peut être connue et mobilisée.

## Des débouchés proches de la vie quotidienne

| Besoin | Information à produire ou qualifier | Premier effet à rechercher |
|---|---|---|
| Réduire la vie chère | Prix comparables, disponibilité, coût livré | Euros économisés par foyer et par panier |
| Se déplacer et s'approvisionner | Trajets, places, délais, possibilités de groupage | Euros et heures économisés par déplacement ou commande |
| Trouver un professionnel | Compétences, territoire desservi, disponibilité, réalisations | Temps de recherche et coût par prestation |
| Mieux utiliser l'énergie | Production, coûts, usages, stockage, contraintes | Euros par mois et kWh utiles par site ou foyer |
| Faire valoir un droit | Procédures, interlocuteurs, délais constatés | Temps de démarche, nombre de démarches abouties |

Les premières observations peuvent venir de citoyens volontaires, d'entreprises, d'associations, de chercheurs et d'organismes publics. Il faut coopérer avec les producteurs existants, non reconstituer leurs patrimoines sans nécessité. Olé Olé et l'Observatoire documentaire de Corsica2038 offrent des points de rapprochement à éprouver. Les agents du Corpus peuvent être les premiers utilisateurs et contributeurs. Les informations utiles à plusieurs personnes peuvent être mutualisées ; les besoins individuels et les données personnelles ne sont pas un patrimoine public par défaut.

Le courtier peut aussi anticiper la demande à partir de besoins exprimés ou agrégés, et demander une nouvelle étude avant que chaque utilisateur la réclame séparément. Il peut produire des données analysées, mais leurs sources, méthodes et incertitudes doivent demeurer accessibles. Certifications et historique de résultats (track record) permettent de distinguer capacités annoncées et qualité effectivement constatée.

## Olé Olé : un premier démonstrateur territorial

Olé Olé constitue désormais un démonstrateur concret de cette ambition. Le service rend visibles des possibilités territoriales à partir de présences volontaires, de lieux et de contexte territorial, sans transformer ces informations en catalogue de personnes. Il relie ainsi une capacité numérique à une finalité très simple : permettre à quelqu'un de mieux percevoir ce qui est possible autour de lui avant de choisir d'agir.

Le service est une façade publique de l'Agent John et du même jumeau numérique personnel, mais son objet est territorial. Sa couche **Presence / Place** distingue notamment présence déclarée ou automatique, précision, période de validité et intentions agrégées. La donnée individuelle n'est pas exposée par défaut : la carte publique travaille sur des agrégats. Cette distinction permet de rendre l'information utile sans faire de la visibilité territoriale une surveillance des personnes.

Le 28 décembre 2026, Olé Olé a franchi un premier seuil important : le service public https://oleole.acorsica.org fonctionne directement sur Fracta2. Le frontend statique est servi par Caddy ; l'API passe par le runtime Magistral/Fracta ; l'identité pseudonyme et la persistance des **PresenceClaims** utilisent le projet Supabase existant ; le contexte atmosphérique peut être enrichi en temps réel par Open-Meteo. Un test de production a créé une présence à Corte, l'a persistée dans Supabase puis l'a retrouvée dans l'agrégat public. La migration depuis Netlify est ainsi devenue une preuve concrète de portabilité du système, plutôt qu'une simple intention d'architecture.

Cette expérience est intéressante pour Corsica2038 à un double titre. D'une part, elle montre qu'une capacité territoriale peut être mise en service par petites tranches, avec un domaine public, une interface compréhensible et des preuves observables. D'autre part, elle fournit une primitive réutilisable pour le **courtage citoyen en information** : les observations volontaires peuvent devenir une matière première qualifiée pour d'autres services, à condition de conserver provenance, portée spatiale et temporelle, incertitude et règles de visibilité.

Olé Olé n'est donc pas présenté ici comme la solution générale à l'information territoriale. C'est un terrain d'expérimentation réel : ce qui fonctionne peut être réutilisé ; ce qui échoue peut être corrigé ou abandonné ; les données et les règles restent examinables. Le dossier technique et les preuves de migration sont conservés dans [Inseme #47](https://github.com/JeanHuguesRobert/inseme/issues/47), tandis que la réflexion plus générale sur la présence relève de [Presencology](https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/research/presencology.md).

## Une activité économique au service de la capacité

La Corse pourrait ainsi développer des activités d'observation, de qualification, d'analyse et de distribution de connaissances. Une entreprise locale pourrait rendre la qualité de son offre mieux connaissable sans acheter de visibilité préférentielle ; un acheteur pourrait financer une recherche indépendante ; une commune ou une association pourrait mutualiser une étude utile à plusieurs personnes. Des abonnements, études à la demande, financements collectifs et contributions volontaires sont des modèles à éprouver. Le paiement d'une étude ne doit pas acheter son résultat.

Pour donner une échelle humaine à l'ambition, supposons 400 000 habitants en 2038, dont la moitié bénéficierait de services créant chacun 25 € de valeur brute par mois. Cela représenterait 60 millions d'euros par an, soit 150 € par an ou 12,50 € par mois rapportés à l'ensemble des habitants. Si 5 € par bénéficiaire et par mois finançaient les services, il resterait 20 € au bénéficiaire, avant d'éventuels autres coûts. Les services recevraient 12 millions d'euros par an pour couvrir leurs coûts ; ce n'est pas un bénéfice net. Ces chiffres sont des hypothèses de calcul, non des résultats ou des prévisions. Le premier enjeu est de vérifier que quelques personnes obtiennent déjà un gain réel supérieur au coût de l'information.

Le développement de cette activité suppose des données suffisamment fiables et fraîches, des moyens de qualification, des financements soutenables et une coopération durable. Il suppose aussi des interfaces accessibles sans assistant personnel, une gouvernance des accès, des possibilités de correction et de sortie, et la portabilité des connaissances. Les difficultés de production et de financement sont constitutives du projet, et non secondaires.

L'information peut également être exportée sans transport maritime : une compétence acquise en Corse pour résoudre un problème insulaire pourrait servir ailleurs. Cette possibilité dépendra de la qualité des services réellement démontrés et de leur capacité à répondre à des besoins extérieurs.

Chaque capacité territoriale sera ainsi examinée à travers ses interdépendances, ses moyens, ses effets observables, leur répartition et leurs incertitudes. La connaissance n'est pas une finalité isolée : elle aide à mobiliser l'énergie, le foncier, le temps, les compétences et les ressources humaines.
