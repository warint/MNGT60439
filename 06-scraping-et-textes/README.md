# Séance 06 — Web scraping et analyse de textes par LLM

> **Quand une entreprise parle d'environnement, affirme-t-elle quelque chose — et peut-on confier la lecture de milliers de phrases à une machine ?**

> **[Diapositives du cours](https://warint.github.io/MNGT60439/seance-06-cours.html)** — source :
> [`01-cours/MNGT60439-S06-Cours.qmd`](01-cours/MNGT60439-S06-Cours.qmd) ·
> **[Chapitre 6 du livre](https://warint.github.io/MNGT60439/livre/seance-06.html)**

> 📄 **[Aide-mémoire Python de la séance](https://warint.github.io/MNGT60439/aide-memoire-06.pdf)** (PDF) — source : [`AIDE-MEMOIRE-PYTHON.qmd`](AIDE-MEMOIRE-PYTHON.qmd)

**Date : à confirmer** · durée 3 h · Thierry Warin

MNGT 60439 — Données et stratégie : enjeux locaux et mondiaux

---

## Objectifs

À la fin de la séance, vous saurez :

- Choisir entre une **API**, un **corpus déjà publié** et le **web scraping**, dans cet ordre.
- Lire une page **HTML** et en extraire des éléments avec `requests`, `BeautifulSoup` et des
  **sélecteurs CSS** ; lire un tableau avec `pd.read_html` ; suivre une **pagination**.
- Collecter **poliment et légalement** : `robots.txt`, conditions d'utilisation, `User-Agent`
  déclaré, débit raisonnable, droit d'auteur, renseignements personnels — et **mettre en cache**.
- Transformer une question de stratégie en **tâche de codage** : une consigne, un **schéma de
  sortie** (JSON), une fonction `classer(texte) -> dict`, indépendante du fournisseur du modèle.
- **Valider** une mesure produite par un modèle de langage (LLM) : échantillon codé à la main,
  taux d'accord, **kappa de Cohen**, sensibilité à la consigne, extraits vérifiés.
- Documenter ce qui rend la mesure **reproductible** (modèle, version, date, consigne, graine) et
  estimer son **coût**.
- Utiliser la variable produite dans une analyse **en tenant compte de son erreur de mesure**.

---

## Déroulement

| Temps | Quand | Quoi | Où |
|---|---|---|---|
| **Pré-séance** | Avant le cours | Lecture, HTML en dix minutes, outils, autovérification | [`00-pre-seance/`](00-pre-seance/README.md) |
| **Cours** (~90 min) | En classe | Collecter des textes ; les faire coder par un LLM ; valider ; utiliser | [`01-cours/`](01-cours/README.md) |
| **Pratique** (~90 min) | En classe | *Peut-on confier la lecture à une machine ?* — puis deux minutes par équipe | [`02-pratique/`](02-pratique/README.md) |

---

## Données

| Fichier (dans `02-pratique/donnees/`) | Contenu | Source |
|---|---|---|
| `allegations_env.csv` | 265 phrases de rapports annuels, rapports de durabilité et conférences sur les résultats de grandes entreprises cotées, **codées par des experts** (allégation environnementale : oui ou non) | Stammbach et al. (2023), jeu `climatebert/environmental_claims`, partition de test (CC BY-NC-SA 4.0) |
| `classements_llm.csv` | Les réponses de deux modèles de langage ouverts à ces 265 phrases, sous trois consignes | Produit par [`classer_textes.py`](02-pratique/classer_textes.py) |
| `pages/pystatlas_*.htm` | Cinq pages de la galerie PyStatlas, telles que téléchargées | <https://warint.github.io/pystatlas/fr/> |
| `pages/sec_submissions_AAPL.json` | La liste des dépôts d'Apple à la SEC (réponse de l'API, allégée) | SEC EDGAR (domaine public) |

Détails, licences et dates : [`02-pratique/donnees/README.md`](02-pratique/donnees/README.md).

---

## Livrables

- **Pratique** : `seance06_atelier.py` complété, `sorties/s06_accord.png` et `reponse.md`
  (200 mots), sur ZoneCours.
- **Présentation du cas pratique** : deux minutes par équipe de trois, notée 3 (correct),
  4 (très bon) ou 5 (excellent) ; les six meilleures notes de la session comptent pour 30 %.
  Voir [`EVALUATION.md`](../EVALUATION.md).

---

## Avant la prochaine séance

- **Remettre la proposition du travail individuel** (plan d'action, implémentation technique,
  analyse de faisabilité — 20 %) **avant la séance 7** : consigne dans
  [`EVALUATION.md`](../EVALUATION.md).
- La [séance 07](../07-coaching-proposition/README.md) est une séance de coaching sur cette
  proposition, par tables de dix. Si votre travail collecte des textes ou les fait coder par un
  LLM, la proposition dit **comment vous validerez la mesure**, et ce que cela coûtera.

---

[← Séance 05 : Régression et panel](../05-regression-et-panel/README.md) ·
[Séance 07 : Coaching sur la proposition →](../07-coaching-proposition/README.md)
