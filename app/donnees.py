"""Données partagées par les pages Streamlit. Ici, Streamlit est autorisé."""

import pandas as pd
import streamlit as st

from salaires.chargement import charger_brut
from salaires.population import ajouter_niveau, definir_population
from salaires.telechargement import donnees_presentes, telecharger


def assurer_donnees() -> None:
    """Télécharge les données au premier lancement si elles manquent (appli déployée en ligne)."""
    if not donnees_presentes():
        with st.spinner("Premier lancement : téléchargement de l'enquête Stack Overflow 2026 (environ 120 Mo)..."):
            telecharger()


@st.cache_data
def charger_population() -> pd.DataFrame:
    assurer_donnees()
    brut = charger_brut()
    population = definir_population(brut)
    return ajouter_niveau(population)
