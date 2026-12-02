import pytest

from .d1_montant import montant

FINE = " "


def test_un_entier():
    assert montant(450_000) == f"450{FINE}000 DT"


def test_un_petit_entier_sans_separateur():
    assert montant(950) == "950 DT"


def test_un_million():
    assert montant(1_200_000) == f"1{FINE}200{FINE}000 DT"


def test_les_millimes():
    assert montant(1234.5) == f"1{FINE}234,500 DT"


def test_un_reel_rond_garde_ses_millimes():
    assert montant(80_000.0) == f"80{FINE}000,000 DT"


def test_zero_est_un_montant():
    assert montant(0) == "0 DT"


def test_absent():
    assert montant(None) == "non communiqué"


def test_negatif():
    with pytest.raises(ValueError):
        montant(-5)


def test_un_booleen_n_est_pas_un_montant():
    with pytest.raises(TypeError):
        montant(True)


def test_un_texte_n_est_pas_un_montant():
    with pytest.raises(TypeError):
        montant("450000")
