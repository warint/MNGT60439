# Séance 04 — Manipuler et représenter les données ; modèle de marché et rendements anormaux

> **Qui sont les vrais concurrents d'une entreprise — et que dit la Bourse d'une acquisition, une fois le marché retiré ? Avant de répondre, il faut fabriquer les données, puis choisir le graphique qui porte l'argument.**

> **[Diapositives du cours](https://warint.github.io/MNGT60439/seance-04-cours.html)** — source :
> [`01-cours/MNGT60439-S04-Cours.qmd`](01-cours/MNGT60439-S04-Cours.qmd) ·
> **[Chapitre du livre](https://warint.github.io/MNGT60439/livre/seance-04.html)**

> 📄 **[Aide-mémoire Python de la séance](https://warint.github.io/MNGT60439/aide-memoire-04.pdf)** (PDF) — source : [`AIDE-MEMOIRE-PYTHON.qmd`](AIDE-MEMOIRE-PYTHON.qmd)

**Date : à confirmer** · durée 3 h · Thierry Warin

MNGT 60439 — Données et stratégie : enjeux locaux et mondiaux

---

## Objectifs

À la fin de la séance, vous saurez :

- **Nettoyer** une table : noms de colonnes, texte (`.str`), types (`astype`,
  `pd.to_numeric(errors="coerce")`), doublons ; choisir entre **retirer, remplir et signaler**
  une valeur manquante.
- **Joindre** deux tables avec `merge` (`validate=`, `indicator=`), **empiler** avec `concat`,
  **remodeler** avec `pivot` et `melt`.
- **Agréger** (`groupby().agg()`) et **comparer chaque observation à son groupe**
  (`groupby().transform()`).
- Expliquer, avec Anscombe (1973) et Cleveland et McGill (1984), pourquoi on **regarde** avant de
  résumer et pourquoi la comparaison principale se confie à la **position**.
- Partir d'une question pour trouver un graphique dans la galerie
  **[PyStatlas](https://warint.github.io/pystatlas/fr/)**, et l'**adapter** : remplacer les
  données, réécrire titre-message, sous-titre statistique, unités et source.
- Passer des prix aux **rendements**, estimer un **modèle de marché**
  ($R_{i,t} = \alpha_i + \beta_i R_{m,t} + \varepsilon_{i,t}$) sur une **fenêtre d'estimation**,
  calculer les **rendements anormaux** et leur **cumul (RAC)** sur une **fenêtre d'événement**.
- Dire ce qu'un RAC ne permet pas de conclure : fenêtre fixée avant de regarder, événements
  confondants, absence de test.

---

## Déroulement

| Temps | Quand | Quoi | Où |
|---|---|---|---|
| **Pré-séance** | Avant le cours | Wickham (2014), Anscombe (1973), MacKinlay (1997) ; cours boursiers en cache ; galerie PyStatlas ; autovérification | [`00-pre-seance/`](00-pre-seance/README.md) |
| **Cours** (~90 min) | En classe | Nettoyer, joindre, remodeler, agréger ; représenter ; des prix aux rendements ; modèle de marché et rendements anormaux | [`01-cours/`](01-cours/README.md) |
| **Pratique** (~90 min) | En classe | *Mon entreprise face à son secteur — et que dit la Bourse de neuf acquisitions, une fois le marché retiré ?* | [`02-pratique/`](02-pratique/README.md) |

---

## Données

| Fichier | Contenu | Source |
|---|---|---|
| `data/entreprises.csv` | 32 grandes entreprises cotées aux États-Unis × exercices 2010–2024 | SEC EDGAR (domaine public) |
| `data/pays.csv` | 217 pays × 2000–2023 : PIB, IDE, commerce, R-D… | Banque mondiale (CC BY 4.0) |
| `data/cache/*.parquet` | Cours quotidiens ajustés (SPY, MSFT, PFE…), 2021-2023 | Yahoo Finance via `yfinance` — téléchargés localement, jamais versionnés |
| `02-pratique/donnees/annonces_fa.csv` | Neuf annonces de F&A, volontairement mal saisies | Communiqués des acquéreurs |

Dictionnaire des variables : [`data/README.md`](../data/README.md).

## Outil : la galerie PyStatlas

- Galerie : <https://warint.github.io/pystatlas/fr/> · code : <https://github.com/warint/pystatlas>
- Le style de la galerie se règle en Python, sans fichier à part : `plt.rcParams.update({...})`
  (grille, couleurs, position du titre, résolution). Le bloc complet est dans le starter et la fiche.

---

## Livrable

Votre copie de `seance04_atelier.py` (s'exécute de haut en bas), `sorties/seance04_modele.png`
et `sorties/seance04_rac.png`, déposés sur ZoneCours.

**Présentation de cas pratique :** chaque équipe de trois présente son résultat en **deux
minutes** en fin de pratique — un message, une figure, une limite. Note de 3 (correct),
4 (très bon) ou 5 (excellent) ; les six meilleures notes de la session comptent pour 30 %.
Détails : [`EVALUATION.md`](../EVALUATION.md).

---

## Lectures

- Wickham, H. (2014). Tidy Data. *Journal of Statistical Software*, 59(10), 1–23. <https://doi.org/10.18637/jss.v059.i10>
- Anscombe, F. J. (1973). Graphs in Statistical Analysis. *The American Statistician*, 27(1), 17–21. <https://doi.org/10.1080/00031305.1973.10478966>
- Cleveland, W. S. et McGill, R. (1984). Graphical Perception. *Journal of the American Statistical Association*, 79(387), 531–554. <https://doi.org/10.1080/01621459.1984.10478080>
- MacKinlay, A. C. (1997). Event Studies in Economics and Finance. *Journal of Economic Literature*, 35(1), 13–39.
- Warin, T. (2026). *PyStatlas : la galerie Python des graphiques statistiques*. <https://warint.github.io/pystatlas/fr/>

---

## Avant la prochaine séance

- Pré-séance de la [séance 05](../05-regression-et-panel/README.md).
- Gardez votre tableau des RAC : la séance 5 teste si un rendement anormal diffère de zéro, et
  remplace `np.polyfit` par une régression en bonne et due forme.

---

[← Séance 03 : DataFrame et importation](../03-dataframe-et-import/README.md) ·
[Séance 05 : Régression, panel et effets fixes →](../05-regression-et-panel/README.md)
