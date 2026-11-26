# Séance 05 — Pratique

> **[Ouvrir les diapositives](https://warint.github.io/MNGT60439/seance-05-pratique.html)** · source :
> [`MNGT60439-S05-Pratique.qmd`](MNGT60439-S05-Pratique.qmd)

**Question :** *Les entreprises qui investissent en R-D sont-elles plus rentables ?*

En **équipes de trois**. Fichier de départ : [`starter/seance05_atelier.py`](starter/seance05_atelier.py),
à exécuter depuis la racine du dépôt. Il ne s'exécute pas tant que les `...` ne sont pas remplacés :
c'est voulu ; avancez cellule par cellule (`# %%`).

| Minutes | Étape |
|---|---|
| 00–10 | **Décrire** : fixer l'année *avant* de calculer ; ROA ; qui publie sa R-D ; la structure du panel |
| 10–25 | **Comparer** : forte contre faible R-D (médiane) ; écart en points, IC bootstrap, test de Welch ; [graphique d'estimation](https://warint.github.io/pystatlas/fr/group-comparisons/estimation-plot/) → `sorties/s05_comparer.png` (facultatif) |
| 25–40 | **Régresser** sur une coupe : nuage, `roa ~ intensite_rd`, puis `+ log_actifs` |
| 40–65 | **Le panel** : MCO empilé avec et sans erreurs regroupées ; effets fixes d'entreprise (`C(ticker)`), puis d'entreprise et d'année ; [graphique de coefficients](https://warint.github.io/pystatlas/fr/regression-models/coefficient-plot/) → `sorties/s05_coefficients.png` |
| 65–75 | **Casser** une hypothèse : retirer l'entreprise qui pèse le plus, *ou* décaler la R-D d'un an |
| 75–90 | **Présenter** : deux minutes par équipe, le graphique de coefficients à l'écran |

**La présentation de deux minutes** est celle de l'évaluation continue du cours : notée 3 (correct),
4 (très bon) ou 5 (excellent) ; les six meilleures notes de la session comptent (30 %). Modalités :
[`EVALUATION.md`](../../EVALUATION.md).

**Ce qui affaiblit une présentation :** « significatif » sans écart ni intervalle ; « pas
significatif, donc aucun effet » ; un panel traité comme des observations indépendantes ; un
coefficient à effets fixes lu comme une comparaison entre entreprises ; une causalité tirée d'une
corrélation ; une année choisie après avoir vu les résultats.

[← Retour à la séance 05](../README.md)
