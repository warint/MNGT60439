# Séance 03 — Cours (première moitié, ~90 min)

> **Diapositives :** [`MNGT60439-S03-Cours.qmd`](MNGT60439-S03-Cours.qmd) ·
> version rendue : [`docs/seance-03-cours.html`](https://warint.github.io/MNGT60439/seance-03-cours.html)

## La question

> **Quelles entreprises créent le plus de valeur — et d'où viennent les chiffres ?**

La première partie montre qu'il n'y a pas une réponse mais quatre (résultat net, marge nette,
ROA, ROE) et donne les outils pandas pour les calculer. La seconde quitte le fichier fourni : elle
fait venir les données d'un CSV, d'une URL, d'une API, d'une base SQL et de WRDS.

## Déroulement

| Bloc | Contenu | Outils | Durée |
|---|---|---|---|
| 1 | « Créer de la valeur » : quatre mesures | — | 5 min |
| 2 | Lire un DataFrame | `Series`, `dtypes`, `shape`, `info` | 5 min |
| 3 | Sélectionner, filtrer, trier | `[]`, `[[ ]]`, `.loc`, `.iloc`, masques, `isin`, `between`, `query`, `nlargest` | 12 min |
| 4 | Créer des colonnes ; le ROE qui ment ; pandas 3 | division de colonnes, copie à l'écriture | 10 min |
| 5 | Résumer par groupe ; les manquants | `groupby().agg()`, `isna` | 8 min |
| 6 | CSV, URL, cache, paquets | `read_csv` (`sep`, `decimal`, `encoding`, `usecols`), le cache `if fichier.exists()`, `yfinance` | 12 min |
| 7 | Interroger une API | `requests.get`, `params`, `headers`, statut, JSON, pagination, limites de débit, clés | 15 min |
| 8 | SQL | `sqlite3`, `pd.read_sql`, `GROUP BY`, `JOIN`, `params`, DuckDB | 8 min |
| 9 | **WRDS** | `wrds.Connection`, `.pgpass`, `list_libraries`, `describe_table`, `raw_sql` ; `comp.funda`, `crsp.msf` | 12 min |
| 10 | Documenter | parquet ou CSV, fiche de provenance | 3 min |

## Quatre choses à retenir

1. **Vérifiez la forme** d'un résultat après chaque opération : un filtre vide, un import à une
   seule colonne ne lèvent pas d'erreur.
2. **Regardez le dénominateur** avant d'interpréter un ratio, et lisez une valeur manquante comme
   une information sur la source.
3. **Téléchargez une fois**, relisez en local ; clés, mots de passe et courriels vivent hors du code.
4. **Chaque chiffre a une provenance** : producteur, accès, date, unité, licence. Les données WRDS
   ne se redistribuent pas — on remet le code qui les obtient.

## Rendre les diapositives

```bash
scripts/render.sh 03
```

Le code s'exécute depuis la **racine du dépôt**. Le rendu télécharge les sources une seule fois
dans `data/cache/`. Les blocs WRDS ne sont pas exécutés (`eval: false`) : ils exigent un compte.

---

[← Retour à la séance 03](../README.md)
