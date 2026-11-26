# Séance 03 — Pratique (deuxième moitié, ~90 min)

> **Diapositives :** [`MNGT60439-S03-Pratique.qmd`](MNGT60439-S03-Pratique.qmd) ·
> version rendue : [`docs/seance-03-pratique.html`](https://warint.github.io/MNGT60439/seance-03-pratique.html)

## Le thème

> **Tesla, Ford, GM : laquelle crée le plus de valeur — et que valent vos sources ?**

En **équipe de trois**, vous importez les données des entreprises, calculez quatre mesures de
performance, trouvez où l'une d'elles ment, puis allez chercher trois sources externes — une URL,
une API, une base de données. L'atelier se termine par une **présentation de deux minutes** par
équipe.

## Point de départ

[`starter/seance03_atelier.py`](starter/seance03_atelier.py) — à copier dans votre dossier de
travail et à exécuter cellule par cellule (`# %%`, puis `Maj + Entrée`) depuis la racine du dépôt.

| Minutes | Étape | Source · mode d'accès | Cellule |
|---|---|---|---|
| 00–10 | Importer | `data/entreprises_fr.csv` · CSV « Excel français » | 1 |
| 10–25 | Mesurer et classer : quatre ratios, quatre top 5 | — | 2 |
| 25–35 | Le dénominateur ; les secteurs et leur effectif | — | 3 |
| 35–45 | CO₂ par habitant | Our World in Data · URL, cache | 4 |
| 45–60 | Électricité renouvelable | Banque mondiale · API `requests` | 5 |
| 60–70 | Intensité de R-D de l'automobile | `data/strategie.db` · SQL | 6 |
| 70–80 | Fiche de provenance ; préparer la présentation | — | 8–9 |
| 80–90 | **Présentations de deux minutes** | — | — |

Bonus (cellule 7), pour les équipes en avance : `yfinance`, l'API de la SEC, et **WRDS**
(Compustat) si votre compte est approuvé.

## La présentation de deux minutes

Un seul écran — un tableau ou une sortie de votre script — et trois phrases : votre réponse et
la mesure qui la porte ; ce que vos sources externes ajoutent, avec la source ; ce que vos données
ne permettent pas d'affirmer. La personne qui parle est tirée au hasard.

| Note | Ce que l'on entend |
|---|---|
| **3 · correct** | Une réponse, appuyée sur un chiffre exact qui sort de votre script |
| **4 · très bon** | + mesure et année nommées, source citée, dénominateur ou manquants traités |
| **5 · excellent** | + une limite précise, et ce qu'il faudrait pour la lever |

Les six meilleures notes de la session comptent pour 30 % : voir [`EVALUATION.md`](../../EVALUATION.md).

## À déposer

Le script complété (il s'exécute de haut en bas) et `sorties/dossier_auto/` : les CSV et
`PROVENANCE.md` (une ligne par source : producteur, accès, date, unité, licence, dernière année).
**Aucune donnée WRDS** : seulement le code qui l'obtient.

## Ce qui fait baisser la note

- Un classement sans préciser la mesure et l'année
- Un ROE interprété alors que les capitaux propres sont négatifs
- Un manquant traité comme un zéro ; une médiane de secteur sans son effectif
- Un import « réussi » à une seule colonne ; un chiffre sans source
- Une clé, un mot de passe ou un courriel écrit dans le script

---

[← Retour à la séance 03](../README.md)
