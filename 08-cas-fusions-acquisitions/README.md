# Séance 08 — Fusions-acquisitions : acheter au pays ou à l'étranger ?

> **Quand une entreprise américaine achète à l'étranger plutôt qu'aux États-Unis, ses actionnaires y gagnent-ils autant ?**

> 📄 **[Aide-mémoire Python de la séance](https://warint.github.io/MNGT60439/aide-memoire-08.pdf)** (PDF) — source : [`AIDE-MEMOIRE-PYTHON.qmd`](AIDE-MEMOIRE-PYTHON.qmd)

**Date : à confirmer** · durée 3 h · Marie-Ann Betschinger

MNGT 60439 — Données et stratégie : enjeux locaux et mondiaux

---

## Le cas

On part de quatre F&A récentes d'un même secteur, toutes réalisées par des acquéreurs
américains : deux cibles sont à l'étranger, deux aux États-Unis, et la Bourse n'a pas réagi de
la même façon à chacune. Un scénario d'une page vous place dans l'**équipe de développement
corporatif** d'une entreprise fictive, cotée, qui hésite entre une cible domestique et une cible
étrangère. Votre mission : **dépasser ces anecdotes à l'aide des données**.

## Objectifs

À la fin de la séance, vous saurez :

- dire ce que contiennent les bases de données de F&A (SDC/LSEG, Orbis M&A) et de cours
  boursiers (CRSP, par WRDS), et les **apparier** ;
- calculer les rendements anormaux cumulés (RAC, *CAR*) d'un échantillon d'opérations et tester
  le RAC moyen — toutes opérations, puis domestiques contre transfrontalières ;
- comparer les deux groupes par régression : d'abord seule (indicatrice « transfrontalière »),
  puis avec les caractéristiques de la transaction, de l'acquéreur et de la cible ;
- examiner un mécanisme — le **prix payé** — et dire si la pénalité liée à la frontière passe en
  partie par lui ;
- distinguer ce que les données disent, ce qu'elles ne disent pas, et ce qu'il faudrait pour
  aller plus loin.

## Thèmes

- Les bases de données : SDC/LSEG M&A, Orbis M&A ; CRSP par WRDS
- Du cas à l'échantillon : RAC par opération, RAC moyen, test
- F&A domestiques et transfrontalières : comparaison de moyennes, puis régression
- Le prix payé comme mécanisme : deux régressions à comparer
- Les limites des rendements anormaux : la perception des actionnaires n'est pas la performance

## Déroulement

| Temps | Quand | Quoi | Où |
|---|---|---|---|
| **Pré-séance** | Avant le cours | Lire le scénario ; revoir le modèle de marché (séance 4) ; préparer les questions | [`00-pre-seance/`](00-pre-seance/README.md) |
| **Cours** (~90 min) | En classe | Le cas, les quatre opérations, les bases de données, la démarche | [`01-cours/`](01-cours/README.md) |
| **Pratique** (~90 min) | En classe | Partie appliquée en Python, en équipes de trois ; présentations ; débat | [`02-pratique/`](02-pratique/README.md) |

## Présentation de cas pratique

En fin de pratique, chaque **équipe de trois** présente sa recommandation en **deux minutes**.
Note de 3 (correct), 4 (très bon) ou 5 (excellent) ; les six meilleures notes de la session
comptent pour 30 % — voir [`EVALUATION.md`](../EVALUATION.md).

## Références clés

- MacKinlay, A. C. (1997). Event Studies in Economics and Finance. *Journal of Economic Literature*, 35(1), 13–39.
- *Article de recherche sur les F&A transfrontalières — à compléter.*

## Lien avec les séances Python

La séance repose sur ce qui a été fait avant : la séance 03 a interrogé WRDS, d'où vient CRSP ;
la séance 04 a estimé un modèle de marché et calculé les rendements anormaux, simples et
cumulés, autour de l'annonce Microsoft–Activision — l'étude d'événement, sur une seule
opération ; la séance 05 a donné les tests et la régression qui permettent de passer à un
échantillon. Ici, les données de F&A et de CRSP sont **déjà téléchargées** : il reste à les
mettre ensemble.

## Montrer les résultats : la galerie PyStatlas

> Proposition de l'équipe Python, à reprendre librement par l'enseignant·e. Les graphiques se
> construisent comme aux séances 4 et 5 : trouver le graphique, copier le script, remplacer les
> données, réécrire les textes.

| Question du cas | Graphique de la galerie | L'exemple de la galerie (à remplacer par vos opérations) |
|---|---|---|
| Comment se répartissent les RAC des acquéreurs autour de l'annonce ? | [Histogramme avec densité](https://warint.github.io/pystatlas/fr/distributions/histogram-density/) | fécondité des pays en 2011 |
| Les RAC des opérations domestiques et transfrontalières diffèrent-ils ? | [Nuage de pluie](https://warint.github.io/pystatlas/fr/distributions/raincloud/) ou [graphique d'estimation](https://warint.github.io/pystatlas/fr/group-comparisons/estimation-plot/) | durée au pouvoir selon le régime ; criminalité des États pauvres et moins pauvres |
| Le RAC moyen est-il différent de zéro, et avec quelle précision ? | [Distribution bootstrap](https://warint.github.io/pystatlas/fr/inference-uncertainty/bootstrap-distribution/) | corrélation criminalité–familles monoparentales |
| Quelle part des opérations crée de la valeur (RAC > 0), selon que la cible est au pays ou à l'étranger ? | [Proportions avec intervalles de confiance](https://warint.github.io/pystatlas/fr/proportions-surveys/proportions-with-ci/) | enquête Redbook de 1974 |
| Que devient le coefficient « transfrontalière » quand on ajoute les contrôles, puis le prix payé ? | [Graphique de coefficients](https://warint.github.io/pystatlas/fr/regression-models/coefficient-plot/) | ce qui prédit la criminalité violente des États |

Points de vigilance propres aux F&A, à rappeler en montrant ces graphiques : les opérations d'une
même année ne sont pas indépendantes (chocs de marché communs), la fenêtre d'événement se fixe
**avant** de regarder les résultats, et un RAC moyen proche de zéro peut cacher une forte
dispersion — d'où l'intérêt des graphiques qui montrent chaque opération.

Références des données des exemples : [Sources des données](https://warint.github.io/pystatlas/fr/about.html#data).

---

[← Séance précédente](../07-coaching-proposition/README.md) · [Séance suivante →](../09-cas-alliances/README.md)
