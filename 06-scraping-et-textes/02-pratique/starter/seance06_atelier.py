"""Séance 6 — Pratique : peut-on confier à une machine la lecture de ce que les entreprises
disent de l'environnement ?

Exécutez depuis la racine du dépôt (le dossier qui contient data/) :

    python 06-scraping-et-textes/02-pratique/starter/seance06_atelier.py

Dans VS Code, chaque ligne « # %% » ouvre une cellule : Maj + Entrée l'exécute.
Remplacez chaque « ... » marqué TODO. Le fichier doit s'exécuter de bout en bout.
Aucune clé d'API ni connexion n'est nécessaire : tout est dans 02-pratique/donnees/.
"""

# %% 0 · Importations et données
from pathlib import Path
from urllib.robotparser import RobotFileParser

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from bs4 import BeautifulSoup

EQUIPE = 1        # TODO : le numéro de votre équipe (il fixe le tirage de vos 30 phrases)

DONNEES = Path("06-scraping-et-textes/02-pratique/donnees")
PAGES = DONNEES / "pages"
Path("sorties").mkdir(exist_ok=True)

# %% 1 · Collecter — 20 min
# Cinq pages de la galerie PyStatlas, enregistrées telles que téléchargées.
# En ligne : https://warint.github.io/pystatlas/fr/{famille}/index.html
FAMILLES = ["distributions", "group-comparisons", "correlation",
            "regression-models", "inference-uncertainty"]

# TODO : le site autorise-t-il les robots ? Lisez PAGES / "pystatlas_robots.txt" avec
# RobotFileParser (méthodes .parse(lignes) puis .can_fetch(agent, url)) et affichez la réponse.
robots = RobotFileParser()
...
print("Autorisé :", ...)

lignes = []
for f in FAMILLES:
    html = (PAGES / f"pystatlas_{f}.htm").read_text(encoding="utf-8")
    soupe = BeautifulSoup(html, "lxml")
    # TODO : la famille est le texte du <h1> ; chaque graphique est un <a class="card">,
    # son titre un <h3>, son résumé un <p>, son adresse l'attribut href.
    famille = ...
    for v in soupe.select(...):
        lignes.append({"famille": famille, "titre": ..., "resume": ..., "url": ...})
galerie = pd.DataFrame(lignes)

# TODO : combien de graphiques par famille ? Et combien de résumés contiennent « intervalle » ?
print(...)
print(...)

# %% 2 · Coder à la main — 20 min
phrases = pd.read_csv(DONNEES / "allegations_env.csv")       # id, texte, expert

# Vos 30 phrases. NE REGARDEZ PAS la colonne « expert » avant d'avoir fini de coder.
echantillon = phrases.sample(30, random_state=EQUIPE)[["id", "texte"]]
fichier_codage = Path(f"sorties/s06_codage_equipe{EQUIPE:02d}.csv")
if not fichier_codage.exists():
    echantillon.assign(codeur1="", codeur2="", codeur3="").to_csv(fichier_codage, index=False)
    print(f"Ouvrez {fichier_codage} : chaque membre remplit SA colonne (1 = allégation, 0 = non),")
    print("sans regarder celles des autres. Enregistrez, puis relancez cette cellule.")

codage = pd.read_csv(fichier_codage).merge(phrases[["id", "expert"]], on="id")

# L'accord et le kappa de Cohen, pour deux codages a et b (des colonnes de 0 et de 1) :
#   po = accord observé : la part des phrases où a et b sont identiques
#   pe = accord attendu si les deux codaient au hasard, chacun avec sa propre part de « oui » :
#        pe = p_a * p_b + (1 - p_a) * (1 - p_b)
#   kappa = (po - pe) / (1 - pe)

# TODO : accord et kappa entre codeur1 et codeur2, codeur1 et codeur3, codeur2 et codeur3
for x, y in [("codeur1", "codeur2"), ("codeur1", "codeur3"), ("codeur2", "codeur3")]:
    a, b = codage[x], codage[y]
    po = ...
    pe = ...
    print(x, y, f"accord = {po:.2f}, kappa = {(po - pe) / (1 - pe):.2f}")

# TODO : le codage de l'équipe = la majorité des trois ; son accord et son kappa avec les experts
#        (mêmes trois lignes po, pe, kappa que dans la boucle)
codage["equipe"] = ...
print("Équipe contre experts :", ...)

# TODO : affichez les phrases où l'équipe et les experts diffèrent. Qui a raison ?
print(...)

# %% 3 · Comparer à la machine — 20 min
reponses = pd.read_csv(DONNEES / "classements_llm.csv")      # id, modele, consigne, allegation, extrait, raison, date
reponses["allegation"] = reponses["allegation"].astype(str).eq("True").astype(int)
tout = reponses.merge(phrases, on="id")

# TODO : pour chaque (modele, consigne) : n, taux d'accord et kappa avec les experts,
# part de « oui » du modèle. Un tableau, trié par kappa.
lignes = []
for (modele, consigne), g in tout.groupby(["modele", "consigne"]):
    # TODO : po, pe et kappa entre g["allegation"] et g["expert"]
    lignes.append({"modele": modele, "consigne": consigne, "n": len(g),
                   "accord": ..., "kappa": ..., "part_oui": ...})
bilan = pd.DataFrame(lignes).sort_values("kappa")
print(bilan)

# TODO : le tableau croisé (pd.crosstab) experts × modèle pour la meilleure combinaison.
# Combien de faux positifs (le modèle voit une allégation, les experts non) ? De faux négatifs ?
MODELE, CONSIGNE = ..., ...
meilleur = tout[(tout["modele"] == MODELE) & (tout["consigne"] == CONSIGNE)]
print(pd.crosstab(...))

# TODO : lisez dix désaccords. Rangez chacun : (a) le modèle se trompe, (b) le codage des
# experts se discute, (c) la phrase est ambiguë. Notez vos comptes en commentaire.
pd.set_option("display.max_colwidth", None)
print(...)

# TODO : l'extrait rendu par le modèle se trouve-t-il mot pour mot dans la phrase ?
# Part des extraits exacts, par (modele, consigne), parmi les réponses « oui ».
oui = tout[tout["allegation"] == 1].copy()
oui["extrait_exact"] = ...
print(...)

# Si vous avez un modèle à vous (facultatif) : dans 06-scraping-et-textes/02-pratique/classer_textes.py,
# ajoutez une consigne "v3" à CONSIGNES et, sous `if __name__ == "__main__":`, la ligne
#   classer_colonne(phrases, classer_local, consigne="v3", modele="qwen3:4b")
# puis lancez :  python 06-scraping-et-textes/02-pratique/classer_textes.py

# %% 4 · Utiliser — 15 min
# La question de stratégie : quelle part de ce que les entreprises disent de l'environnement
# est une allégation ? Selon les experts, selon chaque mesure automatique.
rng = np.random.default_rng(60)

mesures = {"Experts": phrases["expert"]}
for (m, c), g in tout.groupby(["modele", "consigne"]):
    mesures[f"{m} · {c}"] = g["allegation"]

# TODO : une figure — un point et son intervalle par mesure, une ligne verticale à la part des
# experts. Titre qui dit ce qu'il faut voir, axe en %, source sous le graphique.
fig, ax = plt.subplots(figsize=(8, 4))
for i, (nom, x) in enumerate(mesures.items()):
    x = np.asarray(x)
    # TODO : la part de 1 dans x, et son intervalle bootstrap à 95 % :
    #        rééchantillonnez x avec remise 2 000 fois (rng.choice(x, (2_000, len(x)))),
    #        moyenne de chaque tirage (.mean(axis=1)), puis np.percentile(..., [2.5, 97.5])
    p = ...
    bas, haut = ...
    ...
fig.savefig("sorties/s06_accord.png", dpi=200, bbox_inches="tight")

# %% 5 · Écrire — 15 min
# reponse.md, 200 mots :
#   1. Votre accord entre vous (kappa), et avec les experts.
#   2. La meilleure mesure automatique : son kappa, et ce qu'elle rate (faux positifs ou négatifs ?).
#   3. La part d'allégations qu'elle donne, contre celle des experts — avec la figure.
#   4. Ce que vous ne confieriez PAS à cette mesure, et ce qu'il faudrait pour le lui confier.
#   5. Une sortie de l'IA que vous avez vérifiée, et comment.
