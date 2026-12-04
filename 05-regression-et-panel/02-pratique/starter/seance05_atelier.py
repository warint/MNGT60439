"""Séance 5 — Pratique : les entreprises qui investissent en R-D sont-elles plus rentables ?

Exécutez depuis la racine du dépôt (le dossier qui contient data/) :

    python 05-regression-et-panel/02-pratique/starter/seance05_atelier.py

Dans VS Code, chaque ligne « # %% » ouvre une cellule : Maj + Entrée l'exécute.
Remplacez chaque « ... » marqué TODO. Le fichier doit s'exécuter de bout en bout.
En équipes de trois ; la séance se termine par une présentation de deux minutes.
"""

# %% 0 · Importations et données
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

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

entreprises = pd.read_csv("data/entreprises.csv")

# TODO : créez les variables
#   roa          = resultat_net / actifs_totaux
#   intensite_rd = rd / chiffre_affaires
#   log_actifs   = np.log(actifs_totaux)
entreprises["roa"] = ...
entreprises["intensite_rd"] = ...
entreprises["log_actifs"] = ...

# %% 1 · Décrire — 10 min
ANNEE = 2023  # TODO : fixez l'année AVANT de regarder les résultats, et justifiez-la en commentaire
coupe = entreprises[entreprises["annee"] == ANNEE].copy()

# TODO : moyenne, médiane et écart type du ROA
print(...)

# TODO : combien d'entreprises n'ont pas de R-D publiée cette année-là ? Lesquelles ?
print(...)

# Le panel : toutes les années, pour les entreprises-années qui publient leur R-D
panel = entreprises.dropna(subset=["intensite_rd", "roa"]).copy()
# TODO : combien de lignes ? d'entreprises ? toutes les entreprises ont-elles quinze années ?
print(...)

# %% 2 · Comparer — 15 min
donnees = coupe.dropna(subset=["intensite_rd", "roa"])   # une ligne par entreprise qui publie sa R-D

# TODO : deux groupes autour de la MÉDIANE de l'intensité de R-D ; ROA de chacun
groupe_fort = ...
groupe_faible = ...
test = stats.ttest_ind(groupe_fort, groupe_faible, equal_var=False)      # test de Welch
print(f"Écart de ROA : {groupe_fort.mean() - groupe_faible.mean():+.3f}, p = {test.pvalue:.3f}")

# TODO : intervalle de confiance à 95 % de l'écart, par bootstrap (5 000 tirages)
rng = np.random.default_rng(60)
ecarts = []
for _ in range(5_000):
    ...
print(f"IC bootstrap 95 % : [{np.percentile(ecarts, 2.5):.3f} ; {np.percentile(ecarts, 97.5):.3f}]")

# Facultatif (s'il reste du temps) : le graphique d'estimation de la galerie
#   https://warint.github.io/pystatlas/fr/group-comparisons/estimation-plot/
#   Le script de la galerie compare deux groupes appelés `low` et `high` : ce sont les vôtres.
low, high = 100 * groupe_faible, 100 * groupe_fort      # en points de ROA
# fig.savefig("sorties/s05_comparer.png")

# %% 3 · Régresser sur une coupe — 15 min
# TODO : le nuage de points AVANT les coefficients (intensite_rd en x, roa en y, tickers annotés)
...

# TODO : régression simple, puis multiple (on ajoute la taille)
m1 = ...        # roa ~ intensite_rd
m2 = ...        # roa ~ intensite_rd + log_actifs
print(m1.summary().tables[1])
print(m2.summary().tables[1])

# %% 4 · Le panel et les effets fixes — 25 min
g = {"groups": panel["ticker"]}      # les grappes : une par entreprise

# TODO : quatre modèles, le même coefficient à suivre
naif = ...        # roa ~ intensite_rd, erreurs types ordinaires
grappes = ...     # le même, avec .fit(cov_type="cluster", cov_kwds=g)
ef = ...          # + C(ticker)             : effets fixes d'entreprise, erreurs regroupées
ef_deux = ...     # + C(ticker) + C(annee)  : effets fixes d'entreprise et d'année, erreurs regroupées

modeles = {"MCO empilé, naïf": naif, "MCO empilé, grappes": grappes,
           "Effets fixes d'entreprise": ef, "Entreprise + année": ef_deux}
for nom, m in modeles.items():
    bas, haut = m.conf_int().loc["intensite_rd"]
    print(f"{nom:28s} {m.params['intensite_rd']:+.3f}  IC 95 % [{bas:+.3f} ; {haut:+.3f}]")

# TODO : vérifiez « à la main » la transformation within.
#   Centrez roa et intensite_rd sur la moyenne de chaque entreprise
#   (panel.groupby("ticker")[...].transform("mean")), puis régressez l'un sur l'autre sans
#   constante ("roa_intra ~ rd_intra - 1"). La pente doit être celle de `ef`.
...

# TODO : le graphique que vous présenterez — graphique de coefficients de la galerie
#   https://warint.github.io/pystatlas/fr/regression-models/coefficient-plot/
#   Une ligne par modèle : le coefficient de intensite_rd (point), son IC à 95 % (trait),
#   une ligne verticale à zéro. Le titre dit ce qu'il faut voir.
# fig.savefig("sorties/s05_coefficients.png")

# %% 5 · Casser une hypothèse — 10 min
# TODO : choisissez UNE de ces deux expériences sur `ef_deux` et notez ce qui change
#   (a) retirez l'entreprise qui pèse le plus dans la variation intra (laquelle ? pourquoi ?)
#       et réestimez — attention : les grappes se recalculent sur le sous-échantillon
#   (b) le délai : panel["rd_retard"] = panel.groupby("ticker")["intensite_rd"].shift(1),
#       puis roa ~ rd_retard + C(ticker) + C(annee) sur panel.dropna(subset=["rd_retard"])
...

# %% 6 · Présenter — deux minutes
# Sans diapositive autre que sorties/s05_coefficients.png :
#   - ENTRE entreprises : l'écart de ROA (en points), son intervalle
#   - DANS une entreprise : le coefficient à effets fixes, son intervalle, lu correctement
#   - ce que l'hypothèse cassée a fait à votre réponse
#   - ce que ce résultat NE vous autorise PAS à recommander à un dirigeant
#   - la règle permanente : une sortie de l'IA que vous avez vérifiée, et comment
