# Pilote contributif G4D / Kudocracy

État : expérience locale déterministe sur données illustratives, non dispositif participatif déployé. Problématique issue de la chronique [Quatre jours en ville, trois jours au village ?](../../magazine/2026-12-20-quatre-jours-en-ville.md). Méthode : [G4D canonique v0.1](https://github.com/JeanHuguesRobert/cogentia/blob/f450a6706038d81d40c0450f28146b7bda33bf47/research/grille_quatre_discours.md), validée humainement, qualification expérimentale distincte.

Réutilisation directe de `packages/brique-kudocracy/src/lib/proposal-lineage.js` dans Inseme au commit `499bdea8cd38fc098d31ea5f29dab1ce5b4daca0` (aucune copie du moteur). Exécution : `node projects/2038/research/contributive-pilot/reality-test.mjs /chemin/vers/inseme` depuis le dépôt barons-Mariani ; utiliser le checkout Inseme indiqué. Comparer la sortie JSON à `result.json`.

Le test crée une proposition, conserve une objection synthétique D4, bifurque sans écraser la source, crée une question locale corrélée à la problématique et à la version, calcule les distances conditionnelles et révise la proposition initiale en conservant ses parents. La sortie a été reproduite à l'octet près lors d'une seconde exécution. Le calcul 500/400/100 km est illustratif, déjà présent dans la chronique : aucune découverte empirique nouvelle n'est revendiquée.

Limites : le paquet Q1 est une fixture, pas une admission CPS réelle ; le graphe est en mémoire, sa sortie est archivée dans Git, mais aucune persistance applicative ni identité authentifiée n'est démontrée. Aucun participant extérieur, vote, appel fournisseur, envoi ni changement de données applicatives. Les contributions ne présupposent pas d'adhésion politique. D1–D4 sont des registres, non un ordre obligatoire.

Prochaine épreuve : une contribution volontaire réelle via les surfaces existantes (courriel ou GitHub), reçue et intégrée avec provenance, puis reprise par un autre participant sans contexte préalable. Examiner ensuite seulement le besoin d'une interface ou d'un registre applicatif. La décision collective et la votation restent hors de ce pilote.
