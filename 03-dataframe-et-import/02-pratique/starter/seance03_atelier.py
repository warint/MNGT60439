"""Séance 3 — Pratique : Tesla, Ford, GM — laquelle crée le plus de valeur, et que valent vos sources ?

Exécutez depuis la RACINE du dépôt (le dossier qui contient data/).
Dans VS Code, chaque bloc `# %%` est une cellule : Maj + Entrée.

Remplacez chaque `...` et chaque TODO. Après chaque étape, vérifiez la FORME du résultat.
Ne supprimez pas les `assert` : ils vous disent si l'étape a réussi.
Le dossier final est écrit dans sorties/dossier_auto/.
"""

# %% 0 · Préparation ---------------------------------------------------------------
import os
import sqlite3
from pathlib import Path

import pandas as pd
import requests

CACHE = Path("data/cache")
CACHE.mkdir(parents=True, exist_ok=True)
SORTIE = Path("sorties/dossier_auto")
SORTIE.mkdir(parents=True, exist_ok=True)

AUTO = ["TSLA", "F", "GM"]
PAYS = ["USA", "CHN", "DEU", "NOR", "CAN"]   # où Tesla vend le plus, et deux contrastes


# %% 1 · Importer le CSV « à la française » (10 min) --------------------------------
# data/entreprises_fr.csv vient d'un Excel en français. Trois options sont nécessaires.
# TODO : complétez l'appel.
entreprises = pd.read_csv("data/entreprises_fr.csv", ...)

assert entreprises.shape == (480, 12), f"Forme inattendue : {entreprises.shape} — vérifiez sep, decimal, encoding"
assert entreprises["chiffre_affaires"].dtype == "float64", "chiffre_affaires doit être numérique"

# TODO : affichez les types, le nombre de valeurs manquantes par colonne,
#        et le nombre d'entreprises par secteur pour 2023.
print(...)

# %% 2 · Mesurer et classer (15 min) -------------------------------------------------
df = entreprises.copy()
df["marge_nette"] = df["resultat_net"] / df["chiffre_affaires"]
# TODO : créez roa, roe et intensite_rd
df["roa"] = ...
df["roe"] = ...
df["intensite_rd"] = ...

a23 = df[df["annee"] == 2023]
# TODO : le top 5 selon le résultat net, la marge nette, le ROA et le ROE.
#        Affichez seulement entreprise, secteur et la mesure.
for mesure in ["resultat_net", "marge_nette", "roa", "roe"]:
    print(f"\n--- {mesure} ---")
    print(...)

# TODO : les trois constructeurs (AUTO) en 2023, avec les quatre mesures côte à côte.
print(...)

# %% 3 · Le dénominateur, les secteurs (10 min) -------------------------------------
# TODO : les entreprises dont les capitaux propres sont négatifs en 2023.
#        Que vaut leur ROE ? Que décidez-vous d'en faire ?
print(...)

# TODO : par secteur, pour 2023 : nombre d'entreprises, marge nette médiane, ROA médian.
par_secteur = (
    a23.groupby("secteur")
    .agg(
        n=("ticker", "count"),
        # ...
    )
)
print(par_secteur.round(3))

# %% 4 · Une URL : Our World in Data (10 min) ---------------------------------------
URL_CO2 = "https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv"
COLONNES = ["country", "year", "iso_code", "co2_per_capita", "share_global_co2"]

# Le cache : si la copie existe, on la relit ; sinon on télécharge et on l'enregistre.
fichier = CACHE / "owid_co2.parquet"
if fichier.exists():
    co2 = pd.read_parquet(fichier)
else:
    # TODO : lisez URL_CO2 avec pd.read_csv, en ne gardant que usecols=COLONNES
    co2 = ...
    co2.to_parquet(fichier)

# TODO : gardez les pays de PAYS, années 2015 et suivantes
co2_sel = ...

assert set(co2_sel["iso_code"]) == set(PAYS)

# %% 5 · Une API : Banque mondiale (15 min) -----------------------------------------
# Indicateur EG.ELC.RNEW.ZS : part de l'électricité produite à partir de renouvelables (%).
fichier = CACHE / "wb_renouv_5pays.parquet"
if fichier.exists():
    elec = pd.read_parquet(fichier)
else:
    url = "https://api.worldbank.org/v2/country/" + ";".join(PAYS) + "/indicator/EG.ELC.RNEW.ZS"
    # TODO : requests.get avec params format=json, date=2015:2023, per_page=500, timeout=30
    r = ...
    r.raise_for_status()
    # TODO : transformez r.json()[1] en DataFrame avec les colonnes iso3, annee, renouv_pct
    elec = ...
    elec.to_parquet(fichier)
print(elec.pivot(index="annee", columns="iso3", values="renouv_pct").round(1))
# QUESTION : quelle est la dernière année disponible ? Notez-la dans la fiche de provenance.

# %% 6 · Une base de données : SQL (10 min) ------------------------------------------
# TODO : sur data/strategie.db, pour le secteur Automobile depuis 2019 : entreprise, annee,
# rd, chiffre_affaires et l'intensité de R-D en % (rd * 100.0 / chiffre_affaires),
# triés par entreprise puis annee. Passez le secteur et l'année par params=.
requete = """
SELECT ...
"""
with sqlite3.connect("data/strategie.db") as con:
    rd = pd.read_sql(requete, con, params=("Automobile", 2019))
print(rd)
# QUESTION : pourquoi la R-D de General Motors est-elle manquante ? Est-ce un zéro ?

# %% 7 · Bonus, pour les équipes en avance -------------------------------------------
# A · yfinance : cours de clôture ajustés de TSLA, F, GM du 2020-01-01 au 2025-01-01,
#     puis le rendement par année civile.
# import yfinance as yf
# fichier = CACHE / "cours_auto.parquet"
# if fichier.exists():
#     prix = pd.read_parquet(fichier)
# else:
#     prix = yf.download(AUTO, start="2020-01-01", end="2025-01-01",
#                        auto_adjust=True, progress=False)["Close"]
#     prix.to_parquet(fichier)
# print(prix.resample("YE").last().pct_change().dropna().round(2))

# B · API SEC EDGAR : ventes annuelles de Ford (CIK 0000037996), comparées à entreprises.csv.
#     Votre identité vient de la variable d'environnement SEC_USER_AGENT (pré-séance).
# ua = os.environ["SEC_USER_AGENT"]

# C · WRDS (si votre compte est approuvé) : les mêmes chiffres dans Compustat.
#     Aucune donnée WRDS dans ce que vous remettez : seulement le code.
# import wrds
# db = wrds.Connection(wrds_username="votre_identifiant")
# funda = db.raw_sql("""
#     SELECT gvkey, tic, conm, fyear, datadate, sale, ni, at, ceq, xrd
#     FROM comp.funda
#     WHERE tic IN %(tickers)s AND fyear BETWEEN 2019 AND 2024
#       AND indfmt = 'INDL' AND datafmt = 'STD' AND popsrc = 'D' AND consol = 'C'
#     ORDER BY tic, fyear
# """, params={"tickers": tuple(AUTO)}, date_cols=["datadate"])
# db.close()

# %% 8 · Sauvegarder le dossier (5 min) ---------------------------------------------
auto = df[df["ticker"].isin(AUTO)]
for nom, table in {"auto": auto, "co2": co2_sel, "elec": elec, "rd": rd}.items():
    table.to_csv(SORTIE / f"{nom}.csv", index=False)
print(sorted(f.name for f in SORTIE.iterdir()))

# TODO : créez sorties/dossier_auto/PROVENANCE.md : une ligne par source avec
# producteur, mode d'accès, date d'accès, unité, licence, dernière année disponible.

# %% 9 · Vos deux minutes -------------------------------------------------------------
# TODO : le tableau (ou la sortie) que vous montrerez à la classe. Un seul écran.
# 1. Laquelle de Tesla, Ford ou GM crée le plus de valeur, selon quelle mesure ?
# 2. Une chose que vos sources externes ajoutent à la manchette, avec la source.
# 3. Une chose que vos données ne permettent pas d'affirmer.
