# Capable — contrat de publication

**Adresse de départ retenue le 29 octobre 2026 : https://capable.acorsica.org**.

Ancienne cible `capable.lepp.fr` : domaine définitivement abandonné (confirmation du Principal, 20 décembre 2026). Ne pas tenter de le rétablir ni de l’utiliser comme cible de publication, de supervision ou de diagnostic. Le 20 décembre 2026, Fracta2 a vérifié HTTP 200 sur les chemins `/`, `/candidate.html`, `/en-preparation.html`, `/guide.html`, `/matrix.html` et `/n1.html` du domaine canonique. Contrôle depuis Fracta2 le 4 décembre 2026 : `capable.acorsica.org` résout et répond HTTP 200 en HTTPS ; `capable.lepp.fr` ne résout plus. Ce contrôle de l'accueil ne vaut pas recette de toutes les projections.

Le rattachement à `acorsica.org` marque la continuité des travaux de société civile de C.O.R.S.I.C.A. sur l'autonomie de la Corse (article 72-5) et des contributions transmises à la commission des lois de l'Assemblée nationale. La forme exacte de l'intégration parlementaire doit rester étayée par les pièces sources avant toute affirmation publique plus précise.

Capable est un référentiel ouvert de **doctrine, méthodes et outils d'Autonomie de Capacité**, réutilisable sans adhésion à un parti ou soutien à une candidature. L'activité éditoriale associative et la candidature présidentielle personnelle restent distinctes quant aux responsabilités, moyens et obligations électorales.

## MVP

Le premier site doit rendre visibles, sans dépendre d'un backend complexe :

1. l'objet du Livre Vivant ;
2. la Campagne du Réel ;
3. la chronologie ;
4. les acteurs ;
5. la matrice ;
6. les demandes et réponses ;
7. les pièces publiques ;
8. le protocole de contribution ;
9. un historique des corrections.

## Source-first

Le site est une projection du Corpus. Il ne devient pas la source canonique des faits.

## Pages minimales

- `/` — manifeste et état courant ;
- `/campagne/` — vue d'ensemble ;
- `/matrice/` — matrice filtrable ;
- `/acteurs/` — acteurs, rôles, états ;
- `/chronologie/` — événements ;
- `/contribuer/` — corrections / objections / contributions ;
- `/sources/` — index des pièces publiques ;
- `/methodologie/` — Réel, résolution, statuts probatoires.

## Surfaces réservées pour la présidentielle 2027

Deux surfaces sont désormais prévues sans obligation d'implémentation avant le dépôt de la requête au Conseil constitutionnel :

- `/marche/` — Marche du Soleil, étapes, traces et Journaux du Soleil ;
- `/presentations/` — Observatoire des Présentations 2027, proclamations sourcées, états normalisés et rapprochement officiel.

Sources :

- `projects/capable/campaign/marche-du-soleil.md`
- `projects/capable/campaign/observatoire-presentations-2027.md`

La contrainte P0 liée au dépôt de la requête au Conseil constitutionnel était une **contrainte historique avant le 7 octobre 2026 à 18 h**. La requête ayant depuis été enregistrée sous le n° **2026-6589 SEN**, cette phrase ne constitue plus une priorité opérationnelle courante.

## Exigences

- chaque affirmation importante doit pouvoir remonter à sa source ;
- conserver les UNKNOWN visibles ;
- distinguer fait, interprétation et qualification ;
- aucune adresse personnelle non destinée à publication ;
- liens stables vers les commits / sources ;
- page lisible sans JavaScript ;
- export machine-readable de la matrice ;
- pour l'Observatoire, ne jamais assimiler contact, intérêt, intention, promesse, envoi et validation officielle.

## Publication canonique locale — 22 décembre 2026

Les aperçus publics, la fabrication des ressources et la convergence de la
publication canonique constituent une chaîne de travaux SPF sur Fracta2.
Chaque résultat vérifié réveille son successeur via le journal durable
d'ONA. Un résultat déjà transmis est dédupliqué. Le webhook GitHub de
Barons-Mariani, inscrit le 23 décembre 2026, transmet les observations de
push sur main au premier consommateur ; il ne confère aucune autorité de
publication. Les contrôles périodiques servent de réconciliation subsidiaire.
La qualification de bout en bout du premier push est suivie dans Operium #87. Le consommateur
`--latest-local --book capable --publish` utilise le résultat durable vérifié
et le broker propriétaire existant. Les formats de travail convergent sans
modifier les éditions gelées. Le Reality Test de publication et la reprise
automatique ont été vérifiés (Operium #87, Barons-Mariani #112).

Les deux workflows de fabrication restent mobilisables sur demande, en
lecture seule pour le code source. Le calcul ordinaire et les commits de
projections sont effectués sur Fracta2 ; le runner distant ne déclenche
plus de déploiement SSH et ne publie plus les projections dans Git. Les instructions historiques de
provisionnement ci-dessous documentent l'ancien chemin, non le chemin actif.
Ne pas réinstaller cette ancienne délégation.

## Publication canonique automatisable — 13 novembre 2026

**Objet :** faire apparaître dans `https://capable.acorsica.org/` la dernière projection publique **« en préparation »**, sans écraser les fichiers durables `book.*` ni les éditions datées. L'accueil et `en-preparation.html` doivent conduire à `candidate.html` ; la release expose également `candidate.pdf`, `candidate.epub`, `candidate-manifest.json`, `candidate-formats.json` et `candidate-deploy.json`.

**Implémentation sur main :** [déployeur atomique](../../../scripts/ops/deploy-capable-working.py), [déclencheur SSH fixe](../../../scripts/ops/capable-deploy-trigger.sh), [test non privilégié](../../../scripts/ops/check-deploy-capable-working.py) et job `deploy-capable-canonical` du [workflow existant](../../../.github/workflows/living-books-news-previews.yml). Le déployeur lit les *blobs Git immuables* d'`origin/main`, vérifie les 27 sources et les empreintes PDF/EPUB, copie la release courante dans une nouvelle release nommée par son contenu, conserve le Livre durable et bascule atomiquement le lien `current`. Une reprise identique n'ajoute aucune release. Le contrôle d'acceptation vérifie ensuite publiquement HTTPS, les fichiers et le reçu.

**Préparation administrative unique (nécessaire avant activation du job) :** installer le déployeur et son déclencheur comme programmes **appartenant à root, non modifiables par le compte de déploiement**, configurer un droit `sudo` limité à l'exécutable de déploiement validé, et une clé SSH dédiée dont l'entrée `authorized_keys` utilise `restrict,command="/usr/local/sbin/capable-deploy-trigger"`. Ne pas transmettre une clé SSH générale ou réutiliser le compte personnel dans les secrets de CI. Il revient au propriétaire de Fracta2 d'autoriser et d'effectuer ce provisionnement administratif ; la simple présence d'un runner n'y donne pas droit.

Cette installation est rassemblée dans [un script d'amorçage administratif](../../../scripts/ops/bootstrap-capable-canonical-deploy.sh) : le propriétaire l'exécute **une seule fois en tant qu'`ubuntu` depuis sa session SSH Fracta2**, avec `sudo` interactif si nécessaire. Il installe les deux programmes root-owned, crée une clé dédiée à commande forcée, renseigne les secrets GitHub par `gh`, déploie la candidate et vérifie les fichiers réellement servis **avant d'activer** `CAPABLE_CANONICAL_AUTODEPLOY=true`. Ne pas exécuter ce bootstrap depuis un job CI ni contourner les autorisations de la plateforme.

**Paramètres GitHub Actions du même dépôt :**
- Variables : `CAPABLE_CANONICAL_AUTODEPLOY=true`, `CAPABLE_DEPLOY_HOST` (hôte Fracta2), `CAPABLE_DEPLOY_USER` (compte ayant la clé restreinte).
- Secrets : `CAPABLE_DEPLOY_SSH_PRIVATE_KEY` (clé dédiée), `CAPABLE_DEPLOY_SSH_KNOWN_HOSTS` (empreinte SSH vérifiée indépendamment, pas une capture non authentifiée).
- Tant que le booléen n'est pas activé, le job canonique est **désactivé sans bloquer GitHub Pages**, tandis que le test d'atomicité est intégré à la CI. Ne jamais afficher « déployé sur le site canonique » avant que les reçus distants et HTTP soient conformes.

**Vérification et continuité :** [issue Capable #158](https://github.com/JeanHuguesRobert/barons-Mariani/issues/158) pour l'activation sur Fracta2 ; [#112](https://github.com/JeanHuguesRobert/barons-Mariani/issues/112) pour la Factory ; [#152](https://github.com/JeanHuguesRobert/barons-Mariani/issues/152) pour la sélection éditoriale. La publication GitHub Pages fonctionne indépendamment de l'activation sur Fracta2.

## Livre Vivant public en préparation — actualisé le 20 novembre 2026

Les 42 sources de la [version en préparation](../editions/2026-10-28-projection-candidate-n1.md), comprenant la [proposition nationale de révision constitutionnelle de l'article 72](../doctrine/revision_constitutionnelle_article_72.md), sont assemblées en [HTML](../../../previews/en-preparation/capable.html), [PDF](../../../previews/en-preparation/capable.pdf) et [EPUB](../../../previews/en-preparation/capable.epub), avec [reçus et empreintes](../../../previews/en-preparation/capable-formats.json).

**La version en préparation est déjà publiée** sur [capable.acorsica.org/candidate.html](https://capable.acorsica.org/candidate.html), ainsi qu'en [PDF](https://capable.acorsica.org/candidate.pdf) et [EPUB](https://capable.acorsica.org/candidate.epub). Cette disponibilité est distincte de tout arrêt définitif d'une édition. Le contrat de convergence est de servir la même projection non gelée sur `/book.html`, `/book.pdf`, `/book.epub` et leurs alias `candidate.*`. Les éditions réellement gelées sont conservées sous `editions/`. La mise en service de ce contrat doit être confirmée par les empreintes des six routes, et non déduite de ce document.

## État constaté au 28 octobre 2026 — projection ≠ source

La première publication du site est désormais effective. Le point d'entrée `/en-preparation.html` est une **page d'accès** au texte de l'édition de travail, non une édition gelée ni la reproduction intégrale de celle-ci. Le journal ouvert le 9 octobre 2026 est conservé dans `projects/capable/editions/2026-10-09-en-preparation.md`. Le plan de composition de la version actuelle se trouve dans `projects/capable/editions/2026-10-28-projection-candidate-n1.md`. Les actualités du 26 et du 27 octobre sont documentées dans ce texte et sur la page d'accès, sans réécriture automatique des anciennes projections de travail.

Les **projections historiques** du Livre (`book.html`, PDF, EPUB) et du lancement (`n1.html`) ont été mises en ligne dans la release du 27 octobre. **Aucune édition Capable n'a été gelée.** À la date de cet audit, les contenus des pages historiques `annexes.html`, `cases.html`, `magazine.html` ont été conservés **sans preuve d'une régénération sémantique récente**. Leur provenance et leur éventuelle convergence demeurent à examiner : ne jamais les remplacer par une projection vide pour obtenir une symétrie de façade.

Le Guide a fait l'objet d'une publication corrective le 28 octobre. Les tests publics de conversation sourcée et de préparation de brouillon sont réussis ; le profil `capable`, le mandat COP et la stratégie `doctrinal_synthesis` ont été validés sur Fracta2. La politique effective de conservation des requêtes et traces demeure non démontrée et son étude est différée, sans garantie de zéro rétention.

## Matrice des prochaines propagations éditoriales

| Élément du Corpus | Destination candidate | Statut et règle |
| --- | --- | --- |
| `projects/capable/editions/2026-10-09-en-preparation.md` | `en-preparation.html` et aperçu HTML versionné | Maintenir un accès traçable au texte courant ; ne pas qualifier d'édition finale |
| `projects/capable/manuscript/` | `book.html`, PDF, EPUB | Texte durable : revue contradictoire des modifications, puis rendu déterministe et contrôle |
| `projects/capable/manuscript/essai-quest-ce-que-la-politique.md` | Livre ou publication autonome | En atelier, non promu ; décision éditoriale explicite nécessaire |
| `projects/capable/research/ccm-quest-ce-que-la-politique.md` | Annexes scientifiques, références | En cours de revue ; ne pas présenter comme annexe validée |
| Archives déjà servies `magazine.html`, `annexes.html`, `cases.html` | Sources canoniques à retrouver | Provenance inconnue à ce stade : préserver, identifier, puis comparer avant régénération |

La prochaine opération de fond est un **différentiel sémantique source-first**, non un déploiement systématique. Pour chaque proposition : source, date de validité, type (fait / interprétation / proposition / inconnu), destination, arbitrage et preuve après publication.

Suivi : [audit différentiel du 27 octobre](freshness-audit-2026-10-27.md) et [Cognitive Packet #152](https://github.com/JeanHuguesRobert/barons-Mariani/issues/152).

## Hébergement mutualisé Fracta2 — décision du 29 octobre 2026

**Choix de plateforme :** héberger le site associé au Livre Vivant Capable sur **Fracta2**, en réutilisant la chaîne d'hébergement prévue pour `jhn.baronsmariani.org`, plutôt que de dépendre de Netlify. Conserver l'URL éditoriale canonique **`https://capable.acorsica.org`** ; mutualiser le socle d'exploitation, **pas** les identités publiques, mandats, données ou secrets.

**Réutilisation recherchée :** même reverse proxy / terminaison TLS, administration des domaines, supervision, mécanisme de build et de déploiement, sauvegarde et retour arrière ; un hôte virtuel / routage propre à Capable et un répertoire d'artefacts distinct. Le contenu statique (Livre, Magazine, annexes, éditions) ne doit pas attendre l'achèvement des services dynamiques JHN. Les éventuels services conversationnels/API sont isolés et raccordés seulement après vérification des mandats et des protections.

**Recette nécessaire avant mise en service :** inventorier les services et ports déjà employés par JHN sur Fracta2, contrôler le Caddyfile réel et les droits d'accès ; choisir le répertoire de publication et les permissions ; valider DNS, certificat, réponse HTTP, liens, empreinte du manifeste et publication `en-preparation` ; tester rollback et absence de régression pour JHN. Corriger les anciennes URL `capable.lepp.fr` et les balises canonical, mais ne pas supposer que le DNS ou le déploiement sont déjà effectifs.

**Coordination :** publication des Livres Vivants dans `barons-Mariani#112` ; évolution de l'identité JHN dans `inseme#33` et migration de LePP dans `inseme#59`. Ne pas créer un second moteur de publication ni intervenir sur la production sans contrôle du socle partagé.

## 9 décembre 2026 — migration du propriétaire de déploiement vers la composition commune

Le consommateur CI commun prépare désormais Capable avec ses ressources et
émet une demande d'activation exacte (répertoire, empreinte du reçu, current
attendu, arguments du propriétaire), sans émettre d'autorisation.
Le noyau Operium [6952de5](https://github.com/JeanHuguesRobert/operium/commit/6952de5c3409a9c864c00931fe0af77650d125f3)
est réutilisé par le point d'entrée historique
`/usr/local/sbin/deploy-capable-working --composed-candidate ...`.
Il conserve le verrou `.capable-working-deploy.lock`, vérifie l'inventaire,
le reçu public v2, la base active et les éditions durables, et bascule
atomiquement. L'ancienne voie `--revision ... --apply` refuse de remplacer
une release composée ; elle reste utilisable avant migration.

Installation administrative à effectuer sous le mandat existant : installer
le noyau Operium validé en
`/usr/local/lib/operium/activate-living-book-release.py` et le nouveau
déployeur canonique en `/usr/local/sbin/deploy-capable-working`, tous deux
root-owned, à partir des révisions vérifiées. Ne pas élargir le sudoers
historique de la CI : l'activation composée requiert l'admission COP de
l'effet exact, indépendamment de la fabrication. Aucun deuxième propriétaire
ou verrou n'est introduit. Le workflow historique v1 ne devient pas
automatiquement un consommateur de composition ; raccorder le dispatch
récurrent au consommateur commun et au broker avant de déclarer la migration
opérationnelle (#285, #348, #158). Le test
`check-capable-composed-release.py --run ... --activation-kernel ...`
exerce la bascule et son rejeu sur une origine temporaire, depuis l'artefact
CI réel. Vérifier la production séparément.

## 9 décembre 2026 — convergence des sélections et de l'accueil

Les listes ordonnées de la prévisualisation historique de quatre livres sont
déclarées dans [living-book-news-selections.json](../../../scripts/ops/living-book-news-selections.json).
Le rendu historique reste un adaptateur distinct de la Factory Cogentia :
aucune seconde sélection n'est maintenue dans son code Python. Le manifeste
et l'ordre des sources sont conservés ; les décomptes de Capable sont dérivés
des listes. La sélection des ressources publiques reste indépendante.

L'accueil, le parcours avec son IA et les pages d'extension sont générés par
[render-living-book-homepage.py](../../../scripts/ops/render-living-book-homepage.py)
à partir de [homepage.json](homepage.json), schéma
`living-book-homepage/v2`. Le menu, le pied de page, les panneaux
éditoriaux, les parcours et les pages facultatives sont des données. La
Marche du Soleil est une page d'extension déclarée, pas une fonctionnalité
obligatoire du générateur. Le même menu est rendu sur les trois pages,
avec des liens relatifs au bon niveau et l'indication de la page courante.
L'identité graphique reste paramétrable via les styles du livre.
Le Guide, les éditions et les autres pages historiques ne sont pas
régénérés par ce composant.

Test : `python3 scripts/ops/check-living-book-homepage.py` depuis la racine
du dépôt. Il contrôle Capable et un profil de L'Orta sur une origine
temporaire, sans modifier le site de L'Orta. La généralisation de cette
navigation aux autres pages de travail et aux autres livres reste une
tranche distincte (#274/#112).

## 9 décembre 2026 — navigation des surfaces de travail et participation

`homepage.json` déclare les pages de travail dont le menu principal est
projeté par le moteur commun. Les anciennes projections `book.html` et
`n1.html` restent intactes et accessibles depuis En préparation. Les
dossiers historiques restent accessibles depuis Cas du Réel. Le lecteur
portable renvoie à l'accueil canonique sans dépendre de l'origine de lecture.

`participation.json` décrit les compléments institutionnels et les cibles
facultatives de contribution. Le moteur
`scripts/ops/render-living-book-participation.py` tire l'identité de l'éditeur,
de la direction et de la licence du manifeste Living Book canonique.
Le cadre Capable est réconcilié avec le README éditorial existant : l'Institut
Mariani est l'unité de recherche, LePP relève d'un chantier distinct. Le
formulaire commun prépare localement une correction, contradiction, source,
proposition, question ou droit de réponse. Les anciens identifiants de
matrice restent disponibles ; aucun envoi automatique ni adresse de
messagerie supposée. La destination historique contact@lepp.fr n'est plus
proposée faute de confirmation pour le périmètre actuel. Le canal GitHub
existant reste accessible.

Régénération : exécuter le moteur de participation, puis le moteur d'accueil,
avec les deux configurations du site. Tests de projection et contrat
navigateur dans la CI. Le déployeur v1 actuellement installé publie seulement
son sous-ensemble historique ; le compositeur commun inclut désormais les
autres pages déclarées. Leur présence dans Git ne signifie pas activation sur
le site public. Suivi de la migration #158 et Cogentia #285.

## 9 décembre 2026 — consommation de la Factory inter-dépôts

L'implémentation commune des surfaces se trouve maintenant dans Cogentia,
`scripts/lib/living-book-factory/site/`. Barons-Mariani conserve les
configurations éditoriales et projections statiques, mais plus de copie
du moteur ni de sa feuille CSS source.

Depuis la racine du dépôt, avec un checkout de Cogentia disposant de la
révision épinglée, exécuter :

```sh
python3 scripts/ops/factory-site.py projects/capable --check
```

Omettre `--check` pour régénérer. Si le checkout frère n'est pas résolu,
indiquer son chemin avec `LIVING_BOOK_FACTORY_REPO`. Python 3 et PyYAML
sont nécessaires. L'adaptateur lit les blobs Git immuables de la révision
déjà épinglée dans le workflow des ressources, jamais le contenu modifié
du checkout. Le workflow des éditions utilise cette même révision. Les
anciens points d'entrée Python ne sont plus que des adaptateurs de
compatibilité. Aucun téléchargement implicite ni installation de
dépendance n'est effectué par l'adaptateur.

La migration du moteur a été contrôlée octet pour octet sur les pages
Capable existantes. Cogentia est un deuxième consommateur réel, avec un
accueil de lancement préservé et ses propres sections de participation.

## 9 décembre 2026 — convergence des sélections et du rendu des éditions

La sélection ordonnée de l'édition de travail est désormais
`projects/capable/projections/reader-working.yml`, déclarée par
`living-book.yml`. Le JSON (sous-ensemble de YAML) évite un second parseur
dans l'adaptateur historique. Les 46 documents et leurs parties sont
communs aux deux moteurs : Livre, Magazine, Cas du Réel, Annexes, Notes
éditoriales. Les sources de recherche hors projet exigent une sélection
explicite et une visibilité publique. L'identité de l'édition est celle
déjà enregistrée dans `edition-identity.json`, sans recréation de 3Code.

La CI des ressources exécute une recette comparative de la Factory
épinglée : même sélection et empreintes, identité EPUB, 3Code en trois
formats, ancres sources stables, deux rendus identiques, XML EPUB valide,
sommaire PDF multipage. Le rendu commun reste en comparaison, sans
remplacer les projections historiques de production. Il faut encore
mutualiser la quatrième de couverture/cartouche QR, la structure de
lecture et la provenance visible, vérifier la qualité typographique et
le contrat du déployeur avant la bascule. Ne pas traiter une recette
d'intégrité comme une équivalence graphique ou éditoriale.

## 9 décembre 2026 — Faire vivre ce Livre

La Factory génère le parcours commun dans `tract/index.html`, avec
`tract.pdf`, `tract.html`, `tract-qr.svg` et `tract.json`.
La mission de base est de contribuer au Livre Vivant. Le parcours permet
de contribuer, télécharger le modèle, le reproduire et le transmettre ;
la singularisation par John reste explicitement en préparation.

Le workflow commun archive les modèles séparément et dans le paquet
de ressources authentifié. Le transport vérifie leur provenance et leurs
empreintes, l'assembleur gère un espace `tract/` appartenant à la release
et ajoute « Faire vivre ce Livre » au menu d'accueil et le parcours au
sitemap. Si la destination contributive n'existe pas dans l'origine
candidate, le bouton et l'espace ne sont pas publiables ; le modèle reste
fabriqué. Une disparition après activation ou une divergence de fichiers
déjà possédés par la release entraîne un refus, non un écrasement.

Le propriétaire de déploiement demeure le même ; aucun nouveau canal
d'activation. Les éditions durables sont préservées. Cette couche ne
réserve ni n'enregistre de codes, ne transmet aucun email et ne déclare
pas de fabrication matérielle.

## 9 décembre 2026 — biographie contributive

Le parcours « Faire vivre ce Livre » donne accès à
`tract/biographie.html` et à sa projection machine `biographie.json`.
La Factory lit les références publiques examinées dans
`projections/biography-references.json`. Les sources demeurent
les actes et registres d'origine ; cette liste ne constitue pas un
registre de contributions ou d'exemplaires. Le modèle fabriqué,
l'enregistrement d'une copie et sa vivification physique sont des
jalons distincts. Les indicateurs comptent les références recensées ;
les totaux réels restent non établis tant que les flux du service
contributif et du registrar John ne sont pas raccordés. Aucun
message privé, nom de détenteur ou jeton d'accès n'est importé.
L'assembleur vérifie les références Git et les empreintes des sept
fichiers du parcours. Les anciennes couches de cinq fichiers restent
lisibles pour permettre la migration sans écraser un espace non possédé.
