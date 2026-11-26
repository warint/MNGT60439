# Séance 03 — Pré-séance

> **Diapositives :** [`MNGT60439-S03-Pre-Seance.qmd`](MNGT60439-S03-Pre-Seance.qmd) ·
> version rendue : [`docs/seance-03-pre-seance.html`](https://warint.github.io/MNGT60439/seance-03-pre-seance.html)

> Faites **les six étapes** avant le cours. Comptez environ 130 minutes — et faites l'étape 1
> **plusieurs jours à l'avance**.

| | Avant le cours | Durée | Sert, en pratique, à… |
|---|---|---|---|
| **1** | Demander votre compte **WRDS** | 10 min | Compustat et CRSP — l'approbation prend quelques jours |
| **2** | Lire McKinney (2022), chapitres 5 et 6 | 60 min | comprendre le DataFrame et le chargement des données |
| **3** | Revoir quatre ratios ; ouvrir `data/entreprises.csv` | 20 min | arriver en connaissant les données |
| **4** | Définir `SEC_USER_AGENT` ; certificats (macOS) | 10 min | l'API de la SEC ; lire une URL avec pandas |
| **5** | Installer `wrds` ; tester l'accès aux sources | 15 min | arriver avec un poste qui fonctionne |
| **6** | Autovérification | 15 min | savoir ce qui vous bloque |

---

## Étape 1 — Votre compte WRDS

*Wharton Research Data Services* donne accès à Compustat (états financiers) et à CRSP (cours et
rendements). HEC Montréal y est abonnée.

1. <https://wrds-www.wharton.upenn.edu/register/> — choisissez **HEC Montréal**, inscrivez-vous
   avec votre courriel **@hec.ca**.
2. La demande est approuvée par le représentant WRDS de l'École : comptez quelques jours.
3. À la première connexion, activez l'authentification à deux facteurs que WRDS demande.

## Étape 2 — Lire

**McKinney, W. (2022).** *Python for Data Analysis*, 3ᵉ éd., O'Reilly — en accès libre :
chapitre 5 (<https://wesmckinney.com/book/pandas-basics>) et chapitre 6
(<https://wesmckinney.com/book/accessing-data>).

Annotez : la différence entre une Series et un DataFrame ; le rôle de l'index ; trois options de
`read_csv` que vous ne connaissiez pas ; ce que renvoie une API web.

## Étape 3 — Quatre ratios, et les données

| Ratio | Formule |
|---|---|
| Marge nette | résultat net / chiffre d'affaires |
| ROA | résultat net / actifs totaux |
| ROE | résultat net / capitaux propres |
| Intensité R-D | dépenses de R-D / chiffre d'affaires |

À la racine du dépôt, `.venv` activé :

```python
import pandas as pd

entreprises = pd.read_csv("data/entreprises.csv")
print(entreprises.shape)          # (480, 12)
print(entreprises.head())
print(entreprises["secteur"].value_counts())
```

Notez trois observations (valeurs manquantes, unités, ce que représente une ligne). Puis ouvrez
`data/entreprises_fr.csv` dans un éditeur de texte. Dictionnaire : [`data/README.md`](../../data/README.md).

## Étape 4 — Identité SEC et certificats

```bash
# macOS / Linux : ajoutez à ~/.zshrc, puis rouvrez le terminal
export SEC_USER_AGENT="Prénom Nom prenom.nom@hec.ca"
# Windows (PowerShell), puis rouvrez le terminal
setx SEC_USER_AGENT "Prénom Nom prenom.nom@hec.ca"
```

Relancez VS Code ensuite. macOS : si `pd.read_csv("https://…")` échoue avec
`CERTIFICATE_VERIFY_FAILED`, Finder → Applications → Python 3.x → **`Install Certificates.command`**.

## Étape 5 — Le paquet `wrds`, et le test des sources

```bash
python -m pip install -r requirements.txt       # apporte psycopg2-binary et sqlalchemy
python -m pip install --no-deps wrds
python -c "import wrds, pandas; print(pandas.__version__)"     # doit afficher 3.x
```

> **N'oubliez pas `--no-deps`.** La version 3.5 du paquet `wrds` réclame pandas < 2.3 ; installée
> sans cette option, elle rétrograde le pandas 3 du cours.

Le bloc de la diapositive « Tester l'accès aux sources » doit afficher `True`, `200`, `200` et
`(5, 79)`. Sinon, apportez la sortie en classe.

## Étape 6 — Autovérification

1. `df["ventes"]` et `df[["ventes"]]` : quelle différence de type, et pourquoi ?
2. Pourquoi écrit-on `(a > 0) & (b < 5)` et non `a > 0 and b < 5` ?
3. Une entreprise a des capitaux propres négatifs et un profit positif. Que vaut son ROE ?
4. Walmart n'a aucune valeur dans la colonne `rd`. Doit-on la remplacer par 0 ?
5. Quel est le séparateur de colonnes de `data/entreprises_fr.csv` ? Le séparateur décimal ?
6. Que signifient les codes de statut `200`, `404`, `429` ?
7. Pourquoi une clé d'API ou un mot de passe ne s'écrivent-ils jamais dans un script versionné ?

> **Règle permanente du cours.** Chaque fois que l'IA intervient dans un travail remis, indiquez
> ce que vous lui avez demandé et ce que vous avez vérifié, et comment.

---

[← Retour à la séance 03](../README.md)
