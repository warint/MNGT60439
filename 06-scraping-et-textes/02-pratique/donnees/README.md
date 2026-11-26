# Données de la séance 06

Tout ce dossier est versionné : la séance, les diapositives et le chapitre du livre se déroulent
**sans réseau et sans clé d'API**.

## `allegations_env.csv` — 265 phrases codées par des experts

| Colonne | Contenu |
|---|---|
| `id` | Identifiant ajouté pour le cours (`P001` à `P265`), dans l'ordre du fichier d'origine |
| `texte` | Une phrase, en anglais, tirée d'un rapport annuel, d'un rapport de durabilité ou d'une conférence sur les résultats d'une grande entreprise cotée |
| `expert` | 1 si les annotateurs y voient une allégation environnementale, 0 sinon |

**Source.** Stammbach, D., Webersinke, N., Bingler, J. A., Kraus, M. et Leippold, M. (2023).
*Environmental Claims Detection*. <https://doi.org/10.48550/arXiv.2209.00507>. Jeu de données
`climatebert/environmental_claims`, partition de **test**, téléchargé le 23 novembre 2026 depuis
<https://huggingface.co/datasets/climatebert/environmental_claims>. Les annotateurs sont les
auteurs et des étudiant·es en finance et en finance durable de l'Université de Zurich.

**Licence.** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) : usage non
commercial, attribution, partage dans les mêmes conditions. Ce fichier — et lui seul — est
redistribué ici sous cette licence, pour l'enseignement. Seules modifications : les colonnes ont
été renommées (`text` → `texte`, `label` → `expert`) et la colonne `id` ajoutée.

Le fichier ne dit pas de quelle entreprise vient chaque phrase.

## `classements_llm.csv` — les réponses des modèles

Une ligne par phrase × modèle × consigne. Produit par
[`../classer_textes.py`](../classer_textes.py), le 26 novembre 2026, sur un ordinateur portable,
avec [Ollama](https://ollama.com) 0.33.2, température 0, graine 60439, contexte de 2 048 jetons, réponse limitée à 300 jetons.

| Colonne | Contenu |
|---|---|
| `id` | Identifiant de la phrase |
| `modele` | `qwen3:4b` (Qwen3, 4 milliards de paramètres) ou `apertus-8b` (Apertus-8B-Instruct-2509, quantification Q4_K_M) |
| `consigne` | `v0` (question nue, verdict rendu sans justification), `v1` (même question, le modèle écrit sa raison avant son verdict) ou `v2` (définition et règles) — texte exact et schémas dans `classer_textes.py` |
| `allegation` | La réponse du modèle : `True` ou `False` ; vide si le modèle n'a pas rendu de réponse lisible |
| `extrait` | Les mots que le modèle dit avoir recopiés de la phrase |
| `raison` | La justification écrite par le modèle (consignes `v1` et `v2`) |
| `date` | Date de l'appel |

Ce sont de **vraies sorties de modèles**, non corrigées. Elles contiennent des erreurs : c'est
l'objet de la séance.

## `pages/` — les pages telles que téléchargées

- `pystatlas_<famille>.htm` : cinq pages de la galerie PyStatlas
  (<https://warint.github.io/pystatlas/fr/>), téléchargées le 23 novembre 2026. L'extension est `.htm`
  parce que le dépôt n'archive pas les fichiers `.html` hors de `docs/`.
- `pystatlas_robots.txt` : le fichier `robots.txt` de la galerie, même date.
- `sec_submissions_AAPL.json` : réponse de `https://data.sec.gov/submissions/CIK0000320193.json`
  (liste des dépôts d'Apple), allégée à six champs par dépôt. SEC EDGAR, domaine public.

## Ce qui n'est pas ici

Les paragraphes des rapports 10-K des 32 entreprises du cours ne sont pas versionnés.
[`../construire_corpus.py`](../construire_corpus.py) les construit, à condition de déclarer son
identité à la SEC (`SEC_USER_AGENT`) : voir le script.
