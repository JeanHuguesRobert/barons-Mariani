---
title: "Théorie informationnelle de la Liberté et du Pouvoir"
subtitle: "Vie privée, Transparence Procédurale et présomption d'obscurité"
author: "Jean Hugues Noël Robert, baron Mariani"
affiliation: "Institut Mariani / C.O.R.S.I.C.A."
date: '2026-12-25'
last_modified_at: '2026-12-25'
version: '0.1'
status: working-paper
license: CC BY-SA 4.0
language: fr
canonical_url: https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/privai/manuscript/n2/05b-theorie-informationnelle-liberte-pouvoir.md
document_role: source
document_kind: manuscript-chapter
visibility: public
lifecycle_state: working
update_policy: UP-DEFAULT-REVIEWED
ai_assisted_by:
- "GPT-6.2 — formalisation et rédaction assistée, 2026-12-25"
provenance:
  origin_type: conversation
  origin_repository: JeanHuguesRobert/barons-Mariani
  origin_ref: "Discussion du 25 décembre 2026 sur les Data Brokers, PrivAI et la Transparence Procédurale"
  origin_date: '2026-12-25'
  derived_from:
  - research/noyau_doctrinal_rendre_capable.md
  - research/autonomia/impunite_par_obscurite_cas_corse.md
  - projects/privai/manuscript/n1/05-pathologie-du-secret.md
review:
  status: unreviewed
  reviewed_by: []
---

# Théorie informationnelle de la Liberté et du Pouvoir

> **La vie privée protège la Liberté. La Transparence protège de l'Arbitraire.**

La Transparence n'est pas une option. Cette exigence ne contredit pas la défense de la vie privée : les deux principes ne concernent pas le même objet ni le même sens de circulation de l'information. L'un protège la personne dans ses choix légitimes ; l'autre rend contrôlable l'exercice d'un pouvoir sur autrui.

Cette proposition appelle mieux qu'une adhésion morale. Peut-on établir, au sens mathématique, pourquoi ces deux protections sont complémentaires ? Le modèle qui suit isole deux mécanismes informationnels. Ses hypothèses sont explicites ; ses résultats sont conditionnels. La finalité normative — protéger la liberté et empêcher l'arbitraire — est un point de départ, non un théorème mathématique.

## 1. Liberté, pouvoir et information

Le [noyau doctrinal Rendre capable](../../../../research/noyau_doctrinal_rendre_capable.md) définit la liberté comme l'étendue de mes capacités parmi lesquelles je choisis d'en mobiliser certaines. Le choix de ne pas agir en fait partie.

Considérons une personne I et un acteur P en mesure d'affecter certaines de ses capacités. P peut être une institution, une entreprise, un autre individu ou un agent agissant sous mandat. Les rôles sont relationnels : une personne peut être protégée dans sa vie privée et tenue de rendre compte d'actes accomplis sur autrui.

Nous retenons deux exigences normatives :

- la personne doit conserver la maîtrise de ses choix légitimes ;
- les actes de pouvoir qui affectent autrui doivent être effectivement contrôlables.

L'information est un moyen d'action. Connaître les préférences, les projets ou les vulnérabilités d'autrui permet parfois de l'aider ; cela permet aussi de sélectionner des interventions qui n'auraient pas été possibles sans cette connaissance. Inversement, connaître les actes du pouvoir permet de mettre à l'épreuve leur conformité aux règles qui le bornent.

## 2. Proposition I — La vie privée réduit le pouvoir de contrôle informationnel

Prenons un modèle fini. X est l'état privé de la personne (préférences, choix, intentions), Y l'observation accessible au pouvoir et B l'ensemble des interventions dont il dispose. Une stratégie est une fonction de Y vers B.

Comparons deux régimes, toutes les autres ressources et permissions restant identiques. Dans le régime exposé, P observe Y_f. Dans le régime protégé, il observe Y_c. Supposons que Y_c soit obtenu à partir de Y_f par une fonction g : Y_c = g(Y_f). Le régime protégé est donc moins informatif au sens précis où toute observation protégée peut être reconstruite à partir de l'observation exposée.

**Démonstration.** Pour toute stratégie s_c utilisant Y_c, le pouvoir exposé peut appliquer la stratégie s_f définie par s_f(y) = s_c(g(y)). Pour chaque état de la personne, cette stratégie produit exactement la même intervention. Toute stratégie accessible sous protection est donc reproductible sous exposition ; l'inverse n'est pas nécessairement vrai. L'ensemble des interventions conditionnelles réalisables sous protection est inclus dans celui des interventions réalisables sous exposition.

Soit maintenant L(X,b) une perte associée à une intervention b : par exemple le coût imposé à la personne ou la privation d'une capacité. À distribution des états, fonction de perte et moyens d'action inchangés, le maximum de la perte moyenne que P peut imposer ne peut augmenter lorsque son observation est appauvrie. La preuve découle directement de l'inclusion des ensembles de stratégies. Le résultat vaut aussi pour les stratégies aléatoires si les deux régimes disposent des mêmes moyens de randomisation.

**Exemple hypothétique.** Deux choix privés A et B sont équiprobables. P peut bloquer l'un ou l'autre, mais pas les deux. S'il connaît le choix, il peut le bloquer à coup sûr. Si son observation est indépendante du choix, sa probabilité maximale de blocage est de 1/2. Le gain procuré par la confidentialité est de 50 points de pourcentage dans ce modèle, et non une estimation de la société réelle.

On peut également définir un ensemble de capacités robustes : celles qui demeurent exerçables sous toutes les stratégies d'intervention admissibles. Lorsque cet ensemble de stratégies se réduit, l'ensemble des capacités robustes ne peut que s'élargir ou rester inchangé.

La vie privée protège ainsi la liberté contre le contrôle informationnel sélectif. Elle ne rend pas impossible toute coercition. Et si l'information retirée servait à rendre un service volontairement demandé, une perte de capacité peut aussi survenir : la proposition ne justifie donc pas la maximisation indiscriminée du secret. Elle justifie la maîtrise par la personne des informations qu'elle confie, des finalités et des destinataires.

## 3. Proposition II — L'obscurité interdit certaines formes de contrôle

Soit A un ensemble d'actes ou d'histoires possibles du pouvoir. Une histoire inclut, lorsque pertinent, les données disponibles au moment de la décision, le mandat, les règles applicables, le traitement et les effets. Soit C(a) égal à 1 si l'histoire a satisfait un critère de conformité défini et à 0 sinon. Cette qualification est relative au critère retenu ; elle ne prétend pas résoudre mathématiquement toute question de justice.

Soit T(a) l'information effectivement accessible à un contrôleur indépendant : documents, observations externes, traces, reçus, preuves ou attestations vérifiables.

**Proposition.** Il existe une procédure de contrôle déterministe correcte pour toute histoire, fondée exclusivement sur T, si et seulement si deux histoires indiscernables par T ont toujours la même qualification C.

**Démonstration.** Si deux histoires a et b ont T(a) = T(b) mais C(a) différent de C(b), toute procédure fondée sur T doit rendre la même réponse dans les deux cas. Elle se trompe donc au moins une fois. Réciproquement, si C est constant sur chaque classe d'histoires ayant la même observation T, on peut associer à chaque observation la qualification commune à sa classe. Cette fonction est bien définie et correcte. CQFD.

L'absence de distinction informationnelle ne peut être compensée par la puissance de calcul. Une IA plus intelligente ne peut déduire, des seules traces identiques, quel acte a eu lieu. La réciproque établit l'existence mathématique d'un contrôle, pas sa calculabilité pratique à coût acceptable.

Le cas probabiliste précise cette limite : pour deux histoires équiprobables dont les observations suivent les distributions p et q, la meilleure probabilité de distinction est (1 + TV(p,q))/2, où TV est la moitié de la somme des différences absolues entre probabilités. Pour le vérifier, choisir à chaque observation l'histoire de probabilité maximale ; sommer les maxima donne (1 + TV)/2. Si les distributions sont identiques, aucune procédure ne dépasse 1/2 dans ce problème de décision. La possibilité de distinguer des histoires n'est pas la certitude de détecter chaque faute.

**Conclusion.** Une information discriminante est nécessaire à la vérification d'une conformité qui n'est pas déjà connue. La Transparence Procédurale exige en outre que cette information soit effectivement accessible, authentifiable et exploitable par un tiers, avec des ressources proportionnées.

## 4. De la détectabilité à la protection contre l'arbitraire

La détection n'est pas la correction. Un acteur peut commettre un abus parfaitement visible si personne n'a les moyens de l'empêcher, de le contester ou d'en obtenir réparation.

Un modèle élémentaire précise le rôle de la transparence. Supposons un acteur qui compare le bénéfice G d'un acte non conforme au coût attendu d'une conséquence S déclenchée avec probabilité p. Son gain supplémentaire attendu est G − pS. À G et S constants, une augmentation de p réduit ce gain. Si S vaut zéro, l'effet dissuasif de cette seule détectabilité est nul. Ce modèle suppose un calcul d'intérêt et ne décrit pas universellement les comportements humains.

Il faut donc distinguer quatre capacités : observer, vérifier, contester, obtenir une correction. Elles n'exigent pas toutes les mêmes institutions. Leur articulation est la condition d'une protection effective contre l'arbitraire. La transparence ne garantit pas la justice des règles elles-mêmes : elles doivent également pouvoir être discutées et révisées.

## 5. La Transparence Procédurale

> **Toute transparence qui ne peut être éprouvée doit être présumée fausse jusqu'à preuve du contraire.**

Cette Présomption d'Obscurité ne prétend pas démontrer une intention de tromper. Elle fixe la charge de la preuve : une transparence revendiquée ne peut conférer de crédit, de garantie ou de certification sans épreuve accessible à un tiers indépendant.

La transparence n'est pas une déclaration de l'opérateur. Elle est une capacité conférée à autrui. Elle doit pouvoir s'éprouver, notamment par une demande réelle d'accès, une reconstitution indépendante, un calcul reproductible, une contradiction et, selon la prétention évaluée, un recours effectivement exercé. Publier des milliers de pages inexploitables ne suffit pas.

Le [cadre STAKE/GAGE](https://github.com/acorsica/privai/blob/main/assurance/stake_gage.md) distingue déjà la simple affirmation, la procédure documentée et l'exercice effectif. Il fournit un instrument pour qualifier cette progression sans confondre l'échec d'une épreuve, l'absence de preuve et la réussite dans un périmètre déterminé.

La transparence n'exige pas nécessairement de livrer toutes les données privées à tous. Il faut donner les moyens de distinguer les situations pertinentes en exposant le minimum d'information nécessaire : preuve sélective, reçu, contrôle indépendant, ou autre dispositif dont la fiabilité est elle-même éprouvable. Un secret légitime ne saurait être invoqué comme dispense générale de rendre compte des effets d'un pouvoir.

## 6. Les citoyens augmentés et l'inversion de contrôle

Un citoyen pouvait déléguer à un expert l'essentiel de son investigation. L'IA personnelle permet d'envisager une inversion de contrôle : le citoyen fixe la finalité, son agent mobilise les experts, compare les informations et reconstruit les raisonnements. L'expert demeure une capacité précieuse, notamment par son expérience, ses mesures et son accès au Réel.

Mais raisonner dans le vide ne rend pas libre. Celui qui sélectionne et présente les informations peut orienter un raisonnement sans falsifier une seule donnée. Choisir le dénominateur, la période de référence, la population observée ou les faits omis revient à construire une Carte du Territoire.

D'où la proposition de Data Brokers au service des citoyens et de leurs agents, capables de solliciter des observations, de documenter les transformations, et de transmettre des données dont les représentations restent reconstructibles. Le fact checking constitue un précédent partiel : il vérifie des assertions, mais la sélection de celles qui méritent vérification doit également pouvoir être examinée.

Prenons un exemple fictif : un service coûte 1,2 million d'euros par an pour 10 000 habitants. Cela représente 120 euros par habitant et par an, soit 10 euros par mois. Si seuls 2 000 habitants bénéficient directement du service, le coût par bénéficiaire est de 600 euros par an, soit 50 euros par mois. Les trois grandeurs répondent à des questions différentes ; aucune n'établit seule l'utilité du service. L'agent doit pouvoir reconstruire les trois présentations, examiner les hypothèses, rechercher les coûts omis et demander d'autres observations.

## 7. La Certification PrivAI : éprouver la chaîne, non consacrer une autorité

Le [cadre Assurance Data Pact](https://github.com/acorsica/privai/blob/main/conformance/data_pact_assurance.md) distingue déjà l'assurance des données, celle du traitement et celle de l'autorité. Un profil de conformance des Data Brokers pourrait réutiliser cette architecture.

Deux axes complémentaires sont proposés : la Méthode (qualité des observations, critères de sélection, traitements, incertitudes et corrections) et la Transparence Procédurale (possibilité effective d'examiner et d'éprouver chacun de ces éléments). La certification serait limitée à un périmètre, une version et des épreuves ; le Track Record documenterait les résultats, erreurs et corrections dans le temps. Ces éléments devraient être exploitables par les agents autant que par les humains.

Une première épreuve candidate est simple : un tiers reçoit une affirmation chiffrée, retrouve les sources autorisées, reproduit le calcul, modifie le dénominateur, identifie les données manquantes et soumet une objection. Le protocole doit enregistrer aussi les échecs, les coûts en temps et en argent, et les dépendances envers le fournisseur. Les mêmes exigences valent pour PrivAI et ses propres sources. Il ne s'agit pas encore d'une certification délivrée.

## 8. Ce que nous avons établi et ce qui reste à éprouver

Les deux propositions démontrent une asymétrie informationnelle : réduire les informations utilisables pour un contrôle sélectif peut restreindre le pouvoir exercé sur la personne ; fournir des informations discriminantes sur les actes du pouvoir rend possible un contrôle qui serait autrement impossible. Ces résultats ne déduisent pas les valeurs morales des mathématiques. Ils établissent des conditions et des conséquences sous des hypothèses explicites.

Les objets à explorer restent nombreux : interactions répétées, inférences indirectes et réidentification, coûts de vérification, pouvoirs concurrents, secret et preuve sélective, effets de la contestation, et conséquences réelles de la mise à disposition d'agents personnels. La [mesure de la souveraineté cognitive](../../../../research/measuring_cognitive_sovereignty.md) fournit un programme d'épreuves complémentaire ; une mesure unique de liberté n'est pas supposée.

La théorie proposée est générative : elle permet de formuler des épreuves, de rechercher des contre-exemples et de corriger les institutions ou les instruments. Elle n'est pas une prescription exhaustive des moyens à employer.

**La vie privée protège la Liberté. La Transparence protège de l'Arbitraire.** Les deux servent une même finalité : rendre aux personnes la maîtrise effective de leurs choix et les moyens de contrôler les pouvoirs qui affectent ces choix.
