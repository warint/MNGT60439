# Séance 06 — Cours

> **[Ouvrir les diapositives](https://warint.github.io/MNGT60439/seance-06-cours.html)** · source :
> [`MNGT60439-S06-Cours.qmd`](MNGT60439-S06-Cours.qmd)

| Partie | Contenu |
|---|---|
| 1 | Les textes sont des données ; deux problèmes : collecter, mesurer |
| 2 | Collecter : API d'abord (la liste des dépôts d'Apple à la SEC), corpus publié ensuite, scraping en dernier |
| 3 | HTML en cinq minutes : balises, attributs, sélecteurs CSS ; `requests` et `BeautifulSoup` sur la galerie PyStatlas ; de la page au DataFrame ; pagination ; `pd.read_html` |
| 4 | Collecter poliment : `robots.txt`, conditions d'utilisation, droit d'auteur, renseignements personnels ; `User-Agent` déclaré (le `403` de la SEC) ; débit et cache ; du rapport 10-K aux paragraphes ; ce que compter des mots ne dit pas |
| 5 | D'un texte à une variable : ce que l'on demande à un LLM ; la consigne comme livre de codes ; le schéma de sortie (JSON) ; `classer(texte) -> dict` en version locale (Ollama) et en version API ; le cache des réponses |
| 6 | Valider contre 265 phrases codées par des experts : taux d'accord, tableau croisé, kappa de Cohen ; sensibilité à la consigne et au modèle ; extraits vérifiés |
| 7 | Reproductibilité (modèle, version, date, consigne, graine), coût, confidentialité, déclaration d'usage de l'IA |
| 8 | Utiliser une variable mesurée avec erreur : part mesurée et vraie part ; corrélation atténuée |
| 9 | Vers la proposition du travail individuel (avant la séance 7) |

Le code des diapositives est **exécuté** au rendu, sur les fichiers de
[`02-pratique/donnees/`](../02-pratique/donnees/README.md) : pages web enregistrées et réponses
réelles de deux modèles de langage. Aucun réseau ni clé d'API n'est nécessaire. Les blocs qui
téléchargent (`requests.get`) ou interrogent un modèle sont montrés sans être exécutés.

Rendu : `scripts/render.sh 06` (voir le [README principal](../../README.md)).

[← Retour à la séance 06](../README.md)
