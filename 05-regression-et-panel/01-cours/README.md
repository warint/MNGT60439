# Séance 05 — Cours

> **[Ouvrir les diapositives](https://warint.github.io/MNGT60439/seance-05-cours.html)** · source :
> [`MNGT60439-S05-Cours.qmd`](MNGT60439-S05-Cours.qmd)

| Partie | Contenu |
|---|---|
| 1 | Deux manchettes, revues avec de l'incertitude ; les variables (`roa`, `marge`, `intensite_rd`, `log_actifs`) ; la galerie PyStatlas, notion par notion |
| 2 | Décrire et estimer : moyenne ou médiane, dispersion, statistiques par groupe ; erreur type, intervalle de confiance et ce que « 95 % » veut dire (cent sondages) ; bootstrap |
| 3 | Comparer : test de Welch (technologie contre autres secteurs) et son graphique d'estimation, test apparié (Tesla contre Ford) ; ce qu'une valeur p n'est pas |
| 4 | Retour sur la séance 4 : le modèle de marché est une régression (`smf.ols("MSFT ~ SPY")`) ; tester un rendement anormal cumulé |
| 5 | Relier et régresser : nuage, Pearson et Spearman ; régression simple, lire la sortie ; régression multiple |
| 6 | Corrélation n'est pas causalité : causalité inverse, variable confondante |
| 7 | Les données de panel : structure entreprise × année, MCO empilé et erreurs regroupées, variation inter et intra |
| 8 | Les effets fixes : transformation *within* et `C(ticker)`, effets fixes d'année, les deux ; graphique de coefficients ; lire un coefficient intra-entreprise ; Tesla |
| 9 | Ce que les effets fixes ne règlent pas ; effets aléatoires et test de Hausman (renvoi à la séance 11) ; vers la proposition |

Le code des diapositives est **exécuté** au rendu : chaque sortie affichée vient des données du
cours, et les chiffres cités dans le texte sont calculés, pas recopiés. Pour reproduire un exemple,
copiez le bloc dans un script exécuté depuis la racine du dépôt.

Rendu : `scripts/render.sh 05` (voir le [README principal](../../README.md)).

[← Retour à la séance 05](../README.md)
