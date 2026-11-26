# Séance 03 — Le DataFrame et l'importation des données

> **Quelles entreprises créent le plus de valeur — et d'où viennent les chiffres ?**

> **Diapositives** — pré-séance : [source](00-pre-seance/MNGT60439-S03-Pre-Seance.qmd) ·
> [rendu](https://warint.github.io/MNGT60439/seance-03-pre-seance.html) ·
> cours : [source](01-cours/MNGT60439-S03-Cours.qmd) · [rendu](https://warint.github.io/MNGT60439/seance-03-cours.html) ·
> pratique : [source](02-pratique/MNGT60439-S03-Pratique.qmd) · [rendu](https://warint.github.io/MNGT60439/seance-03-pratique.html)
>
> **Chapitre du livre :** [`book/seance-03.qmd`](../book/seance-03.qmd) ·
> [rendu](https://warint.github.io/MNGT60439/livre/seance-03.html)

> 📄 **[Aide-mémoire Python de la séance](https://warint.github.io/MNGT60439/aide-memoire-03.pdf)** (PDF) — source : [`AIDE-MEMOIRE-PYTHON.qmd`](AIDE-MEMOIRE-PYTHON.qmd)

**Date : à confirmer** · durée 3 h · Thierry Warin

MNGT 60439 — Données et stratégie : enjeux locaux et mondiaux

---

## Objectifs d'apprentissage

À la fin de la séance, vous saurez :

- Distinguer la **taille** d'une entreprise (résultat net) de sa **performance** (marge nette,
  ROA, ROE) et expliquer pourquoi leurs classements diffèrent.
- Inspecter un DataFrame (`shape`, `info`, `dtypes`), sélectionner des colonnes et des lignes
  (`[]`, `[[ ]]`, `.loc`, `.iloc`, masques booléens, `isin`, `between`, `query`).
- Créer des colonnes, classer (`nlargest`) et résumer par groupe (`groupby().agg()`), en lisant
  les valeurs manquantes comme une information sur la source.
- Lire un fichier CSV quel que soit son format (`sep`, `decimal`, `encoding`, `usecols`, `dtype`,
  `nrows`), y compris depuis une URL, et mettre ses téléchargements **en cache**.
- **Interroger une API** avec `requests` : paramètres, en-têtes, code de statut, JSON → DataFrame,
  pagination, limites de débit, clés rangées dans des variables d'environnement.
- Interroger une **base de données** en SQL (`sqlite3`, `pd.read_sql`, DuckDB).
- Vous connecter à **WRDS** avec le paquet `wrds` et écrire une requête sur Compustat
  (`comp.funda`) et sur CRSP.
- Tenir une **fiche de provenance** : producteur, accès, date, unité, licence.

---

## Déroulement de la séance

| Temps | Quand | Quoi | Où |
|---|---|---|---|
| **Pré-séance** | Avant le cours (~130 min) | Compte WRDS, lecture, quatre ratios, identité SEC, test des sources, autovérification | [`00-pre-seance/`](00-pre-seance/README.md) |
| **Cours** | ~90 min | Le DataFrame, puis cinq façons d'importer : CSV, URL, API, SQL, WRDS | [`01-cours/`](01-cours/README.md) |
| **Pratique** | ~90 min | En équipe de trois : *Tesla, Ford, GM — laquelle crée le plus de valeur, et que valent vos sources ?* Puis deux minutes par équipe | [`02-pratique/`](02-pratique/README.md) |

> **À faire dès maintenant : demander votre compte WRDS** (courriel @hec.ca). L'approbation prend
> quelques jours. Voir la [pré-séance](00-pre-seance/README.md).

---

## Données de la séance

| Source | Mode d'accès | Producteur | Licence |
|---|---|---|---|
| [`data/entreprises.csv`](../data/entreprises.csv), `data/entreprises_fr.csv` | Fichier CSV local | SEC EDGAR | Domaine public |
| Émissions de CO₂ | URL d'un CSV | Our World in Data (Global Carbon Project) | CC BY 4.0 |
| Cours boursiers TSLA, F, GM | Paquet `yfinance` | Yahoo Finance | Usage personnel, non redistribuable |
| Électricité renouvelable | API v2 | Banque mondiale | CC BY 4.0 |
| États financiers de Tesla | API `companyfacts` | SEC EDGAR | Domaine public |
| `data/strategie.db` | Base SQLite | Construite par `scripts/build_course_data.py` | — |
| Compustat, CRSP | **WRDS**, paquet `wrds` | S&P Global, CRSP | Abonnement HEC Montréal, non redistribuable |

Dictionnaire des variables : [`data/README.md`](../data/README.md). Tout ce qui est téléchargé est
copié dans `data/cache/` (non versionné) : après le premier passage, la pratique fonctionne
**sans réseau**.

## Lectures

- McKinney, W. (2022). *Python for Data Analysis*, 3ᵉ éd., chapitres 5 et 6 (accès libre) :
  <https://wesmckinney.com/book/pandas-basics> · <https://wesmckinney.com/book/accessing-data>
- Pour aller plus loin : McKinney, W. (2010). *Data Structures for Statistical Computing in
  Python.* [doi:10.25080/Majora-92bf1922-00a](https://doi.org/10.25080/Majora-92bf1922-00a) ;
  Bosma, B. et van Witteloostuijn, A. (2024). *Machine learning in international business.*
  [doi:10.1057/s41267-024-00687-6](https://doi.org/10.1057/s41267-024-00687-6)

---

## Livrable et évaluation

- **Présentation de deux minutes**, par équipe de trois, à la fin de la pratique : laquelle de
  Tesla, Ford ou GM crée le plus de valeur, selon quelle mesure ; ce que vos sources ajoutent ; ce
  que vos données ne permettent pas d'affirmer. Elle est notée **3** (correct), **4** (très bon)
  ou **5** (excellent) ; les six meilleures notes de la session comptent pour 30 % — voir
  [`EVALUATION.md`](../EVALUATION.md).
- À déposer sur ZoneCours : le script complété et `sorties/dossier_auto/` (CSV et
  `PROVENANCE.md`). **Aucune donnée WRDS** dans ce que vous remettez : seulement le code.

---

## Avant la prochaine séance

- Pré-séance de la [séance 04](../04-manipuler-et-representer/README.md).
- Gardez votre `data/cache/` et votre script : la séance 4 assemble ces sources en un seul tableau.
- Complétez votre fiche de provenance : elle sert à l'analyse de faisabilité de la proposition à
  remettre avant la séance 7.

---

[← Séance 02 : Installer la plateforme](../02-installer-la-plateforme/README.md) ·
[Séance 04 : Manipuler et représenter les données →](../04-manipuler-et-representer/README.md)
