"""Le contenu des fiches aide-mémoire (voir build_cheatsheets.py).

SEANCES  : numéro -> dossier et titre court.
APPRIS   : séances Python (2 à 6) -> ce que la séance a enseigné, en Markdown, avec des blocs
           ```python écrits comme dans le cours. Les fiches sont cumulatives.
DONNEES  : séances sans code (1, 7 à 13) -> une section « Obtenir les données de la séance ».

Tous les blocs ```python s'exécutent depuis la racine du dépôt
(`python scripts/build_cheatsheets.py --verifier`), sauf ceux dont la première ligne contient
« non exécuté » (compte WRDS, clé d'API).
"""

SEANCES = {
    "01": {"dossier": "01-introduction-strategie", "court": "Introduction à la stratégie"},
    "02": {"dossier": "02-installer-la-plateforme", "court": "Installer la plateforme"},
    "03": {"dossier": "03-dataframe-et-import", "court": "Le DataFrame et l'importation des données"},
    "04": {"dossier": "04-manipuler-et-representer", "court": "Manipuler et représenter ; modèle de marché"},
    "05": {"dossier": "05-regression-et-panel", "court": "Statistiques, régression, panel et effets fixes"},
    "06": {"dossier": "06-scraping-et-textes", "court": "Web scraping et analyse de textes par LLM"},
    "07": {"dossier": "07-coaching-proposition", "court": "Coaching : la proposition"},
    "08": {"dossier": "08-cas-fusions-acquisitions", "court": "Fusions-acquisitions"},
    "09": {"dossier": "09-cas-alliances", "court": "Les alliances"},
    "10": {"dossier": "10-cas-groupes-strategiques", "court": "Groupes stratégiques"},
    "11": {"dossier": "11-cas-remuneration-dirigeants", "court": "Rémunération des dirigeants"},
    "12": {"dossier": "12-coaching-travail-individuel", "court": "Coaching : le travail individuel"},
    "13": {"dossier": "13-presentations-orales", "court": "Présentez votre travail en 200 secondes"},
}

# ---------------------------------------------------------------------------
# Séances Python : ce que chacune a enseigné.

APPRIS = {}

APPRIS["02"] = r'''
```python
# -- Python en vingt minutes ------------------------------------------------
ventes = 96_773                      # un nombre (les _ ne servent qu'à lire)
nom = "Tesla"                        # une chaîne de caractères
constructeurs = ["Tesla", "Ford", "General Motors"]       # une liste : constructeurs[0]
siege = {"Tesla": "Austin", "Ford": "Dearborn"}           # un dictionnaire : siege["Ford"]
print(f"{nom} : {ventes:,.0f} M$")   # une f-string met des valeurs dans du texte

def marge_nette(resultat, ventes):
    """Part de chaque dollar de ventes qui reste en profit."""
    return resultat / ventes

marge_nette(14_974, 96_773)          # 0.155 : la marge de Tesla en 2023

# -- Le premier DataFrame ---------------------------------------------------
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

Path("sorties").mkdir(exist_ok=True)                 # le dossier des figures
entreprises = pd.read_csv("data/entreprises.csv")    # chemin relatif à la racine du dépôt
entreprises.shape                                    # (480, 12)
entreprises.info()                                   # colonnes, types, valeurs manquantes

auto = entreprises[entreprises["secteur"] == "Automobile"].copy()   # filtrer ; .copy() avant d'ajouter
auto["marge"] = marge_nette(auto["resultat_net"], auto["chiffre_affaires"])   # une nouvelle colonne
auto[auto["annee"] == 2023].sort_values("marge", ascending=False)   # trier

# -- Le premier graphique ---------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 4))
for nom, groupe in auto.groupby("entreprise"):       # une ligne par entreprise
    ax.plot(groupe["annee"], groupe["marge"], label=nom)
ax.set_title("Marge nette des constructeurs, 2010-2024")
ax.set_ylabel("Résultat net / chiffre d'affaires")
ax.legend()
fig.savefig("sorties/seance02_marges.png", dpi=150, bbox_inches="tight")
```

Le piège macOS : si `pd.read_csv("https://...")` échoue avec `CERTIFICATE_VERIFY_FAILED`,
lancez `python 02-installer-la-plateforme/00-pre-seance/verifier_environnement.py` et suivez
son message.
'''

# ---------------------------------------------------------------------------
# Séances sans code : obtenir les données de la séance.

DONNEES = {}

DONNEES["01"] = r'''
## Obtenir les données de la séance : cinq forces et PESTEL

Un cadre fournit des questions ; chacune devient une mesure. Vous n'avez pas à comprendre
chaque ligne aujourd'hui : c'est ce que les séances 2 à 6 enseignent.

### Cinq forces : ce que disent les états financiers

```python
import pandas as pd

ent = pd.read_csv("data/entreprises.csv")            # SEC EDGAR, millions de $ US
a = ent[ent["annee"] == 2023].copy()
a["marge"] = a["resultat_net"] / a["chiffre_affaires"]

# Rivalité : des marges faibles et serrées signalent une concurrence vive
print(a.groupby("secteur")["marge"].agg(["median", "min", "max", "count"]).round(3))

# Nouveaux entrants : ce qu'il faut investir par dollar de ventes
a["intensite"] = (a["investissements"] + a["rd"]) / a["chiffre_affaires"]   # manquant si l'un manque
print(a.groupby("secteur")["intensite"].median().round(3))

# Concentration : part de chaque entreprise dans les ventes de son secteur
a["part"] = a["chiffre_affaires"] / a.groupby("secteur")["chiffre_affaires"].transform("sum")
print((a["part"] ** 2).groupby(a["secteur"]).sum().round(2))   # indice de Herfindahl
```

Attention : le fichier contient 32 géants, pas des industries entières. La « concentration »
calculée ici décrit l'échantillon, pas le marché.

### PESTEL : le macro-environnement, par la Banque mondiale

```python
pays = pd.read_csv("data/pays.csv")                  # 217 pays, 2000-2023
cols = ["pays", "pib_hab_usd", "croissance_pib", "commerce_pct_pib", "rd_pct_pib", "energie_renouv_pct"]
print(pays[(pays["annee"] == 2021) & pays["iso3"].isin(["CAN", "USA", "MEX"])][cols])

import wbgapi as wb                                  # tout autre indicateur, par son code
inflation = wb.data.DataFrame("FP.CPI.TOTL.ZG", ["CAN", "USA", "MEX"], time=range(2018, 2024))
print(inflation.round(1))                            # E de PESTEL : inflation, % annuel
```

Les codes d'indicateurs se cherchent sur <https://data.worldbank.org> ou avec
`wb.series.info(q="inflation")`. Les dimensions politique et légale se lisent surtout dans des
textes : c'est l'objet de la séance 6.
'''

DONNEES["07"] = r'''
## Obtenir les données de la séance : la preuve de faisabilité

La proposition convainc quand un script **importe déjà** une partie des données. Voici le
squelette à adapter : il se lit de haut en bas et répond aux trois questions de la table de
coaching — qu'ai-je, combien, et que manque-t-il ?

```python
from pathlib import Path
import pandas as pd

Path("sorties").mkdir(exist_ok=True)

# 1 - importer (remplacez par votre source : fichier, URL, API, WRDS, scraping)
donnees = pd.read_csv("data/entreprises.csv")

# 2 - l'unité d'observation et la couverture
print(donnees.shape)                                         # lignes, colonnes
print(donnees["entreprise"].nunique(), "entreprises,",
      donnees["annee"].min(), "à", donnees["annee"].max())
print(donnees.duplicated(["ticker", "annee"]).sum(), "doublons")   # une ligne par entreprise-année ?

# 3 - ce qui manque, variable par variable
print(donnees.isna().mean().sort_values(ascending=False).round(2).head())

# 4 - la variable de résultat et la variable d'intérêt existent-elles vraiment ?
donnees["marge"] = donnees["resultat_net"] / donnees["chiffre_affaires"]
donnees["intensite_rd"] = donnees["rd"] / donnees["chiffre_affaires"]
utilisables = donnees.dropna(subset=["marge", "intensite_rd"])
print(len(utilisables), "observations utilisables sur", len(donnees))

# 5 - garder une trace : ce tableau va dans l'analyse de faisabilité
utilisables.groupby("secteur").size().to_csv("sorties/proposition_couverture.csv")
```

Si l'accès passe par une clé ou un mot de passe (API, WRDS), lisez-le dans une variable
d'environnement — `os.environ["MA_CLE"]` — et ne l'écrivez jamais dans le fichier remis.
'''

DONNEES["08"] = r'''
## Obtenir les données de la séance : des opérations, et un rendement anormal pour chacune

La question du cas — acheter à l'étranger rapporte-t-il autant aux actionnaires de l'acquéreur
qu'acheter au pays ? — demande deux tables : les **opérations** (qui achète qui, quand, où est la
cible) et les **rendements** boursiers des acquéreurs. En séance, elles viennent de SDC/LSEG et
de CRSP, déjà téléchargées. L'exemple ci-dessous fait la même chose en petit, avec quatre
opérations du secteur des semi-conducteurs et Yahoo Finance.

### 1. La table des opérations

```python
import numpy as np
import pandas as pd
import yfinance as yf

# dates d'annonce tirées des communiqués : à vérifier dans SDC avant tout usage
operations = pd.DataFrame({
    "acquereur":   ["NVDA", "INTC", "AMD", "ADI"],
    "cible":       ["Mellanox", "Tower Semiconductor", "Xilinx", "Maxim Integrated"],
    "pays_cible":  ["Israël", "Israël", "États-Unis", "États-Unis"],
    "annonce":     pd.to_datetime(["2019-03-11", "2022-02-15", "2020-10-27", "2020-07-13"]),
})
operations["transfrontaliere"] = (operations["pays_cible"] != "États-Unis").astype(int)
```

### 2. Un rendement anormal cumulé par opération

C'est le modèle de marché de la séance 4, répété par une boucle sur les opérations. Les fenêtres
se fixent **avant** de regarder les résultats.

```python
ESTIMATION, EVENEMENT = (-130, -11), (-1, 1)             # en jours de Bourse
racs = []
for ticker, annonce in zip(operations["acquereur"], operations["annonce"]):
    prix = yf.download([ticker, "SPY"], start=annonce - pd.Timedelta(days=300),
                       end=annonce + pd.Timedelta(days=30),
                       auto_adjust=True, progress=False)["Close"]
    r = prix.pct_change().dropna()
    i = r.index.searchsorted(annonce)                    # le jour de l'annonce (ou le suivant)
    est = r.iloc[i + ESTIMATION[0]:i + ESTIMATION[1] + 1]
    beta, alpha = np.polyfit(est["SPY"], est[ticker], 1)
    w = r.iloc[i + EVENEMENT[0]:i + EVENEMENT[1] + 1]
    racs.append((w[ticker] - (alpha + beta * w["SPY"])).sum())   # le RAC de cette opération
operations["rac"] = racs
print(operations[["acquereur", "cible", "transfrontaliere", "rac"]].round(4))
```

### 3. Comparer, tester, régresser

```python
from scipy import stats
import statsmodels.formula.api as smf

print(operations.groupby("transfrontaliere")["rac"].agg(["mean", "count"]).round(4))
print(stats.ttest_1samp(operations["rac"], 0))           # le RAC moyen diffère-t-il de zéro ?

modele = smf.ols("rac ~ transfrontaliere", data=operations).fit()
print(modele.params.round(4))                            # l'écart lié à la frontière
```

**Quatre opérations ne prouvent rien** : c'est l'anecdote que la séance demande de dépasser.
Avec l'échantillon de la séance, la même régression reçoit des contrôles — taille relative, mode
de paiement, secteur — puis on prend le **prix payé** (la prime) comme variable dépendante, pour
voir si la pénalité liée à la frontière passe en partie par lui :

```python
# non exécuté ici : `echantillon` est la table de la séance (SDC/LSEG appariée à CRSP)
m1 = smf.ols("rac ~ transfrontaliere", data=echantillon).fit(cov_type="HC1")
m2 = smf.ols("rac ~ transfrontaliere + taille_relative + C(paiement) + C(secteur)",
             data=echantillon).fit(cov_type="HC1")
m3 = smf.ols("prime ~ transfrontaliere + taille_relative + C(paiement) + C(secteur)",
             data=echantillon).fit(cov_type="HC1")
m4 = smf.ols("rac ~ transfrontaliere + prime + taille_relative + C(paiement) + C(secteur)",
             data=echantillon).fit(cov_type="HC1")
```

### 4. Les vraies sources

SDC/LSEG et Orbis M&A sont des bases commerciales, consultées par la bibliothèque : on en
exporte un fichier Excel ou CSV, lu avec `pd.read_excel` ou `pd.read_csv`. CRSP s'interroge par
WRDS (séance 3) et conserve les titres retirés de la cote, que Yahoo Finance perd. L'appariement
des deux tables se fait par un identifiant commun (CUSIP, puis PERMNO) — jamais par le nom de
l'entreprise.

Un rendement anormal mesure la **perception des actionnaires** le jour de l'annonce, pas la
performance de l'opération.
'''

DONNEES["09"] = r'''
## Obtenir les données de la séance : des annonces d'alliances, et des commentaires

La séance a deux parties, donc deux sortes de données : une base d'**annonces d'alliances**
(ce que les entreprises font) et des **commentaires en ligne** (comment une alliance est perçue).

### Partie 1 — une base d'annonces : qui s'allie avec qui ?

SDC/LSEG (alliances et coentreprises) et les *Key Developments* de Capital IQ sont des bases
commerciales : on y filtre un secteur, on exporte un fichier, et le travail commence. En séance,
le fichier est fourni.

```python
# non exécuté ici : le nom du fichier et des colonnes dépend de l'export
import pandas as pd

alliances = pd.read_excel("donnees/alliances_batteries.xlsx", parse_dates=["date_annonce"])
print(alliances.shape)
print(alliances.isna().mean().round(2))                  # ce que la base ne renseigne pas
```

Une ligne est une annonce ; les questions de la séance sont des regroupements. L'exemple
suivant a la même forme, avec six lignes **inventées** pour montrer les gestes.

```python
import pandas as pd

alliances = pd.DataFrame({
    "annee":      [2019, 2021, 2021, 2022, 2023, 2023],
    "pays_a":     ["Canada", "Canada", "États-Unis", "Allemagne", "Canada", "Corée du Sud"],
    "pays_b":     ["Corée du Sud", "États-Unis", "Japon", "Suède", "Allemagne", "États-Unis"],
    "etape":      ["cellules", "extraction", "cellules", "cellules", "raffinage", "cathodes"],
    "forme":      ["coentreprise", "contrat", "coentreprise", "participation", "contrat", "coentreprise"],
})

print(alliances.groupby("annee").size())                          # à quel moment ?
print(pd.crosstab(alliances["etape"], alliances["forme"]))        # quelle étape, quelle forme ?
paires = alliances.apply(lambda l: " – ".join(sorted([l["pays_a"], l["pays_b"]])), axis=1)
print(paires.value_counts().head())                               # qui avec qui ?
```

Une base d'annonces enregistre ce qui est **annoncé**, pas ce qui est réalisé ni ce qui réussit,
et elle couvre mieux les grandes entreprises et certains pays.

### Partie 2 — des commentaires : dictionnaire, puis modèle de langage

Les commentaires sont fournis, extraits à l'avance. Les trois ci-dessous sont **inventés**.

```python
import pandas as pd

commentaires = pd.DataFrame({"id": [1, 2, 3], "texte": [
    "Une collaboration audacieuse, enfin du nouveau dans le luxe.",
    "Ils ont vendu leur héritage pour un logo, ce n'est plus exclusif.",
    "J'ai vu le sac en vitrine hier.",
]})

INNOVATION = ["audacieu", "nouveau", "créati", "frais", "innov"]
AUTHENTICITE = ["héritage", "vendu", "exclusi", "dilu", "authenti"]

# pour chaque commentaire : combien de racines du dictionnaire il contient
commentaires["innovation"] = [sum(mot in t.lower() for mot in INNOVATION) for t in commentaires["texte"]]
commentaires["authenticite"] = [sum(mot in t.lower() for mot in AUTHENTICITE) for t in commentaires["texte"]]
commentaires["dictionnaire"] = "ni l'un ni l'autre"
commentaires.loc[commentaires["innovation"] > commentaires["authenticite"], "dictionnaire"] = "innovation"
commentaires.loc[commentaires["authenticite"] > commentaires["innovation"], "dictionnaire"] = "perte d'authenticité"
print(commentaires[["texte", "dictionnaire"]])
```

Le modèle de langage classe les mêmes textes avec la fonction de la séance 6 ; on croise ensuite
les deux classements et on lit les désaccords un par un.

```python
# non exécuté ici : il faut un modèle local (Ollama) ou une clé d'API — voir la séance 6
ETIQUETTES = ["innovation", "perte d'authenticité", "ni l'un ni l'autre"]
SCHEMA = {"type": "object",                       # remplace le schéma de la séance 6
          "properties": {"raison": {"type": "string"},
                         "etiquette": {"type": "string", "enum": ETIQUETTES}},
          "required": ["raison", "etiquette"]}
CONSIGNE = (
    "Voici un commentaire sur la collaboration Louis Vuitton x Supreme : « {texte} ». "
    "Donne ta raison en une phrase, puis une seule étiquette : "
    "innovation, perte d'authenticité, ou ni l'un ni l'autre."
)
commentaires["llm"] = [classer(texte, CONSIGNE)["etiquette"] for texte in commentaires["texte"]]

print(pd.crosstab(commentaires["dictionnaire"], commentaires["llm"]))
desaccords = commentaires[commentaires["dictionnaire"] != commentaires["llm"]]
print(desaccords[["texte", "dictionnaire", "llm"]])
```

Aucune des deux mesures n'est « la vérité » : classez vous-même un échantillon à la main, et
comparez chacune à votre lecture (séance 6 : accord, kappa de Cohen).
'''

DONNEES["10"] = r'''
## Obtenir les données de la séance : les dimensions stratégiques

Un groupe stratégique réunit des entreprises qui se ressemblent sur quelques dimensions. Avant
toute analyse de grappes, il faut le tableau « une ligne par entreprise, une colonne par
dimension », et des colonnes comparables entre elles.

```python
import numpy as np
import pandas as pd

ent = pd.read_csv("data/entreprises.csv")
a = ent[ent["annee"] == 2023].copy()

# Les dimensions : taille, rentabilité, effort d'innovation, intensité en capital
a["taille"] = np.log(a["chiffre_affaires"])              # log : Walmart n'écrase plus les autres
a["marge"] = a["resultat_net"] / a["chiffre_affaires"]
a["intensite_rd"] = a["rd"] / a["chiffre_affaires"]
a["intensite_capital"] = a["investissements"] / a["chiffre_affaires"]

dims = ["taille", "marge", "intensite_rd", "intensite_capital"]
profil = a.set_index("entreprise")[dims].dropna()        # une valeur manquante n'est pas un zéro
print(len(profil), "entreprises sur", len(a), "ont les quatre dimensions")

# Standardiser : chaque dimension en écarts-types, pour qu'aucune ne domine la distance
z = (profil - profil.mean()) / profil.std()
print(z.round(2).head())
```

Regardez avant de regrouper : deux dimensions, un point par entreprise.

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(7, 4.5))
ax.scatter(profil["intensite_rd"], profil["marge"])
for nom, ligne in profil.iterrows():
    ax.annotate(nom, (ligne["intensite_rd"], ligne["marge"]), fontsize=7,
                xytext=(3, 3), textcoords="offset points")
ax.set_xlabel("R-D / chiffre d'affaires")
ax.set_ylabel("Marge nette")
ax.set_title("Qui ressemble à qui ? 2023")
fig.savefig("sorties/groupes_strategiques.png", dpi=150, bbox_inches="tight")
```

Les entreprises sans ligne « R-D » (distribution, restauration) disparaissent du tableau : le
choix des dimensions décide de qui peut appartenir à un groupe. Dites-le.
'''

DONNEES["11"] = r'''
## Obtenir les données de la séance : rémunération et R-D

La question — les incitatifs de long terme poussent-ils à la R-D ? — demande un panel
entreprise × année qui réunit la rémunération du dirigeant et la R-D de l'entreprise.

### La rémunération : ExecuComp, par WRDS

```python
# non exécuté ici : exige un compte WRDS (abonnement de HEC Montréal)
import wrds

db = wrds.Connection(wrds_username="votre_identifiant")   # comme à la séance 3
print(db.list_tables(library="comp_execucomp"))   # vérifiez les tables auxquelles vous avez accès
remu = db.raw_sql("""
    select gvkey, ticker, year, exec_fullname, salary, bonus, tdc1
    from comp_execucomp.anncomp
    where ceoann = 'CEO' and year between 2010 and 2024
""")
db.close()
remu["part_fixe"] = remu["salary"] / remu["tdc1"]    # le reste : primes, actions, options
```

`tdc1` est la rémunération totale (milliers de dollars). Les noms de bibliothèques et de
variables changent selon les abonnements : `db.describe_table("comp_execucomp", "anncomp")`
liste les colonnes réellement disponibles.

### La R-D : le panel du cours

```python
import pandas as pd

ent = pd.read_csv("data/entreprises.csv")
ent["intensite_rd"] = ent["rd"] / ent["chiffre_affaires"]
panel = ent.dropna(subset=["intensite_rd"])[["ticker", "annee", "entreprise", "intensite_rd"]]
print(panel.groupby("ticker")["annee"].agg(["min", "max", "count"]).head())   # panel équilibré ?
```

### Les réunir

```python
# non exécuté ici : suite de l'extraction WRDS
donnees = panel.merge(remu, left_on=["ticker", "annee"], right_on=["ticker", "year"],
                      how="inner", validate="one_to_one")
print(len(panel), "->", len(donnees))        # combien d'observations la jointure a-t-elle perdues ?
```

Avec ce panel, la régression à effets fixes d'entreprise et d'année de la séance 5 s'applique
telle quelle ; la séance discute ce qu'elle ne règle pas (endogénéité).
'''

DONNEES["12"] = r'''
## Obtenir les données de la séance : votre propre travail, reproduit

La donnée de cette séance, c'est votre script. Avant le coaching, vérifiez qu'il tourne de
bout en bout **dans un terminal neuf**, depuis la racine de votre dossier :

```bash
python travail_nom.py                                   # aucune erreur, du début à la fin
python -m pip freeze > requirements-travail.txt         # les versions exactes des paquets
```

Trois habitudes rendent un travail reproductible :

```python
from pathlib import Path
import pandas as pd

SORTIES = Path("sorties")                    # chemins relatifs : jamais C:\Users\moi\...
SORTIES.mkdir(exist_ok=True)

donnees = pd.read_csv("data/entreprises.csv")

# 1 - compter à chaque étape : le document dit combien d'observations, et pourquoi
n0 = len(donnees)
donnees = donnees.dropna(subset=["rd"])
print(f"{n0} -> {len(donnees)} observations après retrait des R-D manquantes")

# 2 - échouer tôt si une hypothèse est fausse
assert not donnees.duplicated(["ticker", "annee"]).any(), "doublons entreprise-année"

# 3 - chaque tableau et chaque figure du document sort du code
tableau = donnees.groupby("secteur")["rd"].agg(["count", "median"]).round(0)
tableau.to_csv(SORTIES / "tableau1.csv")
print(tableau)
```

Un chiffre du document de travail qui ne sort pas du code ne compte pas.
'''

DONNEES["13"] = r'''
## Obtenir les données de la séance : le chiffre que vous direz

Deux cents secondes, sans diapositives : un résultat, dit avec son incertitude. Faites-le
sortir du code, puis écrivez la phrase.

```python
import pandas as pd
from scipy import stats

ent = pd.read_csv("data/entreprises.csv")
a = ent[ent["annee"] == 2023].copy()
a["marge"] = a["resultat_net"] / a["chiffre_affaires"]

x = a["marge"].dropna()
moyenne = x.mean()
bas, haut = stats.t.interval(0.95, len(x) - 1, loc=moyenne, scale=stats.sem(x))
print(f"Marge nette moyenne en 2023 : {moyenne:.1%} [{bas:.1%} ; {haut:.1%}], n = {len(x)}")
```

À l'oral, cela devient : « en 2023, ces entreprises gardent en moyenne tant de cents par
dollar de ventes, entre tant et tant ». Vérifiez la longueur de votre texte : 200 secondes,
c'est environ 450 mots.

```python
texte = """Collez ici le texte de votre présentation."""
mots = len(texte.split())
print(f"{mots} mots, soit environ {mots / 135:.1f} minutes à voix haute")   # ~135 mots/minute
```
'''

APPRIS["05"] = r'''
```python
# -- Décrire et comparer ----------------------------------------------------
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

entreprises = pd.read_csv("data/entreprises.csv")
entreprises["roa"] = entreprises["resultat_net"] / entreprises["actifs_totaux"]
entreprises["intensite_rd"] = entreprises["rd"] / entreprises["chiffre_affaires"]
entreprises["log_actifs"] = np.log(entreprises["actifs_totaux"])

coupe = entreprises[entreprises["annee"] == 2023].dropna(subset=["intensite_rd", "roa"])
x = coupe["roa"]
stats.t.interval(0.95, df=len(x) - 1, loc=x.mean(), scale=stats.sem(x))   # IC à 95 % d'une moyenne

fort = coupe.loc[coupe["intensite_rd"] > coupe["intensite_rd"].median(), "roa"]
faible = coupe.loc[coupe["intensite_rd"] <= coupe["intensite_rd"].median(), "roa"]
test = stats.ttest_ind(fort, faible, equal_var=False)       # test de Welch : deux groupes
print(f"écart = {fort.mean() - faible.mean():+.3f}, p = {test.pvalue:.3f}")   # l'écart d'abord, p ensuite

stats.pearsonr(coupe["intensite_rd"], coupe["roa"])         # corrélation linéaire
stats.spearmanr(coupe["intensite_rd"], coupe["roa"])        # corrélation de rangs : résiste aux extrêmes

# -- Régresser sur une coupe ------------------------------------------------
m1 = smf.ols("roa ~ intensite_rd", data=coupe).fit()                 # régression simple
m2 = smf.ols("roa ~ intensite_rd + log_actifs", data=coupe).fit()    # multiple : à taille égale
print(m2.summary().tables[1])                                        # coefficients, erreurs types, IC
m2.params["intensite_rd"], m2.conf_int().loc["intensite_rd"]         # un coefficient et son intervalle

# -- Le panel : entreprise x année ------------------------------------------
panel = entreprises.dropna(subset=["intensite_rd", "roa"]).copy()
g = {"groups": panel["ticker"]}                                      # une grappe par entreprise

naif = smf.ols("roa ~ intensite_rd", data=panel).fit()               # MCO empilé : erreurs types trop petites
grappes = smf.ols("roa ~ intensite_rd", data=panel).fit(cov_type="cluster", cov_kwds=g)
ef = smf.ols("roa ~ intensite_rd + C(ticker)", data=panel).fit(cov_type="cluster", cov_kwds=g)
ef_deux = smf.ols("roa ~ intensite_rd + C(ticker) + C(annee)", data=panel).fit(
    cov_type="cluster", cov_kwds=g)                                  # effets fixes d'entreprise ET d'année

for nom, m in {"empilé": naif, "grappes": grappes, "EF entreprise": ef, "EF deux": ef_deux}.items():
    bas, haut = m.conf_int().loc["intensite_rd"]
    print(f"{nom:14s} {m.params['intensite_rd']:+.3f}  [{bas:+.3f} ; {haut:+.3f}]")

# -- Les effets fixes « à la main » : la transformation within ---------------
moy = panel.groupby("ticker")[["roa", "intensite_rd"]].transform("mean")   # la moyenne de CHAQUE entreprise
panel["roa_intra"] = panel["roa"] - moy["roa"]
panel["rd_intra"] = panel["intensite_rd"] - moy["intensite_rd"]
smf.ols("roa_intra ~ rd_intra - 1", data=panel).fit().params         # la même pente que `ef`

# -- Un délai, dans chaque entreprise ---------------------------------------
panel["rd_retard"] = panel.groupby("ticker")["intensite_rd"].shift(1)   # la R-D de l'année précédente
```

Lire un coefficient à effets fixes : « quand **une même entreprise** augmente son intensité de
R-D d'un point, son ROA varie de… » — jamais « les entreprises qui font plus de R-D… ». Les
effets fixes ne règlent ni les variables omises qui changent dans le temps, ni la causalité
inverse.
'''

APPRIS["03"] = r'''
```python
# -- Le DataFrame : sélectionner, filtrer, créer, résumer -------------------
import pandas as pd

df = pd.read_csv("data/entreprises.csv")
df[["entreprise", "annee", "chiffre_affaires"]]                # des colonnes : double crochet
a23 = df[df["annee"] == 2023].copy()                           # des lignes : une condition
df[(df["secteur"] == "Automobile") & (df["annee"] >= 2020)]    # deux conditions : & | et des parenthèses
df[df["ticker"].isin(["TSLA", "F", "GM"])]                     # appartenir à une liste
df.loc[df["annee"] == 2023, ["entreprise", "resultat_net"]]    # lignes ET colonnes, par nom

a23["marge_nette"] = a23["resultat_net"] / a23["chiffre_affaires"]   # nouvelles variables
a23["roa"] = a23["resultat_net"] / a23["actifs_totaux"]
a23["roe"] = a23["resultat_net"] / a23["capitaux_propres"]     # capitaux propres négatifs : ROE illisible
a23.nlargest(5, "roa")[["entreprise", "secteur", "roa"]]       # le top 5
a23.isna().sum()                                               # valeurs manquantes par colonne

par_secteur = a23.groupby("secteur").agg(                      # résumer par groupe
    n=("ticker", "count"),
    marge_mediane=("marge_nette", "median"),
    roa_median=("roa", "median"))

# -- Importer : fichiers ----------------------------------------------------
fr = pd.read_csv("data/entreprises_fr.csv", sep=";", decimal=",", encoding="cp1252")   # Excel français

# -- Importer : une URL, avec un cache --------------------------------------
from pathlib import Path

CACHE = Path("data/cache")
CACHE.mkdir(parents=True, exist_ok=True)

URL_CO2 = "https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv"
fichier = CACHE / "owid_co2.parquet"
if fichier.exists():                                           # la copie existe : on la relit
    co2 = pd.read_parquet(fichier)
else:                                                          # sinon : télécharger, garder une copie
    co2 = pd.read_csv(URL_CO2, usecols=["country", "year", "iso_code",
                                        "co2_per_capita", "share_global_co2"])
    co2.to_parquet(fichier)

# -- Interroger une API : requests ------------------------------------------
import requests

PAYS = ["USA", "CHN", "DEU", "NOR", "CAN"]
url = "https://api.worldbank.org/v2/country/" + ";".join(PAYS) + "/indicator/EG.ELC.RNEW.ZS"
r = requests.get(url, params={"format": "json", "date": "2015:2023", "per_page": 500}, timeout=30)
r.raise_for_status()                                           # une erreur HTTP arrête le script
meta, lignes = r.json()                                        # regardez le JSON avant de le ranger
elec = pd.json_normalize(lignes)[["countryiso3code", "date", "value"]]
elec.columns = ["iso3", "annee", "renouv_pct"]
# Une clé d'API se lit dans l'environnement, jamais dans le script : os.environ["MA_CLE"]

# -- Une base de données : SQL ----------------------------------------------
import sqlite3

requete = """
SELECT entreprise, annee, rd, chiffre_affaires, rd * 100.0 / chiffre_affaires AS intensite_rd
FROM entreprises
WHERE secteur = ? AND annee >= ?
ORDER BY entreprise, annee
"""
with sqlite3.connect("data/strategie.db") as con:
    rd = pd.read_sql(requete, con, params=("Automobile", 2019))    # les valeurs passent par params=
```

**WRDS** (Compustat, CRSP…) : compte personnel par l'abonnement de HEC Montréal ; le paquet
s'installe à part, après `requirements.txt`, avec `python -m pip install --no-deps wrds`.

```python
# non exécuté ici : exige un compte WRDS
import wrds

db = wrds.Connection(wrds_username="votre_identifiant")   # demande le mot de passe
db.create_pgpass_file()                                   # une fois : plus de mot de passe ensuite
db.list_libraries()                                       # les bases auxquelles HEC est abonnée
db.list_tables(library="comp")
db.describe_table(library="comp", table="funda")

funda = db.raw_sql("""
    SELECT gvkey, tic, conm, fyear, datadate, sale, ni, at, ceq, xrd
    FROM comp.funda
    WHERE tic IN %(tickers)s AND fyear BETWEEN 2010 AND 2024
      AND indfmt = 'INDL' AND datafmt = 'STD' AND popsrc = 'D' AND consol = 'C'
    ORDER BY tic, fyear
""", params={"tickers": ("TSLA", "F", "GM")}, date_cols=["datadate"])
db.close()
```

Les données WRDS sont sous licence : on remet le **code**, jamais l'extrait. Pour chaque source,
notez producteur, mode d'accès, date d'accès, unité, licence et dernière année disponible.
'''

APPRIS["04"] = r'''
```python
# -- Nettoyer ---------------------------------------------------------------
import numpy as np
import pandas as pd

brut = pd.read_csv("04-manipuler-et-representer/02-pratique/donnees/annonces_fa.csv", sep=";")
fa = brut.rename(columns={"Acquéreur": "ticker", "Cible": "cible", "Date annonce": "date",
                          "Valeur (G$)": "valeur_gusd", "Secteur cible": "secteur_cible"})
fa["ticker"] = fa["ticker"].str.strip().str.upper()                  # le texte : espaces, casse
fa["date"] = pd.to_datetime(fa["date"], format="%d/%m/%Y")           # une vraie date
fa["valeur_gusd"] = pd.to_numeric(fa["valeur_gusd"].astype(str).str.replace(",", "."),
                                  errors="coerce")                   # "n.d." devient NaN, pas une erreur
fa["valeur_manquante"] = fa["valeur_gusd"].isna()                    # garder la trace AVANT de traiter
fa = fa.drop_duplicates()                                            # comptez avant et après

# -- Joindre, empiler, remodeler --------------------------------------------
entreprises = pd.read_csv("data/entreprises.csv")
noms = entreprises[["ticker", "entreprise", "secteur"]].drop_duplicates()
fa = fa.merge(noms, on="ticker", how="left", validate="m:1", indicator=True)
fa["_merge"].value_counts()                  # combien de lignes ont trouvé leur correspondance ?
# pd.concat([df1, df2])                      # empiler des tableaux de mêmes colonnes

pays = pd.read_csv("data/pays.csv")
large = (pays[pays["iso3"].isin(["CAN", "USA", "MEX"])]
         .pivot(index="pays", columns="annee", values="pib_hab_usd"))          # long -> large
long = large.reset_index().melt(id_vars="pays", var_name="annee", value_name="pib_hab_usd")

# -- Agréger, et comparer à son groupe --------------------------------------
entreprises["roa"] = entreprises["resultat_net"] / entreprises["actifs_totaux"]
entreprises["roa_secteur"] = entreprises.groupby(["secteur", "annee"])["roa"].transform("mean")
entreprises["ecart_secteur"] = entreprises["roa"] - entreprises["roa_secteur"]   # sur CHAQUE ligne
entreprises["croissance"] = entreprises.groupby("ticker")["chiffre_affaires"].pct_change()   # par entité

# -- Le modèle de marché et les rendements anormaux --------------------------
from pathlib import Path
import yfinance as yf

prix = {}
for ticker in ["MSFT", "SPY"]:                        # cours de clôture ajustés, gardés dans data/cache/
    fichier = Path("data/cache") / f"{ticker}.parquet"
    if not fichier.exists():
        fichier.parent.mkdir(parents=True, exist_ok=True)
        d = yf.download(ticker, start="2021-06-01", end="2023-12-31", progress=False, auto_adjust=True)
        d.columns = [c[0] if isinstance(c, tuple) else c for c in d.columns]
        d.to_parquet(fichier)
    prix[ticker] = pd.read_parquet(fichier)["Close"]
prix = pd.DataFrame(prix)

ESTIMATION, EVENEMENT = (-130, -11), (-5, 5)          # fixées AVANT de regarder les résultats

r = prix.pct_change().dropna()                                       # rendements journaliers
i = r.index.searchsorted(pd.Timestamp("2022-01-18"))                 # Microsoft annonce Activision

est = r.iloc[i + ESTIMATION[0] : i + ESTIMATION[1] + 1]              # 120 jours, loin de l'annonce
beta, alpha = np.polyfit(est["SPY"], est["MSFT"], 1)                 # R_titre = alpha + beta R_marché

w = r.iloc[i + EVENEMENT[0] : i + EVENEMENT[1] + 1].copy()
w["anormal"] = w["MSFT"] - (alpha + beta * w["SPY"])                 # rendement anormal
w["rac"] = w["anormal"].cumsum()                                     # rendement anormal cumulé
w["rac_naif"] = (w["MSFT"] - w["SPY"]).cumsum()                      # comme si alpha = 0 et beta = 1
sigma = (est["MSFT"] - alpha - beta * est["SPY"]).std(ddof=2)
print(f"bêta = {beta:.2f} ; RAC = {w['rac'].iloc[-1]:.1%} ; bruit sur 11 jours = {sigma * np.sqrt(11):.1%}")

# -- Représenter : adapter un graphique de la galerie PyStatlas --------------
import matplotlib.pyplot as plt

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
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(range(EVENEMENT[0], EVENEMENT[1] + 1), w["rac"] * 100)
ax.axvline(0, color="#8E8E93", ls="--"); ax.axhline(0, color="#8E8E93", lw=0.8)
ax.set_title("Microsoft après l'annonce Activision : le marché retiré")   # un titre-message
ax.set_xlabel("Jours de Bourse autour de l'annonce"); ax.set_ylabel("RAC (%)")
fig.savefig("sorties/seance04_rac.png")
```

La méthode de la galerie (<https://warint.github.io/pystatlas/fr/>) : trouver le graphique qui
répond à la question, copier son script, remplacer les données, réécrire les textes. Un RAC
plus petit que le bruit de la fenêtre ne dit rien ; le test vient à la séance 5.
'''

APPRIS["06"] = r'''
L'API d'abord, le scraping ensuite : si le site offre une API ou un fichier, utilisez-les.

```python
# non exécuté ici : la collecte en ligne, dans les règles
import time
from pathlib import Path
from urllib.robotparser import RobotFileParser
import requests

ENTETES = {"User-Agent": "MNGT60439 (cours HEC Montréal) votre.courriel@hec.ca"}   # dites qui vous êtes
BASE = "https://warint.github.io/pystatlas/"

robots = RobotFileParser(BASE + "robots.txt")
robots.read()                                                  # ce que le site autorise aux robots
PAGES = Path("data/cache/pages")
PAGES.mkdir(parents=True, exist_ok=True)

for famille in ["distributions", "correlation"]:
    url = f"{BASE}fr/{famille}/index.html"
    fichier = PAGES / f"{famille}.htm"
    if fichier.exists() or not robots.can_fetch(ENTETES["User-Agent"], url):
        continue                                               # déjà en cache, ou interdit
    r = requests.get(url, headers=ENTETES, timeout=30)
    r.raise_for_status()
    fichier.write_text(r.text, encoding="utf-8")               # on garde la page telle que reçue
    time.sleep(1)                                              # un débit raisonnable
```

```python
# -- Du HTML au DataFrame : BeautifulSoup -----------------------------------
from pathlib import Path
import pandas as pd
from bs4 import BeautifulSoup

DONNEES = Path("06-scraping-et-textes/02-pratique/donnees")
html = (DONNEES / "pages" / "pystatlas_distributions.htm").read_text(encoding="utf-8")
soupe = BeautifulSoup(html, "lxml")
famille = soupe.select_one("h1").get_text(strip=True)          # un sélecteur CSS, un élément
lignes = [{"famille": famille,
           "titre": v.select_one("h3").get_text(strip=True),
           "resume": v.select_one("p").get_text(strip=True),
           "url": v["href"]}                                   # un attribut
          for v in soupe.select("a.card")]                     # tous les <a class="card">
galerie = pd.DataFrame(lignes)
galerie["resume"].str.contains("intervalle").sum()             # le texte est une colonne comme une autre
# pd.read_html(html) lit directement les <table> d'une page

# -- Mesurer par le texte : valider avant d'utiliser -------------------------
phrases = pd.read_csv(DONNEES / "allegations_env.csv")         # id, texte, expert (codage humain)
reponses = pd.read_csv(DONNEES / "classements_llm.csv")        # le cache : une ligne par réponse du modèle
reponses["allegation"] = reponses["allegation"].astype(str).eq("True").astype(int)
tout = reponses.merge(phrases, on="id")

lignes = []
for (modele, consigne), g in tout.groupby(["modele", "consigne"]):
    po = (g["allegation"] == g["expert"]).mean()               # accord observé
    pa, pb = g["allegation"].mean(), g["expert"].mean()
    pe = pa * pb + (1 - pa) * (1 - pb)                         # accord du hasard
    lignes.append({"modele": modele, "consigne": consigne, "n": len(g), "accord": po,
                   "kappa": (po - pe) / (1 - pe), "part_oui": pa})   # kappa de Cohen
bilan = pd.DataFrame(lignes)
print(bilan.round(2).sort_values("kappa"))                     # 75 % d'accord peut cacher un kappa nul

m = tout[(tout["modele"] == "apertus-8b") & (tout["consigne"] == "v2")]
pd.crosstab(m["expert"], m["allegation"])                      # faux positifs et faux négatifs
oui = tout[tout["allegation"] == 1]
exact = [str(e) in t for e, t in zip(oui["extrait"], oui["texte"])]   # l'extrait cité existe-t-il ?
```

Tout le code LLM tient dans une fonction `classer(texte, consigne, modele) -> dict`, dont on
change l'intérieur sans toucher au reste (`06-scraping-et-textes/02-pratique/classer_textes.py`) :

```python
# non exécuté ici : exige Ollama sur votre ordinateur (ou une clé d'API, lue dans l'environnement)
import json
import requests

SCHEMA = {"type": "object",                                    # la sortie imposée : raison AVANT verdict
          "properties": {"raison": {"type": "string"}, "allegation": {"type": "boolean"},
                         "extrait": {"type": "string"}},
          "required": ["raison", "allegation", "extrait"]}

def classer(texte, consigne, modele="qwen3:4b"):
    r = requests.post("http://localhost:11434/api/chat", timeout=300, json={
        "model": modele, "stream": False, "format": SCHEMA,
        "messages": [{"role": "user", "content": consigne.format(texte=texte)}],
        "options": {"temperature": 0, "seed": 60439}})
    r.raise_for_status()
    return json.loads(r.json()["message"]["content"])

classer("We cut our emissions by 30% since 2020.",
        "Cette phrase contient-elle une allégation environnementale ?\n\nPhrase : {texte}")
```

Cinq règles : écrire chaque réponse dans un cache (on ne paie ni n'attend deux fois) ; coder un
échantillon **à la main** avant de regarder la machine ; rapporter accord **et** kappa ; noter
modèle, version, consigne, date et température ; ne rien envoyer de confidentiel à une API. La
variable produite contient une erreur de mesure : dites-le quand vous l'utilisez.
'''

# ---------------------------------------------------------------------------
# Le tableau de fin de fiche : paquets et fonctions, séance par séance.
#
# FONCTIONS : séance -> [(paquet, [noms tels qu'on les écrit])]. Une fiche affiche les séances
# jusqu'à la sienne ; un nom déjà vu à une séance précédente n'est pas répété. « (standard) »
# marque la bibliothèque standard : rien à installer. `--verifier` contrôle que chaque nom
# figure bien dans le code de sa séance.

FONCTIONS = {
    "01": [
        ("Python (langage)", ["print()", "range()"]),
        ("pandas", ["pd.read_csv()", ".copy()", ".isin()", ".groupby()", ".agg()",
                    ".transform()", ".median()", ".sum()", ".round()"]),
        ("wbgapi", ["wb.data.DataFrame()", "wb.series.info()"]),
    ],
    "02": [
        ("Python (langage)", ["[a, b]", '{"clé": valeur}', 'f"{x:,.0f}"', "def ... return",
                    "for ... in"]),
        ("pathlib (standard)", ["Path()", ".mkdir()"]),
        ("pandas", ["pd.DataFrame()", ".head()", ".shape", ".dtypes", ".info()", ".describe()",
                    ".to_csv()", "df[condition]", ".sort_values()"]),
        ("matplotlib", ["plt.subplots()", "ax.plot()", "ax.set_title()", "ax.set_ylabel()",
                        "ax.legend()", "fig.savefig()"]),
    ],
    "03": [
        ("Python (langage)", ["if ... else", "with ... as"]),
        ("pathlib (standard)", [".exists()"]),
        ("os (standard)", ["os.environ[]"]),
        ("pandas", ["df[[colonnes]]", ".loc[]", ".nlargest()", ".isna()", "pd.read_parquet()",
                    ".to_parquet()", "pd.json_normalize()", "pd.read_sql()"]),
        ("requests", ["requests.get()", ".raise_for_status()", ".json()"]),
        ("sqlite3 (standard)", ["sqlite3.connect()"]),
        ("wrds", ["wrds.Connection()", ".list_libraries()", ".list_tables()",
                  ".describe_table()", ".raw_sql()", ".close()"]),
    ],
    "04": [
        ("Python (langage)", ["isinstance()"]),
        ("pandas", [".rename()", ".str.strip()", ".str.upper()", ".str.replace()",
                    "pd.to_datetime()", "pd.to_numeric()", ".astype()", ".drop_duplicates()",
                    ".merge()", ".value_counts()", "pd.concat()", ".pivot()", ".reset_index()",
                    ".melt()", ".pct_change()", ".dropna()", "pd.Timestamp()", ".searchsorted()",
                    ".iloc[]", ".cumsum()", ".std()"]),
        ("numpy", ["np.polyfit()", "np.sqrt()"]),
        ("yfinance", ["yf.download()"]),
        ("matplotlib", ["plt.rcParams.update()", "plt.cycler()", "ax.axvline()", "ax.axhline()",
                        "ax.set_xlabel()"]),
    ],
    "05": [
        ("Python (langage)", ["len()", ".items()"]),
        ("pandas", [".mean()", ".shift()"]),
        ("numpy", ["np.log()"]),
        ("scipy.stats", ["stats.t.interval()", "stats.sem()", "stats.ttest_ind()",
                         "stats.pearsonr()", "stats.spearmanr()"]),
        ("statsmodels", ["smf.ols()", ".fit()", ".summary()", ".params", ".conf_int()",
                         "C()"]),
    ],
    "06": [
        ("Python (langage)", ["zip()", "str()", "[... for ... in ...]", ".append()", ".format()"]),
        ("pathlib (standard)", [".read_text()", ".write_text()"]),
        ("time (standard)", ["time.sleep()"]),
        ("urllib.robotparser (standard)", ["RobotFileParser()", ".read()", ".can_fetch()"]),
        ("json (standard)", ["json.loads()"]),
        ("requests", ["requests.post()"]),
        ("bs4", ["BeautifulSoup()", ".select_one()", ".select()", ".get_text()"]),
        ("pandas", [".str.contains()", "pd.read_html()", ".eq()", "pd.crosstab()"]),
    ],
    "07": [
        ("pandas", [".nunique()", ".duplicated()", ".size()", ".min()", ".max()"]),
    ],
    "08": [
        ("pandas", ["pd.Timedelta()"]),
        ("scipy.stats", ["stats.ttest_1samp()"]),
    ],
    "09": [
        ("Python (langage)", ["lambda", "sorted()", "sum()", ".lower()"]),
        ("pandas", ["pd.read_excel()", ".apply()"]),
    ],
    "10": [
        ("pandas", [".set_index()", ".iterrows()"]),
        ("matplotlib", ["ax.scatter()", "ax.annotate()"]),
    ],
    "11": [],
    "12": [
        ("Python (langage)", ["assert"]),
        ("pandas", [".any()"]),
    ],
    "13": [
        ("Python (langage)", [".split()"]),
    ],
}
