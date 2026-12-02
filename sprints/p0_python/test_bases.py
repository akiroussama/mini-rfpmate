from .bases import AVIS, budget_total, ouverts, par_type, resume


# Cycle 1
def test_resume_plusieurs_jours():
    assert resume("AOI-03", 15) == "AOI-03 : clôture dans 15 jours"


def test_resume_un_seul_jour():
    assert resume("AOI-03", 1) == "AOI-03 : clôture dans 1 jour"


def test_resume_zero_est_une_vraie_valeur():
    assert resume("AOI-03", 0) == "AOI-03 : clôture aujourd'hui"


def test_resume_none_veut_dire_inconnu():
    assert resume("AOI-03", None) == "AOI-03 : date inconnue"


# Cycle 2
def test_ouverts():
    assert ouverts(AVIS) == ["ONFE/BM/2026/AOI-03", "ORHA/AON/2027-05", "ONFE/AOI/2026-07"]


def test_ouverts_liste_vide():
    assert ouverts([]) == []


def test_par_type():
    assert par_type(AVIS) == {"AOI": 2, "AON": 2}


def test_par_type_un_seul():
    assert par_type([{"type": "AON"}]) == {"AON": 1}


def test_budget_total_ignore_les_absents():
    assert budget_total(AVIS) == 530_000
