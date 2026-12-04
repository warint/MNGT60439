# Séance 06 — Pratique

> **[Ouvrir les diapositives](https://warint.github.io/MNGT60439/seance-06-pratique.html)** · source :
> [`MNGT60439-S06-Pratique.qmd`](MNGT60439-S06-Pratique.qmd)

**Question :** *Peut-on confier à une machine la lecture de ce que les entreprises disent de
l'environnement ?*

Fichier de départ : [`starter/seance06_atelier.py`](starter/seance06_atelier.py), à exécuter
depuis la racine du dépôt. Il ne s'exécute pas tant que les `...` ne sont pas remplacés : c'est
voulu ; avancez cellule par cellule (`# %%`). **Aucune clé d'API ni connexion n'est nécessaire** :
les pages et les réponses des modèles sont dans [`donnees/`](donnees/README.md).

| Minutes | Étape |
|---|---|
| 00–20 | **Collecter** : compléter la boucle BeautifulSoup sur cinq pages, obtenir un DataFrame ; lire `robots.txt` |
| 20–40 | **Coder à la main** : 30 phrases par équipe, chaque membre séparément ; accord et kappa **entre vous**, puis avec les experts |
| 40–60 | **Comparer à la machine** : accord, kappa et tableau croisé pour chaque modèle et chaque consigne ; lire dix désaccords ; vérifier les extraits |
| 60–75 | **Utiliser** : la part d'allégations selon chaque mesure, avec son intervalle bootstrap → `sorties/s06_accord.png` |
| 75–90 | **Écrire** 200 mots ; **deux minutes** devant la classe |

**Si vous avez un modèle à vous** (Ollama ou une clé d'API) : écrivez une consigne `v3` dans
[`classer_textes.py`](classer_textes.py) et classez vos 30 phrases. Fixez la consigne **avant** de
regarder l'accord ; si vous la retouchez ensuite, dites-le, et testez-la sur d'autres phrases.

**Le défi (après le cours).** [`construire_corpus.py`](construire_corpus.py) construit le corpus
des paragraphes « climat » des rapports 10-K des 32 entreprises du cours. Il exige de vous
déclarer à la SEC : `export SEC_USER_AGENT="Prénom Nom votre.courriel@hec.ca"` (Windows :
`set SEC_USER_AGENT=...`).

**La présentation (2 minutes, équipe de trois).** Notée 3 (correct), 4 (très bon) ou
5 (excellent) ; les six meilleures notes de la session comptent pour 30 % — voir
[`EVALUATION.md`](../../EVALUATION.md). Un message, un appui (un chiffre ou la figure), une limite.

**Ce qui coûte des points :** un taux d'accord sans kappa ; « le modèle a raison à 75 % » quand il
répond toujours non ; une consigne retouchée jusqu'à ce que l'accord monte, puis évaluée sur les
mêmes phrases ; un extrait non vérifié ; « la machine se trompe » sans avoir relu les phrases ;
une clé d'API dans le script.

**Remise (ZoneCours) :** `seance06_atelier.py` complété, `reponse.md`, `sorties/s06_accord.png` et
votre fichier de codage.

[← Retour à la séance 06](../README.md)
