# Séance 04 — Cours

> **[Ouvrir les diapositives](https://warint.github.io/MNGT60439/seance-04-cours.html)** · source :
> [`MNGT60439-S04-Cours.qmd`](MNGT60439-S04-Cours.qmd)

| Partie | Contenu |
|---|---|
| 1 | Deux questions de stratégie : les vrais concurrents ; la valeur des F&A |
| 2 | Nettoyer : noms, `.str`, `astype`, `pd.to_numeric(errors="coerce")`, doublons, valeurs manquantes (retirer, remplir, signaler) |
| 3 | Joindre et remodeler : `merge` (`how`, `validate`, `indicator`), `concat` ; données rangées (Wickham, 2014), `pivot`, `melt` |
| 4 | Agréger : `groupby().agg()` et `groupby().transform()` — l'écart au secteur |
| 5 | Représenter : Anscombe (1973), Cleveland et McGill (1984) ; la galerie PyStatlas, l'anatomie d'un script, les quatre gestes ; un nuage de pluie ; la grille de relecture |
| 6 | Le temps : décaler par entité ; des prix aux rendements |
| 7 | Le modèle de marché (MacKinlay, 1997) : fenêtre d'estimation et fenêtre d'événement, α et β par `np.polyfit`, rendement anormal, RAC ; comparaison avec le simple ajustement du marché (Microsoft–Activision, Pfizer–Seagen, Amazon–One Medical) |
| 8 | Les mises en garde : fenêtre fixée d'avance, événements confondants ; ce qui reste pour la séance 5 (test, régression) et le cas F&A de la séance 8 |

Le code des diapositives est **exécuté** au rendu : chaque sortie affichée vient des données du
cours. Les cours boursiers sont téléchargés une fois (Yahoo Finance, via `yfinance`) puis lus
dans `data/cache/`.

Rendu : `scripts/render.sh 04` (voir le [README principal](../../README.md)).

[← Retour à la séance 04](../README.md)
