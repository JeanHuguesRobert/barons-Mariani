# L’OCHJU — pilote fiscal et G4D

Recherche en cours, non adoptée comme position politique. [Paquet maître](https://github.com/JeanHuguesRobert/barons-Mariani/issues/180), [pilote](https://github.com/JeanHuguesRobert/barons-Mariani/issues/181), [méthode](../../annexes/sources-et-programme.md).

Le [registre YAML](d02.yaml) est une première extraction partielle, pas un inventaire exhaustif. Le [script](reproduce_d02.py) a été exécuté sur Fracta2 le 20 décembre 2026 avec Python 3 et xlrd 2.0.2. Pour reproduire dans un environnement Python isolé :

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install xlrd==2.0.2
curl -fL 'https://static.data.gouv.fr/resources/limpot-sur-le-revenu-par-collectivite-territoriale-ircom/20260526-131537/ircom-2025-revenus-2024.zip' -o ircom.zip
python reproduce_d02.py ircom.zip
```

Le script vérifie l’empreinte de l’archive, distingue les valeurs non communiquées et lit le total officiel des feuilles départementales et régionale. Les chiffres communaux publiés reproduisent les chiffres de L’OCHJU : 218 019 foyers et 418 738 128 EUR. Le total officiel régional est 218 066 foyers et 418 797 894 EUR. La première validation de notre propre agent était donc trop large. Les données non communiquées ne sont pas assimilées à zéro ni reconstruites individuellement. L’impôt net au sens IRCOM ne couvre pas tous les prélèvements sur les revenus (voir note de la feuille régionale).

Les 13 postes du tableau de L’OCHJU totalisent bien 809,15 M EUR, sans que cela valide leur agrégation économique. Les objections sur le dénominateur et les doubles comptes restent ouvertes. Les tests arithmétiques portant sur les postes publiés sont des calculs conditionnels, non une validation de leurs sources. Les cinq propositions G4D sont un premier échantillon à atomiser davantage. Revue indépendante non reçue. Aucune conclusion juridique ni adoption politique. Le document HTML tiers reste archivé localement; sa redistribution intégrale n’est pas présumée autorisée.

Le [rapport amical cumulatif](rapport-amical.md) est une projection des résultats et objections destinée aux auteurs, en préparation et non transmise.

La [matrice des treize flux](d02-flux.yaml) distingue inventaire livré et réconciliation encore ouverte. Les chevauchements sont des hypothèses à tester, pas des doubles comptes démontrés.

[Reproduction DVF 2024](dvf2024.yaml) : 7 511 mutations, 1 819 429 169,65 EUR de valeurs renseignées ; comparaison conditionnée au millésime et aux filtres. [Script](reproduce_dvf2024.py).

[Inventaire transversal](inventory.json) : disponibilité effectivement testée des dossiers et références des pièces liées (non encore contrôlées). Stratégie BFS, puis tri et actualité avant approfondissement.

[Cartographie thématique](themes.json) : douze problématiques couvrant les douze enquêtes accessibles, sources candidates et rattachements éditoriaux. Ce registre remplace l’objectif de tri exhaustif par dossier ; les vérifications sont déclenchées par l’utilité pour le Livre Vivant.
