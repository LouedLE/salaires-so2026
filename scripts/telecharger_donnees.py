"""Télécharge les fichiers de l'enquête Stack Overflow dans data/raw/<année>/.

Usage :
    uv run python scripts/telecharger_donnees.py            # 2026
    uv run python scripts/telecharger_donnees.py --annee 2025

La logique est dans src/salaires/telechargement.py, partagée avec l'appli.
"""

import argparse
import sys

from salaires.telechargement import FICHIERS, telecharger


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--annee", type=int, choices=sorted(FICHIERS), default=2026)
    parser.add_argument("--forcer", action="store_true", help="retélécharge même si présent")
    args = parser.parse_args()
    try:
        telecharger(args.annee, args.forcer)
    except RuntimeError as erreur:
        sys.exit(f"Erreur : {erreur}")


if __name__ == "__main__":
    main()
