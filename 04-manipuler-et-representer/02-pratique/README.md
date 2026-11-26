# Séance 04 — Pratique

> **[Ouvrir les diapositives](https://warint.github.io/MNGT60439/seance-04-pratique.html)** · source :
> [`MNGT60439-S04-Pratique.qmd`](MNGT60439-S04-Pratique.qmd)

**Question :** *Mon entreprise face à son secteur — et que dit la Bourse de neuf acquisitions,
une fois le marché retiré ?*

Fichier de départ : [`starter/seance04_atelier.py`](starter/seance04_atelier.py) — copiez-le
dans `sorties/` et travaillez dans votre copie. Données d'exercice :
[`donnees/annonces_fa.csv`](donnees/annonces_fa.csv) — neuf annonces d'acquisition réelles
(2022-2023), volontairement mal saisies (espaces, casse, virgules décimales, dates en texte,
`n.d.`, un doublon). Les dates et montants proviennent des communiqués des acquéreurs ;
vérifiez-en un vous-même.

| Minutes | Étape |
|---|---|
| 00–15 | Comparer votre entreprise à son secteur, la même année (`transform`, `agg`) |
| 15–30 | Nettoyer `annonces_fa.csv`, puis le joindre à `entreprises.csv` |
| 30–55 | Modèle de marché : fenêtre d'estimation, `np.polyfit`, rendements anormaux, RAC ; empiler avec `concat` ; comparer au simple ajustement du marché |
| 55–75 | Figure 1 — le modèle de marché d'une annonce, adaptée du *Nuage de points avec statistiques* de [PyStatlas](https://warint.github.io/pystatlas/fr/correlation/scatter-with-stats/) ; figure 2 — le RAC des neuf annonces |
| 75–80 | Ce que le calcul ne permet pas de conclure |
| 80–90 | **Présentations de cas pratique : deux minutes par équipe de trois** |

**Remise (ZoneCours) :** votre copie de `seance04_atelier.py`, `sorties/seance04_modele.png` et
`sorties/seance04_rac.png`.

**Présentation (2 minutes) :** un message, une figure, une limite. Note de 3 (correct),
4 (très bon) ou 5 (excellent) ; les six meilleures notes de la session comptent pour 30 % —
voir [`EVALUATION.md`](../../EVALUATION.md).

[← Retour à la séance 04](../README.md)
