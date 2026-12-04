"""Séance 4 — Atelier : mon entreprise face à son secteur, et que dit la Bourse de neuf
acquisitions, une fois le marché retiré ?

Copiez ce fichier dans sorties/ et travaillez dans votre copie. Dans VS Code, chaque bloc
« # %% » s'exécute avec Maj + Entrée. Le fichier se place lui-même à la racine du dépôt.

Remplacez chaque TODO. Le script doit tourner de haut en bas sans erreur avant d'être remis.
La partie 3 télécharge des cours boursiers (Internet requis la première fois) ; ils sont
ensuite gardés dans data/cache/ et le script fonctionne hors ligne.

La figure 1 s'adapte de la galerie PyStatlas : https://warint.github.io/pystatlas/fr/
"""

# %% 0. Les outils ---------------------------------------------------------------
import os
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
import yfinance as yf
from scipy import stats

# Se placer à la racine du dépôt, d'où que le fichier soit exécuté.
RACINE = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "data" / "entreprises.csv").exists())
os.chdir(RACINE)
Path("sorties").mkdir(exist_ok=True)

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
BLEU, ORANGE, VERT, ROUGE, GRIS = "#007AFF", "#FF9500", "#34C759", "#FF3B30", "#8E8E93"
GRIS_TEXTE = "#6E6E73"                                            # couleur des sous-titres

# TODO : choisissez votre entreprise parmi les 32 (son ticker, ex. "PFE", "KO", "TSLA")
MON_ENTREPRISE = "TODO"

entreprises = pd.read_csv("data/entreprises.csv")


# %% 1. Comparer à son secteur, la même année (15 min) ---------------------------
# Le rendement des actifs (ROA) : résultat net / actifs totaux
entreprises["roa"] = entreprises["resultat_net"] / entreprises["actifs_totaux"]

# TODO : roa_secteur = moyenne du ROA par (secteur, annee), sur CHAQUE ligne
#        indice : groupby([...])["roa"].transform("mean")

# TODO : ecart_secteur = roa - roa_secteur

# TODO : affichez annee, roa, roa_secteur, ecart_secteur pour MON_ENTREPRISE (2019-2024)

# TODO : refaites le calcul avec la MÉDIANE du secteur. Le diagnostic change-t-il ?
#        Répondez en commentaire, chiffres à l'appui.

# TODO : pour 2023, avec groupby("secteur").agg(...) et l'agrégation nommée :
#        n (nombre d'entreprises), roa_moyen, roa_median ; triez par roa_median décroissant.
#        Combien d'entreprises compte votre secteur ? Qu'est-ce que cela change ?


# %% 2. Nettoyer un fichier d'annonces de fusions-acquisitions (15 min) ----------
brut = pd.read_csv("04-manipuler-et-representer/02-pratique/donnees/annonces_fa.csv", sep=";")
print(brut)
print(brut.dtypes)

# TODO : renommez les colonnes : ticker, cible, date, valeur_gusd, secteur_cible

# TODO : nettoyez ticker (espaces, majuscules) avec .str

# TODO : convertissez date en vraie date : pd.to_datetime(..., format="%d/%m/%Y")

# TODO : convertissez valeur_gusd en nombre (virgule décimale ! puis errors="coerce")
#        et créez une colonne valeur_manquante (booléen) AVANT toute autre opération

# TODO : retirez les doublons ; affichez le nombre de lignes avant et après

# TODO : ajoutez entreprise et secteur de l'acquéreur avec un merge sur ticker
#        (how="left", validate="m:1", indicator=True). Vérifiez que le nombre de lignes
#        n'a pas changé. Appelez le résultat `fa`.


# %% 3. Le modèle de marché et les rendements anormaux (25 min) ------------------
ESTIMATION, EVENEMENT = (-130, -11), (-5, 5)     # fixées ICI, une fois pour toutes les annonces

# Les cours de clôture ajustés : téléchargés au premier passage, puis relus dans data/cache/
CACHE = Path("data/cache")
CACHE.mkdir(parents=True, exist_ok=True)
prix = {}
for ticker in ["SPY"] + sorted(fa["ticker"].unique()):
    fichier = CACHE / f"{ticker}.parquet"
    if not fichier.exists():
        d = yf.download(ticker, start="2021-06-01", end="2023-12-31", progress=False, auto_adjust=True)
        d.columns = [c[0] if isinstance(c, tuple) else c for c in d.columns]   # aplatir les colonnes
        d.to_parquet(fichier)
    prix[ticker] = pd.read_parquet(fichier)["Close"]
prix = pd.DataFrame(prix)

fenetres = []
for _, operation in fa.iterrows():               # une annonce par tour de boucle
    ticker = operation["ticker"]
    r = prix[[ticker, "SPY"]].pct_change().dropna()      # rendements journaliers
    # Une annonce peut tomber un dimanche : searchsorted prend le jour de Bourse suivant.
    i = r.index.searchsorted(operation["date"])

    # TODO 1 : est = les lignes de r de la fenêtre d'estimation
    #          (de la position i + ESTIMATION[0] à la position i + ESTIMATION[1], incluse)
    est = None

    # TODO 2 : beta, alpha = np.polyfit(rendements du marché, rendements du titre, 1)
    beta, alpha = None, None

    w = r.iloc[i + EVENEMENT[0] : i + EVENEMENT[1] + 1].copy()
    w["jour"] = range(EVENEMENT[0], EVENEMENT[1] + 1)
    # TODO 3 : colonne "anormal" = rendement du titre - (alpha + beta * rendement de SPY)

    # TODO 4 : colonne "rac" = somme cumulée de "anormal"

    w["rac_naif"] = (w[ticker] - w["SPY"]).cumsum()          # alpha = 0, beta = 1
    w["sigma"] = (est[ticker] - alpha - beta * est["SPY"]).std(ddof=2)
    fenetres.append(w.rename(columns={ticker: "titre"})
                    .assign(ticker=ticker, beta=beta, cible=operation["cible"]))

etudes = pd.concat(fenetres)                     # les neuf fenêtres, empilées

# TODO : `bilan` : une ligne par annonce (jour == 5) : beta, rac_naif, rac (en %),
#        et bruit_11j = sigma * np.sqrt(11) (en %) ; triez par rac

# TODO : pour quelles annonces rac_naif et rac divergent-ils le plus ? Pourquoi ?
#        Répondez en commentaire (regardez beta).


# %% 4a. Figure 1 — le modèle de marché d'UNE annonce ----------------------------
# Galerie : https://warint.github.io/pystatlas/fr/correlation/scatter-with-stats/

# DONNÉES — TODO : choisissez une annonce (ticker, date) de votre fichier nettoyé
MON_TICKER, MA_DATE = "MSFT", "2022-01-18"
r = prix[[MON_TICKER, "SPY"]].pct_change().dropna()
i = r.index.searchsorted(pd.Timestamp(MA_DATE))
est = r.iloc[i + ESTIMATION[0] : i + ESTIMATION[1] + 1]              # la fenêtre d'estimation
x, y = est["SPY"].to_numpy() * 100, est[MON_TICKER].to_numpy() * 100  # en %
n = len(x)

# STATISTIQUE — mêmes noms que dans le script de la galerie
res = stats.pearsonr(x, y)
ci = res.confidence_interval(0.95)
fit = sm.OLS(y, sm.add_constant(x)).fit()          # fit.params[0] = alpha, fit.params[1] = beta
grid = np.linspace(x.min(), x.max(), 200)
band = fit.get_prediction(sm.add_constant(grid)).conf_int(alpha=0.05)

# FIGURE — TODO : collez le bloc figure de la galerie (à partir de `fig = ...`), puis :
#   - vous pouvez retirer les histogrammes marginaux (un seul `fig, ax = plt.subplots()`)
#   - ajoutez la droite « un pour un » : ax.plot(grid, grid, color=GRIS, ls="--")
#   - un titre qui contient le bêta (fit.params[1]) ; axes en % ; sous-titre en français
#     (bêta, r et son IC, n, dates de la fenêtre) ; source : Yahoo Finance
fig.savefig("sorties/seance04_modele.png")
plt.show()


# %% 4b. Figure 2 — le RAC des neuf annonces --------------------------------------
# Pas de galerie ici : du matplotlib simple.
fig, ax = plt.subplots(figsize=(10, 5.5))
# TODO : une ligne par annonce (boucle sur etudes.groupby("cible")) : jour en x, rac * 100 en y
# TODO : une étiquette au bout de chaque ligne (ax.text(5.2, ..., cible)) — pas de légende
# TODO : ax.axvline(0), ax.axhline(0) ; titre-message ; axes avec unités ; sous-titre :
#        fenêtres d'estimation et d'événement ; source
fig.savefig("sorties/seance04_rac.png")
plt.show()


# %% 5. Ce que ce calcul ne permet pas de conclure (5 min) ------------------------
# TODO : en trois à cinq lignes de commentaire : pourquoi ces RAC ne prouvent-ils pas que
#        les acquisitions créent ou détruisent de la valeur ? Citez au moins deux limites
#        (voir « Les mises en garde » du cours), et ce qu'il faudrait pour conclure.


# %% 6. Deux minutes devant la classe ---------------------------------------------
# Un message, un appui (une figure, un chiffre qui sort du code), une limite.
