# Préparation automatique des Livres Vivants — 9 octobre 2026

## Sources historiques retrouvées (15 novembre 2026)

Le commit du 5 octobre 2026 conserve trois chroniques originelles,
dont deux étiquetées published-edition sans acte de gel vérifié :

- [Lancement de la présidentielle 2027](../magazine/historique/2026-10-02-n1-lancement-campagne-presidentielle.md) ;
- [Jalon P1–P18 et matrice EIM](../magazine/historique/2026-10-05-jalon-p1-p18-matrice-eim.md) ;
- [Lancement du mouvement Capable](../magazine/historique/2026-10-05-lancement-du-mouvement-capable.md).

Ces textes sont des sources historiques non relues, pas des éditions
gelées ni des preuves de publication de leurs anciennes URL. Ils entrent
dans la version en préparation pour préserver leur substance et permettre
la contradiction. Le registre actuel conserve la séparation entre
projections de travail et éditions formellement gelées.

## Dernière version consultable — 20 novembre 2026

La [candidate Capable n°1](2026-10-28-projection-candidate-n1.md) a été actualisée au 20 novembre. La Factory produit une [projection HTML consultable en ligne](https://jeanhuguesrobert.github.io/barons-Mariani/previews/en-preparation/capable.html), un [PDF](https://raw.githubusercontent.com/JeanHuguesRobert/barons-Mariani/main/previews/en-preparation/capable.pdf), un [EPUB](https://raw.githubusercontent.com/JeanHuguesRobert/barons-Mariani/main/previews/en-preparation/capable.epub) et leurs [empreintes vérifiables](../../../previews/en-preparation/capable-formats.json). Ils sont **en préparation — non gelés**, distincts des anciennes projections toujours accessibles sur le site. **Aucune édition Capable n'est gelée.**

Les formats dérivent du **même HTML**, lui-même assemblé depuis les sources identifiées dans le [manifeste](../../../previews/en-preparation/manifest.json). La conversion est implémentée par [l'adaptateur de formats](../../../scripts/build-living-books-working-formats.py), sans second compositeur doctrinal. La publication directe sur GitHub ne vaut pas déploiement de l'URL `/candidate.html` sur Fracta2.

Le numéro inclut désormais le [Pacte Républicain d'Effectivité](../doctrine/pacte-republicain-effectivite.md), la [chronique du 20 novembre](../magazine/2026-11-20-pacte-republicain-effectivite.md), le [point d'état de l'Histoire de la devise](../../../research/devise_republicaine/etat_chantier_2026-11-20.md) et la nouvelle [hypothèse de convergence volontaire des candidatures](../campaign/marche-du-soleil.md).

Depuis le 22 décembre 2026, ONA réconcilie les aperçus sur Fracta2 à partir de la révision publique de `main`. Depuis le 23 décembre, les notifications GitHub authentifiées déclenchent cette réconciliation ; un contrôle périodique demeure subsidiaire. Le résultat vérifié réveille la fabrication des ressources, puis la publication de Capable, sans retransmettre inutilement un résultat déjà traité. La première livraison GitHub et son acquittement ONA sont vérifiés (Operium #87). Le [programme commun](../../../scripts/ops/build-living-books-previews.py) vérifie les sources, les formats et les index déclarés. Seules les projections effectivement modifiées sont committées, après vérification de leur provenance ; les éditions gelées et le travail éditorial non publié restent hors de ce périmètre.

Le [workflow GitHub Actions](../../../.github/workflows/living-books-news-previews.yml) reste disponible sur demande pour le calcul distant et les tests indépendants. Il n'écrit plus dans le dépôt. Le reçu de fabrication contient la révision source et les empreintes des fichiers produits ; le manifeste décrit les sources éditoriales et leurs empreintes. Le résultat canonique est la projection vérifiée dans Git, distincte de l'activation du site HTTPS.

**Limite volontaire** : l'outil compose des paquets documentaires traçables depuis les plans éditoriaux existants. Il ne réécrit pas le corps du Livre et ne décide pas d'un gel.

**Promotion** : une personne autorisée vérifie les sources, la cohérence de chaque face (Livre, Magazine, Annexes, Site, Guide), les objections et les traces avant de demander la production d'une édition candidate complète puis son éventuel gel. Aucun workflow ici n'effectue cette promotion.

Voir :
- [Capable, état en préparation](2026-10-09-en-preparation.md)
- [Suicide Corse n°4](../../suicide-corse/editions/2026-10-09-n4-en-preparation.md)
- [1755 RC1](../../1755/editions/2026-10-09-rc1-en-preparation.md)
- [Observatoire](../../../research/autonomia/observatoire_processus_autonomie_corse.md)
