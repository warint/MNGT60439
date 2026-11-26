# Évaluation — MNGT 60439

**Données et stratégie : enjeux locaux et mondiaux** · HEC Montréal ·
Russell Fralich, Marie-Ann Betschinger et Thierry Warin · *Version de travail — pour discussion*

| Activité | Niveau | Quand | Poids |
|---|---|---|---:|
| [Présentations de cas pratiques](#les-présentations-de-cas-pratiques-30-) (2 minutes ; les 6 meilleures notes) | Équipe de 3 | Séances 2 à 6 et 8 à 11 | 30 % |
| [Travail, partie 1 — la proposition](#partie-1--la-proposition-20-) | Individuel | Avant la séance 7 | 20 % |
| [Travail, partie 2 — le document de travail](#partie-2--le-document-de-travail-40-) | Individuel | Une semaine après la séance 13 | 40 % |
| [Présentation orale](#la-présentation-orale-10-) (200 secondes, sans diapositives) | Individuel | Séance 13 | 10 % |
| **Total** | | | **100 %** |

---

## Les présentations de cas pratiques (30 %)

À chaque séance **à partir de la séance 2**, sauf aux séances 7, 12 et 13, chaque **équipe de
trois** présente le cas pratique de la séance en **deux minutes**.

- **Séances 2 à 6** (Python) : le résultat de la pratique — le chiffre ou le graphique obtenu,
  et ce qu'il ne permet pas de conclure.
- **Séances 8 à 11** (articles et cas) : l'analyse du cas par l'équipe.

Cela fait **neuf** occasions. Chaque présentation reçoit une note sur 5 :

| Note | Appréciation |
|---:|---|
| **5** | Excellent |
| **4** | Très bon |
| **3** | Correct |

*Barème donné à titre indicatif ; une équipe qui ne présente pas n'a pas de note pour la séance.*

**Les six meilleures notes** de l'équipe sur l'ensemble des séances sont retenues : 6 × 5 = 30
points, soit **30 %** de la note finale. Trois séances peuvent donc être manquées ou moins
réussies sans conséquence.

Deux minutes, c'est court : un message, un appui (chiffre ou graphique), une limite. Les
équipes sont formées à la séance 1 et restent les mêmes pendant la session.

---

## Le travail individuel (60 %)

Un travail de recherche appliquée, individuel, sur une question de stratégie de votre choix,
traitée avec des données. Il se fait en deux parties.

### Partie 1 — la proposition (20 %)

**À remettre avant la séance 7** (ZoneCours ; date et heure à confirmer). Elle est discutée à la
séance 7, séance de coaching par tables de dix étudiant·es, chacune avec un·e enseignant·e
(Russell Fralich, Marie-Ann Betschinger, Thierry Warin).

| | Élément | Précisions |
|---|---|---|
| **1** | **Plan d'action** | La question de recherche (une phrase, qui peut être fausse) et pourquoi elle compte pour un·e dirigeant·e ; le cadre stratégique mobilisé (séance 1) ; l'article modèle dont vous reprenez la démarche ; les étapes et leur calendrier jusqu'à la remise. |
| **2** | **Implémentation technique** | Les sources de données (fichier, API, WRDS, web scraping) et comment vous y accédez ; les variables et leur mesure ; la méthode (statistiques descriptives, modèle de marché et rendements anormaux, régression, panel avec effets fixes, analyse de textes par LLM) ; un premier script Python qui importe au moins une partie des données. |
| **3** | **Analyse de faisabilité** | Ce qui est déjà acquis et ce qui ne l'est pas ; les risques (accès, couverture, qualité des données, temps de calcul, coût d'une API) ; le plan B pour le risque principal ; ce que le travail ne pourra pas conclure, même s'il réussit. |

*Format, longueur et grille détaillée : à confirmer par l'équipe enseignante.*

### Partie 2 — le document de travail (40 %)

**À remettre une semaine après la séance 13** (ZoneCours). Il est préparé avec la séance 12
(coaching sur le travail individuel) et présenté oralement à la séance 13.

Le document de travail (*working paper*) contient : la question et sa pertinence, une brève
revue de la littérature et l'article modèle, les données et leur préparation, la méthode, les
résultats, la discussion — limites comprises — et la pertinence pratique. Il est accompagné
d'un **fichier de code Python** qui s'exécute de bout en bout et reproduit chaque tableau et
chaque graphique : un chiffre du document qui ne sort pas du code ne compte pas.

*Longueur, gabarit et grille détaillée : à confirmer par l'équipe enseignante.*

---

## La présentation orale (10 %)

À la séance 13, chaque étudiant·e présente son travail **en 200 secondes, sans PowerPoint** ni
autre support projeté : la question, ce qui a été fait, ce qui a été trouvé, ce que les données
ne permettent pas de conclure. Le temps est arrêté au signal.

---

## Règles communes

- **IA générative.** Permise et encouragée ; chaque usage dans un travail remis est déclaré :
  ce qui a été demandé, à quel outil, ce qui a été vérifié et comment. « Aucun usage » est une
  réponse acceptable.
- **Reproductibilité.** Le code s'exécute depuis la racine du dossier remis, sans chemin propre
  à votre ordinateur.
- **Clés et identifiants.** Une clé d'API ou un mot de passe WRDS se lit depuis une variable
  d'environnement et ne figure jamais dans un fichier remis.
- **Données.** Chaque source est citée, avec sa date de consultation et ses conditions
  d'utilisation ; le web scraping respecte les règles vues à la séance 6.
