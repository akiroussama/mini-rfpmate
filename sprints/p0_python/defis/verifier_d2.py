import copy

from .d2_collections import doublons, par_organisme, plus_gros

AVIS = [
    {"reference": "ORHA/AON/2027-05", "budget": 120_000},
    {"reference": "ONFE/BM/2026/AOI-03", "budget": 450_000},
    {"reference": "ONFE/AOI/2026-07", "budget": 0},
    {"reference": "STEG-FICTIF/AON/2026-02"},
    {"reference": "ORHA/AON/2026-11", "budget": 120_000},
    {"reference": "ONFE/AON/2026-09", "budget": None},
]


def test_par_organisme():
    assert par_organisme(AVIS) == {
        "ONFE": ["ONFE/AOI/2026-07", "ONFE/AON/2026-09", "ONFE/BM/2026/AOI-03"],
        "ORHA": ["ORHA/AON/2026-11", "ORHA/AON/2027-05"],
        "STEG-FICTIF": ["STEG-FICTIF/AON/2026-02"],
    }


def test_par_organisme_ordre_des_cles():
    assert list(par_organisme(AVIS)) == ["ONFE", "ORHA", "STEG-FICTIF"]


def test_par_organisme_liste_vide():
    assert par_organisme([]) == {}


def test_doublons():
    assert doublons(["aoi-03", "AON-12", " AOI-03 ", "aon-12", "AOI-03"]) == ["AOI-03", "AON-12"]


def test_aucun_doublon():
    assert doublons(["A", "B", "C"]) == []


def test_plus_gros():
    assert plus_gros(AVIS, 2) == ["ONFE/BM/2026/AOI-03", "ORHA/AON/2026-11"]


def test_plus_gros_egalite_puis_zero():
    assert plus_gros(AVIS, 4) == [
        "ONFE/BM/2026/AOI-03", "ORHA/AON/2026-11", "ORHA/AON/2027-05", "ONFE/AOI/2026-07",
    ]


def test_plus_gros_n_trop_grand():
    assert len(plus_gros(AVIS, 50)) == 4


def test_la_liste_recue_n_est_pas_modifiee():
    avant = copy.deepcopy(AVIS)
    par_organisme(AVIS)
    plus_gros(AVIS, 3)
    assert AVIS == avant
