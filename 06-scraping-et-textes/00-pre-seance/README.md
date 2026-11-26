# Séance 06 — Préparation (pré-séance)

> **[Diapositives de la pré-séance](https://warint.github.io/MNGT60439/seance-06-pre-seance.html)** ·
> source : [`MNGT60439-S06-Pre-Seance.qmd`](MNGT60439-S06-Pre-Seance.qmd)

> Faites **les cinq étapes** avant le cours. Prévoyez environ 1 h 45.

| | Avant le cours | Durée | Sert, en classe, à |
|---|---|---|---|
| **1** | Lire Stammbach et al. (2023) | 35 min | savoir ce qu'est un livre de codes, et un accord entre codeurs |
| **2** | Inspecter une page HTML | 15 min | écrire un sélecteur CSS sans tâtonner |
| **3** | Vérifier les outils | 15 min | la pratique |
| **4** | Coder dix phrases à la main | 20 min | comprendre pourquoi deux lecteurs ne sont pas d'accord |
| **5** | Autovérification | 15 min | le cours |

---

## Étape 1 — Lecture

**Stammbach, D., Webersinke, N., Bingler, J. A., Kraus, M. et Leippold, M. (2023).
*Environmental Claims Detection*.** <https://doi.org/10.48550/arXiv.2209.00507> (libre accès)

Lisez l'introduction, la section sur la construction du jeu de données et l'annexe sur les
consignes d'annotation. Annotez : (1) la **définition** d'une allégation environnementale retenue
par les auteurs, et d'où elle vient ; (2) **qui** a codé les phrases, et combien de personnes par
phrase ; (3) comment les auteurs mesurent l'**accord** entre codeurs, et ce qu'ils obtiennent ;
(4) un exemple de phrase que vous auriez codée autrement.

*Facultatif :* Gentzkow, M., Kelly, B. et Taddy, M. (2019). *Text as Data*. *Journal of Economic
Literature*, 57(3), 535–574. <https://doi.org/10.1257/jel.20181020> — sections 1 et 2 : pourquoi
un texte devient une variable, et ce que l'on perd en chemin.

## Étape 2 — Inspecter une page HTML

Ouvrez <https://warint.github.io/pystatlas/fr/distributions/index.html> dans Chrome, Edge ou
Firefox. Clic droit sur le titre d'un graphique → **Inspecter**.

Notez : (1) la **balise** qui contient le titre (`<h3>` ? `<p>` ? `<span>` ?) ; (2) la balise qui
enveloppe toute la vignette, et sa **classe** (`class="…"`) ; (3) où se trouve l'**adresse** de
la page du graphique (`href="…"`) ; (4) combien de vignettes la page contient.

## Étape 3 — Vérifier les outils

Depuis la racine du dépôt, `.venv` activé :

```bash
python -m pip install -r requirements.txt
python -c "import bs4, requests; print('bs4', bs4.__version__)"
```

**Facultatif — un modèle de langage à vous.** La séance se déroule entièrement avec des réponses
déjà enregistrées : vous n'avez **rien à payer ni à installer**. Si vous voulez poser vos propres
questions à un modèle pendant la pratique, préparez **l'une** de ces deux voies :

| Voie | Ce qu'il faut | Coût |
|---|---|---|
| **Modèle local** | Installer [Ollama](https://ollama.com), puis `ollama pull qwen3:4b` (2,5 Go) | gratuit ; 8 Go de mémoire vive recommandés |
| **API** | Une clé d'API d'un fournisseur de votre choix, rangée dans une variable d'environnement — **jamais** dans un fichier | quelques cents pour la séance |

## Étape 4 — Coder dix phrases à la main

```python
import pandas as pd

phrases = pd.read_csv("06-scraping-et-textes/02-pratique/donnees/allegations_env.csv")
pd.set_option("display.max_colwidth", None)
print(phrases.loc[:9, ["id", "texte"]].to_string(index=False))    # sans la colonne des experts
```

Pour chacune, écrivez **oui** ou **non** : *la phrase contient-elle une allégation
environnementale ?* Notez aussi les deux phrases sur lesquelles vous avez hésité, et pourquoi.
Ne regardez la colonne `expert` qu'ensuite.

## Étape 5 — Autovérification

Répondez **par écrit** (rien n'est remis) :

1. Une API et une page web donnent la même information. Laquelle utilisez-vous, et pourquoi ?
2. À quoi sert le fichier `robots.txt` d'un site ? Est-il une loi ?
3. Vous et un·e collègue codez 100 phrases ; vous êtes d'accord sur 90. Est-ce un bon accord si
   95 phrases sur 100 sont des « non » évidents ?
4. Un modèle de langage vous rend une citation « tirée du texte ». Comment vérifiez-vous, en une
   ligne de Python, qu'elle s'y trouve vraiment ?

---

## L'IA générative pour préparer la séance

- « Explique-moi la différence entre une balise, un attribut et une classe en HTML, avec un
  exemple de six lignes. Puis pose-moi trois questions. »
- « Voici dix phrases et mon codage. Ne me donne pas le tien : demande-moi de justifier les trois
  qui te semblent les plus discutables. »
- « Donne-moi un exemple où deux codeurs sont d'accord 90 fois sur 100 et où leur kappa de Cohen
  est pourtant proche de zéro. »

> **Règle permanente du cours.** Chaque fois que l'IA intervient dans un travail remis, vous
> indiquez ce que vous lui avez demandé et ce que vous avez vérifié, et comment. À partir de
> cette séance, la règle vaut aussi quand l'IA est **votre instrument de mesure**.

[← Retour à la séance 06](../README.md)
