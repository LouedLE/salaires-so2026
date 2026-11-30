"""Téléchargement des fichiers de l'enquête Stack Overflow dans data/raw/<année>/.

Utilisé par scripts/telecharger_donnees.py en local, et par l'appli au premier
lancement quand les données manquent (déploiement en ligne). Aucun import Streamlit ici.

Les fichiers passent par media.githubusercontent.com (Git LFS).
Le lien "raw" classique renvoie un pointeur LFS, pas le CSV.
"""

import urllib.request
from pathlib import Path

BASE = "https://media.githubusercontent.com/media/StackExchange/Survey/main/packages/archive"

FICHIERS = {
    2026: ["survey_results_public.csv", "survey_results_schema.csv"],
    2025: ["results.csv", "schema.csv"],
}

RACINE = Path(__file__).resolve().parents[2]


def donnees_presentes(annee: int = 2026) -> bool:
    """Vrai si tous les fichiers de l'année sont déjà dans data/raw/<année>/."""
    dossier = RACINE / "data" / "raw" / str(annee)
    return all((dossier / nom).exists() for nom in FICHIERS[annee])


def telecharger(annee: int = 2026, forcer: bool = False) -> None:
    """Télécharge les fichiers de l'année absents de data/raw/<année>/."""
    dossier = RACINE / "data" / "raw" / str(annee)
    dossier.mkdir(parents=True, exist_ok=True)
    for nom in FICHIERS[annee]:
        cible = dossier / nom
        if cible.exists() and not forcer:
            print(f"Déjà présent : {cible.relative_to(RACINE)}")
            continue
        url = f"{BASE}/{annee}/{nom}"
        print(f"Téléchargement : {url}")
        temporaire = cible.with_suffix(".part")
        urllib.request.urlretrieve(url, temporaire)
        with open(temporaire, "rb") as f:
            debut = f.read(100)
        if debut.startswith(b"version https://git-lfs"):
            temporaire.unlink()
            raise RuntimeError(f"{nom} est un pointeur Git LFS, pas le fichier.")
        temporaire.rename(cible)
        taille = cible.stat().st_size / 1e6
        print(f"OK : {cible.relative_to(RACINE)} ({taille:.1f} Mo)")
