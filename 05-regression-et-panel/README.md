# Séance 05 — Statistiques et régression : du test t aux données de panel et aux effets fixes

> **Les entreprises qui investissent en R-D sont-elles plus rentables — ou une entreprise est-elle plus rentable quand *elle* investit davantage ? Ce n'est pas la même question.**

> **[Diapositives du cours](https://warint.github.io/MNGT60439/seance-05-cours.html)** — source :
> [`01-cours/MNGT60439-S05-Cours.qmd`](01-cours/MNGT60439-S05-Cours.qmd) ·
> **[Chapitre du livre](https://warint.github.io/MNGT60439/livre/seance-05.html)**

> 📄 **[Aide-mémoire Python de la séance](https://warint.github.io/MNGT60439/aide-memoire-05.pdf)** (PDF) — source : [`AIDE-MEMOIRE-PYTHON.qmd`](AIDE-MEMOIRE-PYTHON.qmd)

**Date : à confirmer** · durée 3 h · Thierry Warin

MNGT 60439 — Données et stratégie : enjeux locaux et mondiaux

---

## Objectifs

À la fin de la séance, vous saurez :

- Décrire une variable par son **centre** et sa **dispersion**, et choisir entre moyenne et médiane.
- Calculer une **erreur type** et un **intervalle de confiance à 95 %**, par formule et par
  bootstrap.
- Comparer deux groupes avec un **test t de Welch**, deux séries appariées avec un **test t
  apparié**, et lire une **valeur p** sans lui faire dire ce qu'elle ne dit pas (déclaration de l'ASA).
- Reconnaître dans le **modèle de marché** de la séance 4 une régression, et tester un rendement
  anormal cumulé.
- Mesurer une relation (**Pearson**, **Spearman**), estimer et lire une **régression simple et
  multiple** avec `statsmodels`.
- Reconnaître un **panel** (entreprise × année), dire pourquoi le **MCO empilé** trompe, et
  distinguer la variation **inter** de la variation **intra**.
- Estimer un modèle à **effets fixes** d'entreprise et d'année (`C(ticker) + C(annee)`) avec des
  **erreurs types regroupées** par entreprise, et lire un coefficient « intra-entreprise ».
- Dire ce que les effets fixes **ne règlent pas** : variables omises qui varient dans le temps,
  causalité inverse, délais.
- **Montrer** une statistique avec la galerie [PyStatlas](https://warint.github.io/pystatlas/fr/) : intervalle de confiance,
  graphique d'estimation, graphique de coefficients.

---

## Déroulement

| Temps | Quand | Quoi | Où |
|---|---|---|---|
| **Pré-séance** | Avant le cours | Lecture (ASA), six notions, données, autovérification | [`00-pre-seance/`](00-pre-seance/README.md) |
| **Cours** (~90 min) | En classe | Estimer, comparer, régresser ; le panel et les effets fixes | [`01-cours/`](01-cours/README.md) |
| **Pratique** (~90 min) | En classe | *Les entreprises qui investissent en R-D sont-elles plus rentables ?* — présentations de deux minutes | [`02-pratique/`](02-pratique/README.md) |

---

## Données

| Fichier | Contenu | Source |
|---|---|---|
| `data/entreprises.csv` | 32 grandes entreprises cotées aux États-Unis × exercices 2010–2024 : un **panel** | SEC EDGAR (domaine public) |
| `data/cache/MSFT.parquet`, `SPY.parquet` | Cours boursiers mis en cache à la séance 4 (retéléchargés au besoin) | Yahoo Finance, via `yfinance` |

Variables construites pendant la séance : `roa` (résultat net / actifs), `marge` (résultat net /
ventes), `intensite_rd` (R-D / ventes), `log_actifs`. Dictionnaire : [`data/README.md`](../data/README.md).

---

## Évaluation

- **Présentation de cas pratique** : en fin de pratique, chaque équipe de trois présente son
  résultat en **deux minutes**. Note de 3 (correct), 4 (très bon) ou 5 (excellent) ; les six
  meilleures notes de la session sont retenues (30 % de la note finale).
- **Travail individuel** : la **proposition** (plan d'action, implémentation technique, analyse de
  faisabilité) est à remettre **avant la séance 7**. Cette séance vous aide à en fixer l'unité
  d'observation, la source de variation et le modèle.

Modalités complètes : [`EVALUATION.md`](../EVALUATION.md).

---

## Avant la prochaine séance

- Pré-séance de la [séance 06](../06-scraping-et-textes/README.md) : web scraping et analyse de
  textes par LLM.
- Avancer la proposition : la question de recherche, la source de données et le modèle doivent
  être fixés **avant** de calculer le moindre test.

---

[← Séance 04 : Manipuler et représenter les données](../04-manipuler-et-representer/README.md) ·
[Séance 06 : Web scraping et analyse de textes →](../06-scraping-et-textes/README.md)
