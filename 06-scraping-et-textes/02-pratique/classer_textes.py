"""Séance 6 — Classer des phrases avec un LLM, et garder la trace de chaque réponse.

Le script lit donnees/allegations_env.csv (265 phrases de rapports d'entreprises, codées par des
experts), demande à un modèle de langage si chaque phrase contient une allégation
environnementale, et écrit les réponses dans donnees/classements_llm.csv.

Une réponse déjà présente dans le fichier n'est jamais redemandée : on peut interrompre et
reprendre, et la séance se déroule sans réseau ni clé.

Exécutez depuis la racine du dépôt :

    python 06-scraping-et-textes/02-pratique/classer_textes.py

Le code est écrit autour d'une seule fonction, classer(texte, consigne, modele) -> dict.
Deux versions interchangeables sont fournies : classer_local (Ollama, sur votre ordinateur)
et classer_api (API d'Anthropic, clé lue dans la variable d'environnement ANTHROPIC_API_KEY).
Pour un autre fournisseur, écrivez une troisième fonction de même signature.
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

import pandas as pd
import requests

DONNEES = Path("06-scraping-et-textes/02-pratique/donnees")
CACHE = DONNEES / "classements_llm.csv"

# --- 1. Ce que l'on demande : la consigne et le schéma de sortie --------------------------------

CONSIGNES = {
    # v0 et v1 : la question telle qu'on la poserait à un collègue, sans définition.
    # (Même texte ; seul l'ordre des champs du schéma de sortie diffère — voir SCHEMAS.)
    "v0": (
        "Voici une phrase tirée d'un rapport d'entreprise. "
        "Contient-elle une allégation environnementale ?\n\n"
        "Phrase : {texte}"
    ),
    "v1": (
        "Voici une phrase tirée d'un rapport d'entreprise. "
        "Contient-elle une allégation environnementale ?\n\n"
        "Phrase : {texte}"
    ),
    # v2 : la même question, avec la définition du livre de codes et trois règles de décision.
    "v2": (
        "Tu codes des phrases tirées de rapports d'entreprises pour une recherche sur "
        "l'écoblanchiment.\n\n"
        "Définition. Une allégation environnementale est une phrase par laquelle l'entreprise "
        "affirme ou laisse entendre que ses produits, ses services ou ses activités ont un effet "
        "positif sur l'environnement, ou lui nuisent moins que ceux des concurrents ou que par le "
        "passé.\n\n"
        "Règles.\n"
        "1. Mentionner un risque, une loi, une taxe ou un marché du carbone, sans dire ce que "
        "l'entreprise fait de bien, n'est PAS une allégation.\n"
        "2. Un résultat financier ou commercial, même dans un secteur « vert », n'est PAS une "
        "allégation.\n"
        "3. Dans le doute, réponds false.\n\n"
        "Rends `raison` (une phrase : pourquoi), `allegation` (true ou false) et `extrait` : les "
        "mots exacts de la phrase qui portent l'allégation, recopiés tels quels, sans les "
        "traduire ; chaîne vide si `allegation` est false.\n\n"
        "Phrase : {texte}"
    ),
}

# Le schéma de sortie. L'ordre des champs compte : le modèle écrit de gauche à droite.
# SCHEMA lui fait écrire sa raison AVANT son verdict ; SCHEMA_VERDICT_DABORD, l'inverse.
SCHEMA = {
    "type": "object",
    "properties": {
        "raison": {"type": "string"},
        "allegation": {"type": "boolean"},
        "extrait": {"type": "string"},
    },
    "required": ["raison", "allegation", "extrait"],
    "additionalProperties": False,
}
SCHEMA_VERDICT_DABORD = {
    "type": "object",
    "properties": {
        "allegation": {"type": "boolean"},
        "extrait": {"type": "string"},
    },
    "required": ["allegation", "extrait"],
    "additionalProperties": False,
}
SCHEMAS = {"v0": SCHEMA_VERDICT_DABORD, "v1": SCHEMA, "v2": SCHEMA}

# --- 2. Deux façons de poser la question : même entrée, même sortie -----------------------------

MODELES_LOCAUX = {                      # nom court (dans le cache) → nom du modèle dans Ollama
    "qwen3:4b": "qwen3:4b",
    "apertus-8b": "hf.co/unsloth/Apertus-8B-Instruct-2509-GGUF:Q4_K_M",
}


def classer_local(texte: str, consigne: str, modele: str) -> dict:
    """Un modèle ouvert, sur votre ordinateur, servi par Ollama (https://ollama.com)."""
    reponse = requests.post(
        "http://localhost:11434/api/chat",
        json={
            "model": MODELES_LOCAUX.get(modele, modele),
            "messages": [{"role": "user", "content": CONSIGNES[consigne].format(texte=texte)}],
            "format": SCHEMAS[consigne],                        # la sortie doit respecter le schéma
            "options": {"temperature": 0, "seed": 60439, "num_ctx": 2048, "num_predict": 300},
            "think": False,
            "stream": False,
        },
        timeout=300,
    )
    reponse.raise_for_status()
    try:
        return json.loads(reponse.json()["message"]["content"])
    except json.JSONDecodeError:                                # réponse coupée ou mal formée
        return {"raison": "", "allegation": None, "extrait": ""}


def classer_api(texte: str, consigne: str, modele: str = "claude-opus-5-5") -> dict:
    """Un modèle hébergé, par l'API d'Anthropic. Clé : variable d'environnement ANTHROPIC_API_KEY."""
    import anthropic

    client = anthropic.Anthropic()                              # lit la clé dans l'environnement
    reponse = client.messages.create(
        model=modele,
        max_tokens=2000,
        messages=[{"role": "user", "content": CONSIGNES[consigne].format(texte=texte)}],
        output_config={"effort": "low", "format": {"type": "json_schema", "schema": SCHEMAS[consigne]}},
    )
    if reponse.stop_reason == "refusal":                        # le modèle a décliné : pas de réponse
        return {"raison": "", "allegation": None, "extrait": ""}
    return json.loads(next(b.text for b in reponse.content if b.type == "text"))


# --- 3. Appliquer à une colonne de textes, sans jamais payer deux fois --------------------------

def classer_colonne(textes: pd.DataFrame, classer, consigne: str, modele: str) -> None:
    """Classe chaque ligne de `textes` (colonnes id, texte) ; ajoute les réponses au cache."""
    cache = pd.read_csv(CACHE) if CACHE.exists() else pd.DataFrame(
        columns=["id", "modele", "consigne", "allegation", "extrait", "raison", "date"])
    faits = set(cache.loc[(cache["modele"] == modele) & (cache["consigne"] == consigne), "id"])
    for ligne in textes.itertuples():
        if ligne.id in faits:
            continue
        r = classer(ligne.texte, consigne, modele)
        nouvelle = {"id": ligne.id, "modele": modele, "consigne": consigne,
                    "allegation": r["allegation"], "extrait": r["extrait"],
                    "raison": r.get("raison", ""), "date": date.today().isoformat()}
        cache = pd.concat([cache, pd.DataFrame([nouvelle])], ignore_index=True)
        cache.to_csv(CACHE, index=False)                        # on écrit après CHAQUE réponse
        print(f"{modele:11s} {consigne} {ligne.id} → {r['allegation']}")


if __name__ == "__main__":
    phrases = pd.read_csv(DONNEES / "allegations_env.csv")
    classer_colonne(phrases, classer_local, consigne="v0", modele="qwen3:4b")
    classer_colonne(phrases, classer_local, consigne="v1", modele="qwen3:4b")
    classer_colonne(phrases, classer_local, consigne="v2", modele="qwen3:4b")
    classer_colonne(phrases, classer_local, consigne="v2", modele="apertus-8b")
