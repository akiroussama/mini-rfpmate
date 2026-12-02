from datetime import date

import pytest

from .dates import lire_date


def test_la_forme_iso():
    assert lire_date("2027-03-15") == date(2027, 3, 15)


def test_le_mois_en_lettres():
    assert lire_date("17 décembre 2026") == date(2026, 12, 17)


def test_le_premier_du_mois():
    assert lire_date("1er mars 2027") == date(2027, 3, 1)


def test_les_espaces_autour_sont_ignores():
    assert lire_date("  2027-03-15 ") == date(2027, 3, 15)


@pytest.mark.parametrize("texte", ["15/03/2027", "31 février 2027", "2027-02-31", "mars 2027", "", "15 brumaire 2027"])
def test_le_reste_leve_valueerror(texte):
    with pytest.raises(ValueError):
        lire_date(texte)
