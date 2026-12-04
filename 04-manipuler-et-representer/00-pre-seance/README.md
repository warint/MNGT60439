# Séance 04 — Préparation (pré-séance)

> **[Diapositives de la pré-séance](https://warint.github.io/MNGT60439/seance-04-pre-seance.html)** ·
> source : [`MNGT60439-S04-Pre-Seance.qmd`](MNGT60439-S04-Pre-Seance.qmd)

> Faites **les cinq étapes** avant le cours. Prévoyez environ 2 h 30 : la séance est dense.

| | Avant le cours | Durée | Sert, en classe, à |
|---|---|---|---|
| **1** | Lire Wickham (2014), Anscombe (1973), MacKinlay (1997) | 75 min | « Remodeler », « Représenter », « Modèle de marché » |
| **2** | Revoir cinq notions | 15 min | tout le cours |
| **3** | Mettre les cours boursiers en cache | 10 min | la partie 3 de la pratique |
| **4** | Parcourir la galerie PyStatlas ; produire un premier graphique | 25 min | la partie 4 de la pratique |
| **5** | Faire l'autovérification | 20 min | le cours |

---

## Étape 1 — Lectures

- **Wickham, H. (2014). *Tidy Data*.** *Journal of Statistical Software*, 59(10), 1–23.
  <https://doi.org/10.18637/jss.v059.i10> — sections 1 à 3. Les exemples sont en R : lisez pour
  l'**argument**.
- **Anscombe, F. J. (1973).** Graphs in Statistical Analysis. *The American Statistician*, 27(1),
  17–21. <https://doi.org/10.1080/00031305.1973.10478966>
- **MacKinlay, A. C. (1997).** Event Studies in Economics and Finance. *Journal of Economic
  Literature*, 35(1), 13–39 — sections 1 à 5. Passez sur les formules de variance.

Annotez : (1) les trois règles des données « rangées » ; (2) l'argument d'Anscombe en une
phrase ; (3) la fenêtre d'estimation, la fenêtre d'événement, et pourquoi elles ne se chevauchent
pas ; (4) la différence entre le modèle à rendement moyen constant et le modèle de marché.

## Étape 2 — Notions à revoir

- **Clé** : les colonnes qui identifient une ligne de façon unique — (`ticker`, `annee`) dans
  `data/entreprises.csv`.
- **Jointure** : associer deux tables par leur clé. Que se passe-t-il si une clé apparaît deux
  fois d'un côté ?
- **Format long / format large** : une ligne par entreprise × année, ou une colonne par année ?
- **Rendement** : $r_t = P_t / P_{t-1} - 1$ ; pourquoi n'existe-t-il pas pour le premier jour ?
- **Droite** $y = a + b\,x$ : que mesurent l'ordonnée à l'origine et la pente ?

## Étape 3 — Mettre les cours boursiers en cache

Depuis la racine du dépôt, `.venv` activé :

```python
from pathlib import Path
import pandas as pd
import yfinance as yf

Path("data/cache").mkdir(parents=True, exist_ok=True)
for t in ["SPY", "MSFT", "PFE", "JNJ", "XOM", "CVX", "AMZN", "INTC", "MRK"]:
    d = yf.download(t, start="2021-06-01", end="2023-12-31", progress=False, auto_adjust=True)
    d.columns = [c[0] if isinstance(c, tuple) else c for c in d.columns]
    d.to_parquet(f"data/cache/{t}.parquet")
    print(t, d.shape)
```

Chaque ligne doit afficher environ 650 jours de Bourse. `data/cache/` n'est pas versionné.
Sur macOS, `CERTIFICATE_VERIFY_FAILED` se règle comme à la séance 2.

## Étape 4 — La galerie PyStatlas, et un premier graphique

<https://warint.github.io/pystatlas/fr/> : ouvrez le
[nuage de pluie](https://warint.github.io/pystatlas/fr/distributions/raincloud/) et le
[nuage de points avec statistiques](https://warint.github.io/pystatlas/fr/correlation/scatter-with-stats/).
Pour chacun, notez la question à laquelle il répond, la ligne qui charge les données, la
statistique en sous-titre, et si le titre affirme un message ou décrit un sujet.

Puis, depuis la racine du dépôt :

```python
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

plt.rcParams.update({                      # le style de la galerie PyStatlas, réglé à la main
    "figure.figsize": (8, 5), "figure.dpi": 110, "figure.constrained_layout.use": True,
    "font.size": 11, "axes.titlesize": 13, "axes.titleweight": "semibold", "axes.titlelocation": "left",
    "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#C7C7CC",
    "axes.grid": True, "axes.grid.axis": "y", "axes.axisbelow": True, "grid.color": "#E5E5EA",
    "xtick.major.size": 0, "ytick.major.size": 0, "xtick.color": "#6E6E73", "ytick.color": "#6E6E73",
    "legend.frameon": False, "lines.linewidth": 2,
    "axes.prop_cycle": plt.cycler(color=["#007AFF", "#FF9500", "#34C759", "#FF3B30", "#AF52DE", "#8E8E93"]),
    "savefig.dpi": 200, "savefig.bbox": "tight",
})
Path("sorties").mkdir(exist_ok=True)
pays = pd.read_csv("data/pays.csv")
usa = pays[pays["iso3"] == "USA"]

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(usa["annee"], usa["pib_hab_usd"] / 1000)
ax.set_title("États-Unis : PIB par habitant")
ax.set_ylabel("milliers de $ US courants")
fig.savefig("sorties/usa_pib_hab.png")
plt.show()
```

**À faire :** ajoutez le Canada, avec une autre couleur et une étiquette au bout de chaque
ligne (`ax.text`), et un titre qui **affirme** quelque chose. Apportez le PNG.

## Étape 5 — Autovérification

Par écrit ; non remise, mais supposée faite.

1. `pd.to_numeric(["12", "n.d.", "3,5"], errors="coerce")` : que renvoie-t-il ? Pourquoi
   `"3,5"` pose-t-il problème ?
2. Une table de 480 lignes est jointe (`how="left"`) à une table où une clé apparaît deux fois.
   Combien de lignes peut-on obtenir ? Comment `validate="m:1"` vous protège-t-il ?
3. Pourquoi `df["chiffre_affaires"].pct_change()` sur tout le panel donne-t-il une croissance
   absurde pour la première année de chaque entreprise ?
4. Pourquoi Anscombe a-t-il construit quatre jeux de données identiques en statistiques résumées ?
5. Une barre peut-elle commencer à 50 ? Une ligne ? Pourquoi la réponse diffère-t-elle ?
6. Un titre a un bêta de 1,5. Le marché perd 2 % le jour d'une annonce et le titre perd 3 %.
   Quel est le rendement anormal « ajusté du marché » ? Et selon le modèle de marché (α = 0) ?
7. Pourquoi la fenêtre d'estimation doit-elle se terminer **avant** la fenêtre d'événement ?

## L'IA générative pour se préparer

- « Explique la différence entre `groupby().agg()` et `groupby().transform()` avec un exemple de
  six lignes. »
- « Voici le script PyStatlas du nuage de pluie. Explique-moi chaque bloc, ligne par ligne. »
- « Pose-moi cinq questions pour vérifier que je comprends la différence entre fenêtre
  d'estimation et fenêtre d'événement. »

> **Règle permanente du cours.** Chaque usage de l'IA dans un travail remis est déclaré : ce que
> vous avez demandé, ce que vous avez vérifié, et comment.

---

[← Retour à la séance 04](../README.md)
