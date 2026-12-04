"""Séance 6 — Construire le corpus : ce que les rapports 10-K disent du climat.

Pour chacune des 32 entreprises du cours, le script :

  1. interroge l'API de la SEC pour trouver le rapport annuel (10-K) déposé en 2024 ;
  2. télécharge le document principal (HTML) — une seule fois, puis le relit depuis le disque ;
  3. découpe le HTML en paragraphes ;
  4. garde les paragraphes qui parlent du climat (liste de mots-clés) ;
  5. en tire au plus 8 par entreprise, au hasard (graine fixée).

Exécutez depuis la racine du dépôt :

    python 06-scraping-et-textes/02-pratique/construire_corpus.py

Sorties (versionnées, pour que la séance se déroule sans réseau) :

    06-scraping-et-textes/02-pratique/donnees/rapports_10k.csv         une ligne par rapport
    06-scraping-et-textes/02-pratique/donnees/paragraphes_climat.csv   une ligne par paragraphe retenu

La SEC demande que chaque programme s'identifie (User-Agent) et ne dépasse pas 10 requêtes par
seconde : https://www.sec.gov/os/accessing-edgar-data. Renseignez la variable d'environnement
SEC_USER_AGENT (« Prénom Nom courriel@exemple.com ») avant d'exécuter.
"""

import json
import os
import re
import time
from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup

DONNEES = Path("06-scraping-et-textes/02-pratique/donnees")
CACHE = Path("data/cache/sec")            # les pages brutes : volumineuses, non versionnées
DONNEES.mkdir(parents=True, exist_ok=True)
CACHE.mkdir(parents=True, exist_ok=True)

ENTETES = {"User-Agent": os.environ.get("SEC_USER_AGENT", "HEC Montreal MNGT60439 course material")}
ANNEE_DEPOT = "2024"
PAR_ENTREPRISE = 8
GRAINE = 60439

# Le dictionnaire : un paragraphe « parle du climat » s'il contient l'un de ces motifs.
MOTS_CLIMAT = re.compile(
    r"climate change|climate-related|greenhouse gas|\bGHG\b|carbon|net[- ]zero|"
    r"renewable energy|decarboni[sz]|global warming|emissions? reduction",
    flags=re.IGNORECASE,
)


entreprises = (pd.read_csv("data/entreprises.csv")[["ticker", "entreprise", "cik", "secteur"]]
               .drop_duplicates().sort_values("ticker"))
rapports, retenus = [], []
for e in entreprises.itertuples():

    # 1. Trouver le 10-K déposé en ANNEE_DEPOT, avec l'API « submissions » de la SEC.
    #    Chaque réponse est gardée sur le disque : une page n'est jamais demandée deux fois.
    url = f"https://data.sec.gov/submissions/CIK{e.cik:010d}.json"
    fichier = CACHE / f"submissions_{e.cik}.json"
    if not fichier.exists():
        reponse = requests.get(url, headers=ENTETES, timeout=60)
        reponse.raise_for_status()
        fichier.write_text(reponse.text, encoding="utf-8")
        time.sleep(0.5)                   # un débit poli : deux requêtes par seconde au plus
    depots = json.loads(fichier.read_text(encoding="utf-8"))
    recents = pd.DataFrame(depots["filings"]["recent"])
    k = recents[(recents["form"] == "10-K") & recents["filingDate"].str.startswith(ANNEE_DEPOT)].iloc[0]
    numero = k["accessionNumber"].replace("-", "")
    info = {"date_depot": k["filingDate"],
            "fin_exercice": k["reportDate"],
            "url": f"https://www.sec.gov/Archives/edgar/data/{e.cik}/{numero}/{k['primaryDocument']}"}

    # 2. Télécharger le document principal, une seule fois.
    fichier = CACHE / f"10k_{e.ticker}_{ANNEE_DEPOT}.htm"
    if not fichier.exists():
        reponse = requests.get(info["url"], headers=ENTETES, timeout=60)
        reponse.raise_for_status()
        fichier.write_text(reponse.text, encoding="utf-8")
        time.sleep(0.5)
    html = fichier.read_text(encoding="utf-8")

    # 3. Les paragraphes : les blocs de texte sans bloc imbriqué, hors tableaux.
    soupe = BeautifulSoup(html, "lxml")
    for balise in soupe(["script", "style", "table", "ix:header"]):
        balise.decompose()
    textes = []
    for bloc in soupe.find_all(["p", "div"]):
        if bloc.find(["p", "div"]):       # un conteneur : ses enfants seront vus à leur tour
            continue
        texte = re.sub(r"\s+", " ", bloc.get_text(" ", strip=True))
        if 300 <= len(texte) <= 1500:     # ni un titre, ni une page entière
            textes.append(texte)
    tous = list(dict.fromkeys(textes))    # sans doublons, dans l'ordre du document

    # 4. Ceux qui parlent du climat ; 5. au plus PAR_ENTREPRISE, tirés au hasard.
    climat = [t for t in tous if MOTS_CLIMAT.search(t)]
    rapports.append({"ticker": e.ticker, "entreprise": e.entreprise, "secteur": e.secteur, **info,
                     "n_paragraphes": len(tous), "n_climat": len(climat)})
    tirage = pd.Series(climat, dtype="object")
    tirage = tirage.sample(min(PAR_ENTREPRISE, len(tirage)), random_state=GRAINE).sort_index()
    for rang, texte in tirage.items():
        retenus.append({"id": f"{e.ticker}-{rang:03d}", "ticker": e.ticker, "texte": texte})
    print(f"{e.ticker:5s} {len(tous):5d} paragraphes, dont {len(climat):3d} sur le climat")

pd.DataFrame(rapports).to_csv(DONNEES / "rapports_10k.csv", index=False)
pd.DataFrame(retenus).to_csv(DONNEES / "paragraphes_climat.csv", index=False)
print(f"\n{len(retenus)} paragraphes retenus → {DONNEES / 'paragraphes_climat.csv'}")
