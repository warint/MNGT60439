# Séance 08 — Fusions-acquisitions : acheter chez soi ou à l'étranger ? Primes payées et création de valeur pour les actionnaires

> **Quelle prime faut-il s'attendre à payer, et comment les actionnaires risquent-ils de réagir ?**

> 📄 **[Aide-mémoire Python de la séance](https://warint.github.io/MNGT60439/aide-memoire-08.pdf)** (PDF) — source : [`AIDE-MEMOIRE-PYTHON.qmd`](AIDE-MEMOIRE-PYTHON.qmd)

**Date : à confirmer** · durée 3 h · Marie-Ann Betschinger

MNGT 60439 — Données et stratégie : enjeux locaux et mondiaux

---

## Le cas

Un scénario d'une page vous place dans l'**équipe de développement corporatif** d'une entreprise
cotée fictive, qui hésite entre une cible nationale et une cible étrangère. La direction entend
des avis contradictoires. Votre mission : dépasser les intuitions et les anecdotes en
**s'appuyant sur les données** pour déterminer **quelle prime** l'entreprise devrait s'attendre
à payer, et **comment ses actionnaires risquent de réagir**.

## Objectifs

À la fin de la séance, vous saurez :

- dire ce que contiennent les bases de données de F&A (SDC/LSEG) et de cours boursiers (CRSP,
  par WRDS), et les **apparier** ;
- comparer les **primes payées** pour des cibles nationales et étrangères, d'abord par une
  comparaison de moyennes, puis par régression, avec les caractéristiques de la transaction, de
  l'acquéreur et de la cible ;
- calculer les rendements anormaux cumulés (RAC, *CAR*) d'un échantillon d'opérations, tester le
  RAC moyen et comparer les acquisitions nationales et transfrontalières ;
- examiner le lien entre la **prime payée** et la **réaction des actionnaires** de l'acquéreur ;
- distinguer ce que les données disent, ce qu'elles ne disent pas, et ce qu'il faudrait pour
  aller plus loin.

## Thèmes

- Les bases de données : SDC/LSEG ; CRSP par WRDS
- La prime payée : mesure, et comparaison entre cibles nationales et étrangères
- La création de valeur pour les actionnaires : RAC par opération, RAC moyen, test, régression
- De la prime à la réaction des actionnaires
- Les limites des rendements anormaux : la perception des actionnaires n'est pas la performance

## Déroulement

| Temps | Quand | Quoi | Où |
|---|---|---|---|
| **Pré-séance** | Avant le cours | Faire la lecture obligatoire ; lire le scénario ; revoir le modèle de marché (séance 4) ; préparer les questions | [`00-pre-seance/`](00-pre-seance/README.md) |
| **Cours** (~90 min) | En classe | Le scénario, les bases de données, la démarche | [`01-cours/`](01-cours/README.md) |
| **Pratique** (~90 min) | En classe | Partie appliquée en Python, en équipes de trois ; présentations ; débat | [`02-pratique/`](02-pratique/README.md) |

## Présentation de cas pratique

En fin de pratique, chaque **équipe de trois** présente sa recommandation en **deux minutes**.
Note de 3 (correct), 4 (très bon) ou 5 (excellent) ; les six meilleures notes de la session
comptent pour 30 % — voir [`EVALUATION.md`](../EVALUATION.md).

## Lectures

**Obligatoire**

- Moeller, S. B. et Schlingemann, F. P. (2005). Global diversification and bidder gains: A comparison between cross-border and domestic acquisitions. *Journal of Banking & Finance*, 29(3), 533–564. <https://www.sciencedirect.com/science/article/pii/S0378426604000470>

**Supplémentaires**

- Whittington, R. et al. *Stratégique*. Pearson. Chapitre sur les fusions, acquisitions et partenariats.
- Eccles, R. G., Lanes, K. L. et Wilson, T. C. (1999). Are You Paying Too Much for That Acquisition? *Harvard Business Review*, 77(4). <https://hbsp.harvard.edu/tu/b4fb13cc>
- Wiedemann, M., zu Knyphausen-Aufseß, D. et Ippendorf, N. (2025). Revisiting Shimizu et al. (2004): What do we know and what should we know about cross-border mergers and acquisitions? *Review of Managerial Science*, 19(8), 2373–2421. <https://doi.org/10.1007/s11846-024-00813-6> (disponible sur ZoneCours)
- Bertrand, O., Betschinger, M.-A. et Settles, A. (2016). The relevance of political affinity for the initial acquisition premium in cross-border acquisitions. *Strategic Management Journal*, 37(10), 2071–2091. <https://doi.org/10.1002/smj.2438>
- Fieberg, C., Lopatta, K., Tammen, T. et Tideman, S. A. (2021). Political affinity and investors' response to the acquisition premium in cross-border M&A transactions — A moderation analysis. *Strategic Management Journal*, 42(13), 2477–2492. <https://doi.org/10.1002/smj.3325>

## Lien avec les séances Python

La séance repose sur ce qui a été fait avant : la séance 03 a interrogé WRDS, d'où vient CRSP ;
la séance 04 a estimé un modèle de marché et calculé les rendements anormaux, simples et
cumulés, autour de l'annonce Microsoft–Activision — l'étude d'événement, sur une seule
opération (méthode : MacKinlay, 1997) ; la séance 05 a donné les tests et la régression qui permettent de passer à un
échantillon. Ici, les données de F&A et de CRSP sont **déjà téléchargées** : il reste à les
mettre ensemble.

## Montrer les résultats : la galerie PyStatlas

> Proposition de l'équipe Python, à reprendre librement par l'enseignant·e. Les graphiques se
> construisent comme aux séances 4 et 5 : trouver le graphique, copier le script, remplacer les
> données, réécrire les textes.

| Question du cas | Graphique de la galerie | L'exemple de la galerie (à remplacer par vos opérations) |
|---|---|---|
| Les primes payées diffèrent-elles selon que la cible est nationale ou étrangère ? | [Nuage de pluie](https://warint.github.io/pystatlas/fr/distributions/raincloud/) | durée au pouvoir selon le régime |
| Comment se répartissent les RAC des acquéreurs autour de l'annonce ? | [Histogramme avec densité](https://warint.github.io/pystatlas/fr/distributions/histogram-density/) | fécondité des pays en 2011 |
| Les RAC des opérations nationales et transfrontalières diffèrent-ils ? | [Nuage de pluie](https://warint.github.io/pystatlas/fr/distributions/raincloud/) ou [graphique d'estimation](https://warint.github.io/pystatlas/fr/group-comparisons/estimation-plot/) | durée au pouvoir selon le régime ; criminalité des États pauvres et moins pauvres |
| Le RAC moyen est-il différent de zéro, et avec quelle précision ? | [Distribution bootstrap](https://warint.github.io/pystatlas/fr/inference-uncertainty/bootstrap-distribution/) | corrélation criminalité–familles monoparentales |
| Quelle part des opérations crée de la valeur (RAC > 0), selon que la cible est nationale ou étrangère ? | [Proportions avec intervalles de confiance](https://warint.github.io/pystatlas/fr/proportions-surveys/proportions-with-ci/) | enquête Redbook de 1974 |
| Que devient le coefficient « transfrontalière » quand on ajoute les contrôles, puis la prime payée ? | [Graphique de coefficients](https://warint.github.io/pystatlas/fr/regression-models/coefficient-plot/) | ce qui prédit la criminalité violente des États |

Points de vigilance propres aux F&A, à rappeler en montrant ces graphiques : les opérations d'une
même année ne sont pas indépendantes (chocs de marché communs), la fenêtre d'événement se fixe
**avant** de regarder les résultats, et un RAC moyen proche de zéro peut cacher une forte
dispersion — d'où l'intérêt des graphiques qui montrent chaque opération.

Références des données des exemples : [Sources des données](https://warint.github.io/pystatlas/fr/about.html#data).

---

[← Séance précédente](../07-coaching-proposition/README.md) · [Séance suivante →](../09-cas-alliances/README.md)
