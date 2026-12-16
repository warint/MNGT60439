# Plan de cours — MNGT 60439

## Données et stratégie : enjeux locaux et mondiaux

**HEC Montréal** · Russell Fralich, Marie-Ann Betschinger et Thierry Warin, PhD · *Version de travail — pour discussion*

---

## 1. Description

Les décisions stratégiques s'appuient de plus en plus sur des données : rendement d'une
acquisition, positionnement face aux concurrents, performance environnementale, attractivité
d'un pays pour l'investissement. Ce cours apprend à transformer une question de stratégie en
question mesurable, à réunir et analyser les données qui y répondent, et à dire honnêtement
ce qu'une analyse fondée sur les données permet — et ne permet pas — de conclure.

Le cours se déroule en quatre temps :

1. **Le cadre (séance 1, Russell Fralich).** Une introduction à la stratégie : cinq forces de
   Porter, PESTEL et les cadres qui fournissent les questions.
2. **Les outils (séances 2 à 6, Thierry Warin).** Python sur des données réelles : installer la
   plateforme ; manipuler un tableau de données et importer (CSV, URL, paquets, API, WRDS, bases
   de données) ; transformer et représenter, estimer un modèle de marché et des rendements
   anormaux ; tester et régresser, jusqu'aux données de panel et aux effets fixes ; collecter
   des textes par web scraping et les analyser avec un modèle de langage (LLM).
3. **Les questions (séances 8 à 11, Marie-Ann Betschinger et Russell Fralich).** Articles de
   recherche et études de cas (Harvard Business Publishing, Ivey Publishing, dépôts de
   recherche) : fusions-acquisitions, alliances, groupes stratégiques, rémunération des dirigeants.
4. **Le travail individuel (séances 7, 12 et 13, les trois enseignant·es).** Coaching sur la
   proposition (séance 7), coaching sur le travail (séance 12), présentation orale de
   200 secondes sans diapositives (séance 13).

## 2. Objectifs d'apprentissage

À la fin du cours, l'étudiant·e sera capable de :

- mobiliser les cadres d'analyse stratégique (cinq forces, PESTEL) pour formuler une question
  de recherche et la justifier ;
- identifier, importer et documenter les données pertinentes ;
- nettoyer, joindre et transformer ces données avec Python ;
- les représenter graphiquement de manière juste et lisible ;
- interroger une API et une base de données de recherche (WRDS), et collecter des textes sur le web
  dans le respect des règles ;
- estimer un modèle de marché et des rendements anormaux autour d'un événement ;
- appliquer et interpréter des statistiques descriptives, des tests et des régressions, y compris
  sur données de panel avec effets fixes ;
- mesurer par le texte, à l'aide d'un modèle de langage, et valider cette mesure ;
- s'appuyer sur un article modèle pour construire une démarche empirique ;
- communiquer ses résultats à un public professionnel, limites comprises ;
- utiliser l'IA générative de manière transparente et vérifiée.

## 3. Calendrier

| # | Séance | Enseignant·e | Méthodes / format | Lecture principale |
|---|---|---|---|---|
| 01 | Introduction à la stratégie | RF | Cinq forces de Porter, PESTEL ; formation des équipes | Porter (2008) |
| 02 | Installer la plateforme | TW | Python, VS Code, environnement virtuel ; premier DataFrame | Miller (2007) |
| 03 | Le DataFrame et l'importation des données | TW | Sélection, filtres, `groupby` ; CSV, Excel, URL, paquets, **API**, **WRDS**, SQL | McKinney (2022), ch. 5 et 6 |
| 04 | Manipuler et représenter les données | TW | Nettoyage, jointures, remodelage ; galerie PyStatlas ; **modèle de marché et rendements anormaux** | Wickham (2014) ; Anscombe (1973) ; MacKinlay (1997) |
| 05 | Statistiques et régression | TW | Intervalles de confiance, tests, corrélation, MCO ; **données de panel et effets fixes** | Wasserstein et Lazar (2016) ; Miller et Bamberger (2016) |
| 06 | Web scraping et analyse de textes par LLM | TW | `requests`, BeautifulSoup, règles d'accès ; classer et extraire avec un modèle de langage ; valider | *voir le chapitre 6 du livre* |
| 07 | Coaching : la proposition | RF, MAB, TW | Tables de dix étudiant·es, un·e enseignant·e par table | — |
| 08 | Fusions-acquisitions : acheter chez soi ou à l'étranger ? Primes payées et création de valeur pour les actionnaires | MAB | Prime payée et étude d'événement sur un échantillon (SDC/LSEG, CRSP) ; test du RAC moyen ; régression | Moeller et Schlingemann (2005) |
| 09 | Les alliances | MAB | Description de bases d'annonces (SDC/LSEG, *Capital IQ – Key Developments*) ; participation au capital ou contrat | — |
| 10 | Groupes stratégiques : qui sont mes véritables concurrents ? | RF | Test de l'hypothèse des cinq forces ; analyse de grappes (Compustat – *Company Data*, *Segment Sales*) | Whittington et al., ch. 4 et 13 |
| 11 | Rémunération des dirigeants et décisions stratégiques | RF | Panel de PDG américains (Compustat – *Fundamentals Annual*, Execucomp) : effets fixes et aléatoires ; endogénéité | — |
| 12 | Coaching : le travail individuel | RF, MAB, TW | Résultats, méthode ; préparation de l'oral | — |
| 13 | Présentez votre travail en 200 secondes | RF, MAB, TW | 200 secondes par personne, sans diapositives | — |

RF : Russell Fralich · MAB : Marie-Ann Betschinger · TW : Thierry Warin. Dates, salles et ordre
des séances 8 à 11 : **à confirmer**.

## 4. Évaluation

| Niveau | Activité | Poids |
|---|---|---|
| Équipe de 3 | **Présentations de cas pratiques** : 2 minutes par équipe, à chaque séance de 2 à 6 et de 8 à 11 (pas aux séances 1, 7, 12 et 13) ; note de 3 (correct), 4 (très bon) ou 5 (excellent) ; **les 6 meilleures notes** sont retenues | 30 % |
| Individuel | **Travail, partie 1 — la proposition** : plan d'action, implémentation technique et analyse de faisabilité ; à remettre **avant la séance 7** (coaching) | 20 % |
| Individuel | **Travail, partie 2 — le document de travail**, avec son fichier de code Python ; à remettre **une semaine après la séance 13** | 40 % |
| Individuel | **Présentation orale** du travail : 200 secondes, sans PowerPoint (séance 13) | 10 % |
| | **Total** | **100 %** |

Le détail est dans [`EVALUATION.md`](EVALUATION.md).

## 5. IA générative

L'usage de l'IA générative est **permis et encouragé** pour expliquer du code, diagnostiquer une
erreur ou s'exercer. **Règle permanente :** chaque usage dans un travail remis est déclaré —
ce qui a été demandé, ce qui a été vérifié, et comment. Une affirmation non vérifiée d'un modèle
de langage a la valeur d'une affirmation non vérifiée d'un inconnu.

## 6. Fiches aide-mémoire

Chaque séance a sa fiche aide-mémoire Python en PDF (`AIDE-MEMOIRE-PYTHON.pdf` dans le dossier
de la séance) : la mise en route, tout le code vu jusqu'à cette séance et, pour les séances
sans code, un petit exemple qui va chercher des données pour la question de la séance.

## 7. Logiciels

Python 3.12 ou 3.13, VS Code (extensions Python et Jupyter), paquets listés dans
[`requirements.txt`](requirements.txt). Les séances 1 et 8 à 11 ne requièrent pas Python ; le travail
individuel, oui (fichier de code). L'accès à WRDS passe par l'abonnement de HEC Montréal.

## 8. Références

- Anscombe, F. J. (1973). Graphs in Statistical Analysis. *The American Statistician*, 27(1), 17–21. <https://doi.org/10.1080/00031305.1973.10478966>
- Bertrand, O., Betschinger, M.-A. et Settles, A. (2016). The relevance of political affinity for the initial acquisition premium in cross-border acquisitions. *Strategic Management Journal*, 37(10), 2071–2091. <https://doi.org/10.1002/smj.2438>
- Bosma, B. et van Witteloostuijn, A. (2024). Machine Learning in International Business. *Journal of International Business Studies*, 55(6), 676–702. <https://doi.org/10.1057/s41267-024-00687-6>
- Cleveland, W. S. et McGill, R. (1984). Graphical Perception. *Journal of the American Statistical Association*, 79(387), 531–554. <https://doi.org/10.1080/01621459.1984.10478080>
- Eccles, R. G., Lanes, K. L. et Wilson, T. C. (1999). Are You Paying Too Much for That Acquisition? *Harvard Business Review*, 77(4). <https://hbsp.harvard.edu/tu/b4fb13cc>
- Ertug, G., Cuypers, I. R. P., Dow, D. et Edman, J. (2024). The Effect of Nationalism on Governance Choices in Cross-Border Collaborations. *Journal of Management*, 50(7), 2597–2640. <https://doi.org/10.1177/01492063231172757>
- Fieberg, C., Lopatta, K., Tammen, T. et Tideman, S. A. (2021). Political affinity and investors' response to the acquisition premium in cross-border M&A transactions — A moderation analysis. *Strategic Management Journal*, 42(13), 2477–2492. <https://doi.org/10.1002/smj.3325>
- Fiegenbaum, A. et Thomas, H. (1990). Strategic groups and performance: The U.S. insurance industry, 1970–84. *Strategic Management Journal*, 11(3), 197–215. <https://doi.org/10.1002/smj.4250110303>
- Fralich, R. et Bitektine, A. (2020). “Invincibles” and “invisibles”: CEO status and the ‘Matthew effect’ in strategic decision-making. *Long Range Planning*, 53, 101887. <https://doi.org/10.1016/j.lrp.2019.05.007>
- Kengelbach, J. et al. (2023). *Bold Moves for Dealmakers in Volatile Markets*. 2023 M&A Report. Boston Consulting Group.
- Ketchen, D. J. et Shook, C. L. (1996). The application of cluster analysis in strategic management research: An analysis and critique. *Strategic Management Journal*, 17(6), 441–458. <https://doi.org/10.1002/(SICI)1097-0266(199606)17:6%3C441::AID-SMJ819%3E3.0.CO;2-G>
- MacKinlay, A. C. (1997). Event Studies in Economics and Finance. *Journal of Economic Literature*, 35(1), 13–39.
- McKinney, W. (2010). Data Structures for Statistical Computing in Python. *Proceedings of the 9th Python in Science Conference*, 56–61. <https://doi.org/10.25080/Majora-92bf1922-00a>
- McKinney, W. (2022). *Python for Data Analysis* (3ᵉ éd.). O'Reilly. Accès libre : <https://wesmckinney.com/book/>
- Miller, C. C. et Bamberger, P. (2016). Exploring Emergent and Poorly Understood Phenomena in the Strangest of Places. *Academy of Management Discoveries*, 2(4), 313–319. <https://doi.org/10.5465/amd.2016.0115>
- Miller, D. (2007). Paradigm Prison, or In Praise of Atheoretic Research. *Strategic Organization*, 5(2), 177–184. <https://doi.org/10.1177/1476127007077558>
- Moeller, S. B. et Schlingemann, F. P. (2005). Global diversification and bidder gains: A comparison between cross-border and domestic acquisitions. *Journal of Banking & Finance*, 29(3), 533–564. <https://www.sciencedirect.com/science/article/pii/S0378426604000470>
- Porter, M. E. (2008). The Five Competitive Forces That Shape Strategy. *Harvard Business Review*, 86(1), 78–93.
- Teodorescu, M. (2017). *Machine Learning Methods for Strategy Research*. Harvard Business School Research Paper No. 18-011.
- Wasserstein, R. L. et Lazar, N. A. (2016). The ASA Statement on p-Values. *The American Statistician*, 70(2), 129–133. <https://doi.org/10.1080/00031305.2016.1154108>
- Whittington, R. et al. *Stratégique*. Pearson. Chapitre 4 : L'analyse de l'industrie ; chapitre 13 : L'évaluation des stratégies ; chapitre sur les fusions, acquisitions et partenariats.
- Wickham, H. (2014). Tidy Data. *Journal of Statistical Software*, 59(10), 1–23. <https://doi.org/10.18637/jss.v059.i10>
- Wiedemann, M., zu Knyphausen-Aufseß, D. et Ippendorf, N. (2025). Revisiting Shimizu et al. (2004): What do we know and what should we know about cross-border mergers and acquisitions? *Review of Managerial Science*, 19(8), 2373–2421. <https://doi.org/10.1007/s11846-024-00813-6>
