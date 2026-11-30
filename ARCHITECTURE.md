# Architecture technique

Fonctionnalités, fichiers et fonctions de l'application, circulation des données du fichier brut jusqu'aux vues, cache et données de session.

## Flux des données

```
data/raw/2026/survey_results_public.csv
        │  scripts/telecharger_donnees.py
        ▼
src/salaires/chargement.py      charger_brut()        colonnes utiles seulement
        │  mis en cache côté app avec @st.cache_data
        ▼
src/salaires/population.py      definir_population()  France, pros, salaire en euros
        ▼
src/salaires/logique.py         médianes, seuil n, légende de population
        ▼
src/salaires/axes/axeN_*.py     calculs propres à chaque axe
        ▼
app/Accueil.py                  tableau de bord principal, message pour le commanditaire
app/pages/N_*.py                une page par axe, filtres et vues
```

## Fonctionnalités principales

| Fonctionnalité | Fichiers | Fonctions |
|----------------|----------|-----------|
| Téléchargement des données | src/salaires/telechargement.py, scripts/telecharger_donnees.py | telecharger, donnees_presentes |
| Téléchargement au premier lancement (déploiement) | app/donnees.py | assurer_donnees |
| Chargement | src/salaires/chargement.py | charger_brut |
| Population | src/salaires/population.py | definir_population, ajouter_niveau |
| Population mise en cache | app/donnees.py | charger_population |
| Logique partagée | src/salaires/logique.py | mediane_par_groupe, legende_population, eclater_choix_multiples |
| Figure et légende de population | app/composants.py | afficher_figure |
| Tableau de bord | app/Accueil.py, app/filtres.py | filtre_niveau |
| Axe 1 : Expérience | src/salaires/axes/axe1_experience.py, app/pages/1_experience.py | ajouter_tranche, courbe_salaire, gain_par_annee |
| Axe 2 : Métier et entreprise | src/salaires/axes/axe2_metier_entreprise.py, app/pages/2_metier_entreprise.py | ajouter_groupes, groupes_sous_seuil |
| Axe 3 : Technologies | src/salaires/axes/axe3_technologies.py, app/pages/3_technologies.py | population_langages, mediane_par_langage |
| Axe 5 : France face à l'Europe | src/salaires/axes/axe5_france_europe.py, app/pages/5_france_europe.py | definir_population_europe, mediane_par_pays, mediane_par_niveau, ecart_avec_france |

## Cache

- `charger_population()` (app/donnees.py) est décorée par `@st.cache_data` : elle enchaîne `charger_brut`, `definir_population` puis `ajouter_niveau`. Le résultat est calculé une fois puis réutilisé par toutes les pages.
- Axe 5 : `charger_population_europe` (page 5) met en cache la population des cinq pays.

## Données de session (`st.session_state`)

- `niveau` : niveau d'expérience choisi (Tous, Junior, Confirmé, Senior), géré par `app/filtres.py`.
  Le widget utilise la clé `_choix_niveau`, recopiée dans `niveau` à chaque changement :
  Streamlit efface les clés de widget au changement de page, pas les autres.
- Toutes les pages d'axe lisent `st.session_state.get("niveau", "Tous")`, sauf l'axe 1 (l'expérience y est la variable étudiée).
- Axe 2 : appelle `filtre_niveau` (app/filtres.py), qui affiche le sélecteur de niveau et filtre la population.
  Le filtre propre à l'axe (taille d'entreprise) reste dans `st.sidebar`, hors session.
- Axe 3 : appelle `filtre_niveau` (app/filtres.py), qui affiche le sélecteur de niveau dans la sidebar et lit la même clé `niveau`.
