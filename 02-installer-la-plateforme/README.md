# Séance 02 — Installer la plateforme

> **Une manchette dit que Tesla est bonne pour l'environnement. Que faudrait-il mesurer pour le vérifier — et avec quel outil ?**

> **[Diapositives « Fondations »](https://warint.github.io/MNGT60439/seance-02-fondations.html)** (ouverture) — source :
> [`01-cours/MNGT60439-S02-Fondations.qmd`](01-cours/MNGT60439-S02-Fondations.qmd) ·
> version lue : **[« Avant de commencer »](https://warint.github.io/MNGT60439/livre/avant-de-commencer.html)**

> **[Diapositives du cours](https://warint.github.io/MNGT60439/seance-02-cours.html)** — source :
> [`01-cours/MNGT60439-S02-Cours.qmd`](01-cours/MNGT60439-S02-Cours.qmd) ·
> **[Chapitre 2 du livre](https://warint.github.io/MNGT60439/livre/seance-02.html)**

> 📄 **[Aide-mémoire Python de la séance](https://warint.github.io/MNGT60439/aide-memoire-02.pdf)** (PDF) — source : [`AIDE-MEMOIRE-PYTHON.qmd`](AIDE-MEMOIRE-PYTHON.qmd)

**Date : à confirmer** · durée 3 h · Thierry Warin

MNGT 60439 — Données et stratégie : enjeux locaux et mondiaux

---

## Objectifs

À la fin de la séance, vous saurez :

- Transformer une affirmation de la presse d'affaires en **question mesurable**, et dire quelles
  données y répondraient.
- Expliquer ce que sont **Python**, un **paquet**, un **environnement virtuel** et **VS Code**,
  et à quoi sert chacun.
- Écrire des variables, des listes, des dictionnaires et une fonction.
- Lire un fichier CSV dans un **DataFrame** pandas et en afficher la structure.
- Produire un premier graphique et l'enregistrer.
- Utiliser l'IA générative pour **expliquer** du code, et déclarer ce que vous avez vérifié.

---

## Déroulement

| Temps | Quand | Quoi | Où |
|---|---|---|---|
| **Pré-séance** | Avant le cours | Lecture du chapitre « Avant de commencer » et de Miller (2007), installation, vérification, autovérification | [`00-pre-seance/`](00-pre-seance/README.md) |
| **Ouverture** | En classe | *Fondations* : langage, objets, DataFrame, jeux de données, bases, formats — la reprise du chapitre lu | [`01-cours/`](01-cours/README.md) |
| **Cours** (~90 min) | En classe | La plateforme, Python en vingt minutes, le premier DataFrame, l'IA | [`01-cours/`](01-cours/README.md) |
| **Pratique** (~90 min) | En classe | *Tesla est-elle plus rentable que Ford — et depuis quand ?* | [`02-pratique/`](02-pratique/README.md) |

La pré-séance **n'est pas facultative** : la pratique commence par la vérification de votre
installation.

---

## Données

| Fichier | Contenu | Source |
|---|---|---|
| `data/entreprises.csv` | 32 grandes entreprises cotées aux États-Unis × exercices 2010–2024 | SEC EDGAR (domaine public) |

Dictionnaire des variables : [`data/README.md`](../data/README.md).

---

## Livrable

`seance02_atelier.py` (s'exécute de haut en bas) et `seance02_marges.png`, déposés sur
ZoneCours.

**Présentation de cas pratique :** chaque équipe de trois présente son résultat en **deux
minutes** en fin de pratique. Note de 3 (correct), 4 (très bon) ou 5 (excellent) ; les six
meilleures notes de la session comptent pour 30 % — voir [`EVALUATION.md`](../EVALUATION.md).

---

## Avant la prochaine séance

- Pré-séance de la [séance 03](../03-dataframe-et-import/README.md).
- Relire `seance02_atelier.py` et le commenter, ligne par ligne, **sans** l'IA.

---

[← Séance 01 : Introduction à la stratégie](../01-introduction-strategie/README.md) · [Séance 03 : Le DataFrame et l’importation des données →](../03-dataframe-et-import/README.md)
