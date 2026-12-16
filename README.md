# MNGT 60439 — Données et stratégie : enjeux locaux et mondiaux

**HEC Montréal** · Russell Fralich, Marie-Ann Betschinger et Thierry Warin, PhD

> *Une manchette affirme que Tesla est bonne pour l'environnement, que l'Amérique crée plus de
> valeur que tout autre pays, que les fusions créent de la valeur. Que faudrait-il mesurer pour
> le savoir — et que les données ne permettront jamais de conclure ?*

Ce cours apprend à poser une question de stratégie à des données réelles, à y répondre avec
rigueur, et à dire honnêtement où s'arrête la réponse. La première séance pose le cadre
stratégique ; les séances 2 à 6 donnent les outils (Python) ; les séances 8 à 11 les mettent au
service de questions de recherche, à partir d'articles et d'études de cas ; les séances 7, 12
et 13 accompagnent le travail individuel des étudiant·es.

📖 **[Le livre du cours : *Données et stratégie avec Python*](https://warint.github.io/MNGT60439/livre/index.html)** ·
📋 **[Plan de cours](PLAN-DE-COURS.md)** · 📝 **[Évaluation](EVALUATION.md)** · 🗂️ **[Les données](data/README.md)**

---

## Les séances

Chaque séance a sa **fiche aide-mémoire Python** (PDF, `AIDE-MEMOIRE-PYTHON.pdf` dans le dossier
de la séance) : la mise en route, tout le code vu jusque-là et, pour les séances sans code, un
petit exemple qui va chercher des données pour la question de la séance.

Chaque séance suit **trois temps** : une **pré-séance** (lecture, installation, données,
autovérification), un **cours** (~90 min) et une **pratique** (~90 min).

| # | Séance | Question | Qui | Format |
|---|---|---|---|---|
| 01 | [Introduction à la stratégie](01-introduction-strategie/README.md) | Quelles questions un·e stratège se pose-t-il ? Cinq forces, PESTEL | Russell Fralich | Cadres |
| 02 | [Installer la plateforme](02-installer-la-plateforme/README.md) | Tesla est-elle plus rentable que Ford — et depuis quand ? | TW | Python |
| 03 | [Le DataFrame et l'importation des données](03-dataframe-et-import/README.md) | Quelles entreprises créent le plus de valeur — et d’où viennent les chiffres ? | TW | Python |
| 04 | [Manipuler et représenter les données](04-manipuler-et-representer/README.md) | Que dit la Bourse d’une acquisition, une fois le marché retiré ? | TW | Python |
| 05 | [Statistiques et régression](05-regression-et-panel/README.md) | Une entreprise est-elle plus rentable quand elle investit davantage en R-D ? | TW | Python |
| 06 | [Web scraping et analyse de textes par LLM](06-scraping-et-textes/README.md) | Quand une entreprise parle d’environnement, affirme-t-elle quelque chose ? | TW | Python |
| 07 | [Coaching : la proposition](07-coaching-proposition/README.md) | Votre question tient-elle debout, et votre plan est-il réalisable ? | Les trois | Tables de dix |
| 08 | [Fusions-acquisitions : acheter chez soi ou à l'étranger ?](08-cas-fusions-acquisitions/README.md) | Quelle prime faut-il s'attendre à payer, et comment les actionnaires risquent-ils de réagir ? | Marie-Ann Betschinger | Cas + partie appliquée |
| 09 | [Les alliances](09-cas-alliances/README.md) | Qui s'allie avec qui, pour faire quoi et sous quelle forme — participation au capital ou simple contrat ? | Marie-Ann Betschinger | Partie appliquée |
| 10 | [Groupes stratégiques](10-cas-groupes-strategiques/README.md) | Qui sont mes véritables concurrents ? | Russell Fralich | Partie appliquée |
| 11 | [Rémunération des dirigeants](11-cas-remuneration-dirigeants/README.md) | La rémunération des dirigeants influence-t-elle les choix stratégiques et la performance ? | Russell Fralich | Partie appliquée |
| 12 | [Coaching : le travail individuel](12-coaching-travail-individuel/README.md) | Vos résultats disent-ils ce que vous croyez ? | Les trois | Coaching |
| 13 | [Présentez votre travail en 200 secondes](13-presentations-orales/README.md) | Votre question, votre résultat et ses limites, sans diapositives | Les trois | Oraux |

Les dossiers 01 et 08 à 11 contiennent la même structure (pré-séance, cours, pratique), avec des
emplacements **à compléter** par les enseignant·es responsables.

**Évaluation en bref** — présentations de cas pratiques de 2 minutes par équipe de 3, aux
séances 2 à 6 et 8 à 11, les 6 meilleures notes comptant (30 %) ; travail individuel en deux
parties : proposition avant la séance 7 (20 %) et document de travail une semaine après la
séance 13 (40 %) ; oral de 200 secondes à la séance 13 (10 %). Détail : [`EVALUATION.md`](EVALUATION.md).

---

## Démarrer (étudiant·es)

1. Installez **Python 3.12 ou 3.13** et **VS Code** — voir la
   [pré-séance 02](02-installer-la-plateforme/00-pre-seance/README.md).
2. Téléchargez ce dépôt (**Code → Download ZIP**, ou `git clone https://github.com/warint/MNGT60439.git`), puis, dans le dossier :

```bash
python3 -m venv .venv                    # Windows : py -m venv .venv
source .venv/bin/activate                # Windows : .venv\Scripts\activate
python -m pip install -r requirements.txt
python 02-installer-la-plateforme/00-pre-seance/verifier_environnement.py
```

---

## Organisation du dépôt

```text
NN-nom-de-la-seance/
├── README.md                ← la page d'accueil de la séance
├── AIDE-MEMOIRE-PYTHON.pdf  ← la fiche aide-mémoire de la séance (cumulative)
├── 00-pre-seance/           ← lecture, installation, données, autovérification (+ diapositives)
├── 01-cours/                ← diapositives du cours (Quarto → reveal.js), code exécuté
└── 02-pratique/             ← diapositives de l'atelier + starter/ (script de départ)
book/                        ← le livre (Quarto book), un chapitre par séance Python
data/                        ← données réelles du cours (SEC EDGAR, Banque mondiale) + SQLite
docs/                        ← le site rendu : diapositives et livre (GitHub Pages)
scripts/                     ← construction des données et rendu
slides/                      ← thème des diapositives et style des graphiques
```

## Construire (enseignant·es)

```bash
source .venv/bin/activate
python -m ipykernel install --user --name mngt60439      # une fois : le noyau des diapositives
scripts/render.sh            # toutes les diapositives et le livre → docs/
scripts/render.sh livre      # le livre seulement
scripts/render.sh fiches     # les fiches aide-mémoire Python (PDF), une par séance
scripts/render.sh 03         # les diapositives de la séance 03 seulement (02 à 06)
python scripts/build_course_data.py   # reconstruire data/ depuis la SEC et la Banque mondiale
```

Exige [Quarto](https://quarto.org) ≥ 1.5 et, pour le PDF du livre, une distribution LaTeX avec
`xelatex`.

---

## Licences

Textes, diapositives et code : © Thierry Warin — licence à préciser. Données : voir [`data/README.md`](data/README.md) (SEC EDGAR — domaine public ;
Banque mondiale — CC BY 4.0).
