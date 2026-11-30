from salaires.telechargement import FICHIERS, RACINE, donnees_presentes


def test_racine_est_le_depot():
    assert (RACINE / "pyproject.toml").exists()


def test_donnees_presentes_vrai_apres_telechargement():
    assert donnees_presentes(2026)


def test_donnees_presentes_faux_si_annee_absente(monkeypatch):
    monkeypatch.setitem(FICHIERS, 1900, ["absent.csv"])
    assert not donnees_presentes(1900)
