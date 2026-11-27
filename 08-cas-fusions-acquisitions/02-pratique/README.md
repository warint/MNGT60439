# Séance 08 — Pratique

> ✏️ **À compléter par l'enseignante** : fichier de départ commenté et données.

**Question :** *Notre entreprise doit-elle craindre une « pénalité de la frontière » ?*

En **équipes de trois**. Un fichier Python commenté, que l'on peut suivre seul·e, guide chaque
étape (*à déposer dans `starter/`*, sur le modèle des séances 2 à 6 : cellules `# %%`, exécutées
une à une dans VS Code). Les données de F&A et de CRSP sont fournies **déjà téléchargées** dans
`donnees/` ; les mettre ensemble fait partie de l'exercice.

| Minutes | Étape |
|---|---|
| 00–15 | **Apparier** : les opérations (SDC/LSEG) et les rendements (CRSP) ; combien d'opérations survivent à la fusion des deux tables ? |
| 15–30 | **Calculer** les RAC de chaque acquéreur (modèle de marché, fenêtres fixées d'avance) |
| 30–40 | **Tester** le RAC moyen : toutes les opérations, puis domestiques contre transfrontalières |
| 40–55 | **Régresser** : le RAC sur l'indicatrice « transfrontalière », seule ; puis avec les caractéristiques de la transaction, de l'acquéreur et de la cible |
| 55–65 | **Le prix payé** : le prendre comme variable dépendante ; comparer les deux régressions — la pénalité liée à la frontière passe-t-elle en partie par le prix ? |
| 65–80 | **Présenter** : deux minutes par équipe, la recommandation à l'entreprise du scénario |
| 80–90 | **Débattre** : ce que les données disent, ce qu'elles ne disent pas, les prochaines étapes |

**La présentation de deux minutes** est celle de l'évaluation continue du cours : notée 3 (correct),
4 (très bon) ou 5 (excellent) ; les six meilleures notes de la session comptent (30 %). Modalités :
[`EVALUATION.md`](../../EVALUATION.md).

### Le débat de clôture

- Ce que les données disent, et ce qu'elles ne disent pas.
- Les questions qu'on pourrait résoudre avec d'autres données — la variation entre pays, la
  variation dans le temps (avant l'administration Trump et maintenant) — ou sans données.
- Les limites des rendements anormaux : ils mesurent la **perception des actionnaires**, pas
  nécessairement la performance ; pourquoi il reste important de les analyser.

Pour montrer les résultats, voir la table « Montrer les résultats : la galerie PyStatlas » dans
le [README de la séance](../README.md#montrer-les-résultats--la-galerie-pystatlas).

[← Retour à la séance 08](../README.md)
