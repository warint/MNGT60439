"""Écrit une fiche aide-mémoire Python, en PDF, pour chaque séance.

    python scripts/build_cheatsheets.py              # toutes les séances
    python scripts/build_cheatsheets.py 03           # une séance
    python scripts/build_cheatsheets.py --no-render  # écrit les .qmd, sans LaTeX
    python scripts/build_cheatsheets.py --verifier   # exécute les exemples exécutables

Chaque dossier de séance reçoit `AIDE-MEMOIRE-PYTHON.qmd` et `.pdf` ; le PDF est copié dans
`docs/aide-memoire-NN.pdf`, que la page d'accueil du site et le README de la séance lient.

Ce que contient une fiche
-------------------------
1. **Démarrer Python dans VS Code** — l'environnement, un nouveau fichier, l'exécuter. Trois
   plateformes, toujours.
2. **Les quatre gestes** — construire un DataFrame, regarder ce qu'il contient, lire un
   fichier, écrire un CSV. Les mêmes sur chaque fiche.
3. **Installer un paquet manquant.**
4. **Ce que vous avez appris jusqu'ici** — tout ce qui a été enseigné jusqu'à cette séance
   comprise, séance par séance, avec une ligne exécutable pour chaque nom.
5. **Obtenir les données de la séance** — pour les séances sans code (1, 7 à 13) : un petit
   exemple qui va chercher des données utiles à la question de la séance.
6. **Paquets et fonctions, séance par séance** — un tableau cumulatif : chaque paquet, et les
   fonctions apprises à chaque séance jusqu'à celle de la fiche.

Le contenu vit dans `aide_memoire_contenu.py` : APPRIS (séances Python), DONNEES (séances
sans code) et FONCTIONS (le tableau de fin de fiche). Modifiez ce fichier-là, jamais les .qmd produits.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from aide_memoire_contenu import APPRIS, DONNEES, FONCTIONS, SEANCES  # noqa: E402

FICHIER = "AIDE-MEMOIRE-PYTHON"

PREAMBULE = r"""\usepackage{titling}
\usepackage{xcolor}
\definecolor{accent}{HTML}{E3120B}
\definecolor{ink}{HTML}{222222}
\definecolor{muted}{HTML}{6B6B67}

% Un bloc de titre modeste : la fiche est une référence, pas un article.
\pretitle{\begin{flushleft}\large\bfseries\color{ink}}
\posttitle{\end{flushleft}\vspace{-0.6em}%
  {\color{accent}\rule{3.2em}{2pt}}\vspace{0.4em}}
\preauthor{\begin{flushleft}\footnotesize\color{muted}}
\postauthor{\end{flushleft}}
\predate{\begin{flushleft}\footnotesize\color{muted}}
\postdate{\end{flushleft}}
\setlength{\droptitle}{-3.2em}

\usepackage{titlesec}
\titlespacing*{\section}{0pt}{1.1em}{0.35em}
\titlespacing*{\subsection}{0pt}{0.8em}{0.25em}
\titleformat{\section}{\normalsize\bfseries\color{ink}}{}{0pt}{}
\titleformat{\subsection}{\small\bfseries\color{accent}}{}{0pt}{}

% Une ligne de code plus large que la page se replie au lieu de sortir de la marge.
\usepackage{fvextra}
\DefineVerbatimEnvironment{Highlighting}{Verbatim}{breaklines,breakanywhere,commandchars=\\\{\}}
"""

DEMARRER = r"""## Démarrer Python dans VS Code

Ouvrez le dossier du cours une fois — **Fichier > Ouvrir le dossier**, puis choisissez le dépôt.
Tout ce qui suit suppose que vous y êtes.

Ouvrez un terminal avec **Affichage > Terminal** (`Ctrl` + `` ` `` sous Windows et Linux,
`Cmd` + `` ` `` sous macOS). Créez l'environnement, la première fois seulement :

```bash
python3 -m venv .venv      # macOS et Linux
py -m venv .venv           # Windows (PowerShell)
```

Puis activez-le — **chaque fois que vous ouvrez un nouveau terminal** :

```bash
source .venv/bin/activate  # macOS et Linux
.venv\Scripts\activate     # Windows (PowerShell)
```

`(.venv)` apparaît au début de l'invite. Sinon, rien de ce qui suit ne trouvera pandas.
Installez les paquets une fois, l'environnement activé :

```bash
python -m pip install -r requirements.txt
```

Enfin, dites à l'éditeur quel Python utiliser : `Ctrl`/`Cmd` + `Maj` + `P`, tapez
**Python : Sélectionner l'interpréteur**, et choisissez celui de `.venv`.

## Un nouveau fichier, et l'exécuter

**Fichier > Nouveau fichier**, enregistré avec l'extension `.py` — `seanceNUM.py`, par exemple,
à la racine du dépôt (le dossier qui contient `data/`). Écrivez, enregistrez, puis dans le
terminal :

```bash
python seanceNUM.py     # macOS, Linux et Windows, dans .venv
```

Dans l'environnement, la commande est `python` sur les trois plateformes. Dans VS Code, chaque
bloc qui commence par `# %%` s'exécute aussi avec `Maj` + `Entrée`.

## Les quatre gestes

```python
import pandas as pd

# 1 - construire un DataFrame
df = pd.DataFrame({"entreprise": ["Tesla", "Ford", "GM"],
                   "chiffre_affaires": [96_773, 176_191, 157_658]})   # M$, 2023

# 2 - regarder ce qu'il contient
df.head()          # les cinq premières lignes
df.shape           # (lignes, colonnes)
df.dtypes          # le type de chaque colonne
df.info()          # types, et nombre de valeurs manquantes
df.describe()      # effectif, moyenne, écart-type et quartiles

# 3 - lire un fichier
entreprises = pd.read_csv("data/entreprises.csv")   # 32 entreprises x 2010-2024 (SEC EDGAR)
pays = pd.read_csv("data/pays.csv")                 # 217 pays x 2000-2023 (Banque mondiale)
# df = pd.read_excel("fichier.xlsx")                # exige openpyxl - voir plus bas

# 4 - écrire un CSV
df.to_csv("sorties/resultat.csv", index=False)   # index=False, sinon une colonne parasite
```

## Installer un paquet manquant

Tout ce que le cours demande est dans `requirements.txt`. Devant un `ModuleNotFoundError`,
installez le paquet **dans l'environnement** — jamais en dehors :

```bash
python -m pip install openpyxl               # un paquet, par son nom
python -m pip install -r requirements.txt    # ou toute la liste du cours
python -m pip show openpyxl                  # nom, version, emplacement - ou rien
```

L'invite doit afficher `(.venv)` **d'abord**. N'utilisez ni `pip3` ni `sudo`.
"""


def bloc_appris(num: str) -> str:
    """Tout ce qui a été enseigné jusqu'à cette séance comprise, séance par séance."""
    n = int(num)
    passees = [k for k in sorted(APPRIS) if int(k) <= n]
    if not passees:
        return ("## Ce que vous apprendrez\n\nLa séance 1 ne demande aucun code : Python commence à "
                "la séance 2. Les sections ci-dessus servent à préparer votre poste ; celle qui "
                "suit montre déjà ce que quelques lignes permettent.\n")
    dernier = passees[-1]
    out = ["## Ce que vous avez appris jusqu'ici\n",
           (f"Séances 2 à {int(dernier)}, dans l'ordre où vous les avez rencontrées. "
            if len(passees) > 1 else "La séance 2. ")
           + "Chaque ligne est écrite comme dans le cours, sur les données du cours.\n"]
    for k in passees:
        out.append(f"### Séance {int(k)} · {SEANCES[k]['court']}\n\n{APPRIS[k].strip()}\n")
    return "\n".join(out)


def bloc_fonctions(num: str) -> str:
    """Le tableau cumulatif : séance, paquet, fonctions nouvelles à cette séance."""
    vus, lignes = set(), []
    for k in sorted(FONCTIONS):
        if int(k) > int(num):
            break
        for paquet, noms in FONCTIONS[k]:
            nouveaux = [n for n in noms if (paquet, n) not in vus]
            vus.update((paquet, n) for n in nouveaux)
            if nouveaux:
                lignes.append(f"| {int(k)} | {paquet} | " + " · ".join(f"`{n}`" for n in nouveaux) + " |")
    if not lignes:
        return ""
    return ("\n## Paquets et fonctions, séance par séance\n\n"
            "Ce que vous avez appris, dans l'ordre où vous l'avez rencontré : une fonction n'apparaît "
            "qu'à la séance où elle est apparue la première fois. « (standard) » : livré avec Python, "
            "rien à installer ; les autres paquets sont dans `requirements.txt` (sauf `wrds`).\n\n"
            "| Séance | Paquet | Fonctions et méthodes |\n|:-:|:--|:--|\n"
            + "\n".join(lignes)
            + '\n\n: {tbl-colwidths="[9,21,70]"}\n')


def fiche(num: str) -> str:
    s = SEANCES[num]
    sans_code = num in DONNEES
    intro = "Tout ce qu'il faut taper, au même endroit."
    if sans_code:
        intro += (" Cette séance ne demande pas de code en classe ; la dernière section montre "
                  "comment aller chercher des données pour sa question.")
    donnees = f"\n{DONNEES[num].strip()}\n" if sans_code else ""
    entete = "\n".join("        " + ligne for ligne in PREAMBULE.splitlines())
    return f"""---
title: "Aide-mémoire Python"
subtitle: "MNGT 60439 · Séance {num} · {s['court']}"
author: "Thierry Warin, PhD · HEC Montréal"
lang: fr
format:
  pdf:
    documentclass: article
    geometry: [top=2cm, bottom=2cm, left=2.2cm, right=2.2cm]
    fontsize: 9pt
    linestretch: 1.05
    colorlinks: true
    linkcolor: accent
    urlcolor: accent
    highlight-style: github
    mainfont: "Helvetica Neue"
    monofont: "Menlo"
    monofontoptions: [Scale=0.85]
    include-in-header:
      text: |
{entete}
---

<!-- Produit par scripts/build_cheatsheets.py — modifiez scripts/aide_memoire_contenu.py. -->

{intro}

{DEMARRER.replace('NUM', num)}
{bloc_appris(num)}{donnees}{bloc_fonctions(num)}"""


# Interrupteurs de construction reproductible de TeX Live : une fiche inchangée se
# reconstruit à l'identique, au lieu de réécrire un binaire dans l'historique.
REPRODUCTIBLE = {"SOURCE_DATE_EPOCH": "1735689600", "FORCE_SOURCE_DATE": "1"}


def rendre(qmd: Path) -> bool:
    r = subprocess.run(["quarto", "render", qmd.name, "--to", "pdf"], cwd=qmd.parent,
                       capture_output=True, text=True, env={**os.environ, **REPRODUCTIBLE})
    if r.returncode:
        sys.stderr.write(r.stdout[-3000:] + r.stderr[-3000:])
    return r.returncode == 0


def blocs_python(texte: str) -> list[str]:
    """Les blocs ```python d'un texte Markdown."""
    blocs, courant, dedans = [], [], False
    for ligne in texte.splitlines():
        if ligne.startswith("```python"):
            dedans, courant = True, []
        elif ligne.startswith("```") and dedans:
            dedans = False
            blocs.append("\n".join(courant))
        elif dedans:
            courant.append(ligne)
    return blocs


def verifier_fonctions() -> int:
    """Chaque nom de FONCTIONS doit figurer dans le texte de sa séance (fiche 2 : avec DEMARRER)."""
    import re
    manquants = 0
    for num, paquets in FONCTIONS.items():
        texte = (DEMARRER if num == "02" else "") + APPRIS.get(num, "") + DONNEES.get(num, "")
        for paquet, noms in paquets:
            for nom in noms:
                if "(" not in nom and "." not in nom:
                    continue                      # une construction du langage, pas un nom
                ids = re.findall(r"[A-Za-z_][A-Za-z_0-9]*", re.sub(r"\(.*?\)|\[.*?\]", "", nom))
                if ids and ids[-1] not in texte:
                    print(f"  séance {num} : « {nom} » ({paquet}) introuvable dans le texte")
                    manquants += 1
    return manquants


def verifier(voulues: set[str] | None) -> int:
    """Exécute, depuis la racine, les blocs Python de chaque séance (réseau requis).

    Un bloc dont la première ligne contient « non exécuté » (WRDS, clé d'API) est sauté.
    Les blocs d'une même séance partagent leurs variables, comme dans un script.
    """
    echecs = verifier_fonctions()
    (ROOT / "sorties").mkdir(exist_ok=True)
    for num in sorted(SEANCES):
        if voulues and num not in voulues:
            continue
        texte = DEMARRER + APPRIS.get(num, "") + DONNEES.get(num, "")
        code = "\n\n".join(b for b in blocs_python(texte) if "non exécuté" not in b.split("\n", 1)[0])
        r = subprocess.run([sys.executable, "-c", "import matplotlib; matplotlib.use('Agg')\n" + code],
                           cwd=ROOT, capture_output=True, text=True)
        print(f"  séance {num} : {'ok' if r.returncode == 0 else 'ÉCHEC'}")
        if r.returncode:
            echecs += 1
            sys.stderr.write(r.stderr[-1500:] + "\n")
    return echecs


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    voulues = set(args) or None
    if "--verifier" in sys.argv:
        return 1 if verifier(voulues) else 0

    docs = ROOT / "docs"
    docs.mkdir(exist_ok=True)
    ecrites = echecs = 0
    for num in sorted(SEANCES):
        if voulues and num not in voulues:
            continue
        dossier = ROOT / SEANCES[num]["dossier"]
        qmd = dossier / f"{FICHIER}.qmd"
        qmd.write_text(fiche(num), encoding="utf-8")
        ecrites += 1
        if "--no-render" in sys.argv:
            print(f"  séance {num} : {qmd.relative_to(ROOT)}")
            continue
        ok = rendre(qmd)
        pdf = dossier / f"{FICHIER}.pdf"
        if ok and pdf.exists():
            shutil.copy2(pdf, docs / f"aide-memoire-{num}.pdf")
        taille = f"{pdf.stat().st_size / 1024:.0f} Ko" if pdf.exists() else "—"
        print(f"  séance {num} : {'ok   ' if ok else 'ÉCHEC'} {taille}  {pdf.relative_to(ROOT)}")
        echecs += not ok
    print(f"\n{ecrites} fiche(s) écrite(s)" + (f", {echecs} en échec" if echecs else ""))
    return 1 if echecs else 0


if __name__ == "__main__":
    raise SystemExit(main())
