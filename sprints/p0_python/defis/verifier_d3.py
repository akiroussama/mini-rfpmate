from datetime import date

import pytest

from .d3_fonctions import DateIllisible, lire_lot, lire_tout, noter

LOT = ["2027-03-15", "  2026-12-17 ", "", "15/03/2027", "2027-02-31", "2027-01-04"]


def test_l_erreur_est_une_valueerror():
    assert issubclass(DateIllisible, ValueError)


def test_le_message_de_l_erreur():
    erreur = DateIllisible(2, "15/03/2027")
    assert str(erreur) == "ligne 2 : « 15/03/2027 » n'est pas une date"
    assert (erreur.numero, erreur.texte) == (2, "15/03/2027")


def test_un_lot_propre():
    assert lire_lot(["2027-03-15", " 2026-12-17", ""]) == [date(2027, 3, 15), date(2026, 12, 17)]


def test_la_premiere_ligne_illisible_arrete_tout():
    with pytest.raises(DateIllisible) as info:
        lire_lot(LOT)
    assert info.value.numero == 4


def test_la_cause_est_gardee():
    with pytest.raises(DateIllisible) as info:
        lire_lot(["2027-02-31"])
    assert isinstance(info.value.__cause__, ValueError)


def test_lire_tout_ne_s_arrete_pas():
    dates, erreurs = lire_tout(LOT)
    assert dates == [date(2027, 3, 15), date(2026, 12, 17), date(2027, 1, 4)]
    assert erreurs == [
        "ligne 4 : « 15/03/2027 » n'est pas une date",
        "ligne 5 : « 2027-02-31 » n'est pas une date",
    ]


def test_noter_sans_journal_repart_de_zero():
    noter("avis AOI-03")
    assert noter("avis AON-12") == ["avis AON-12"]


def test_noter_dans_un_journal():
    journal = ["ouverture"]
    assert noter("avis AOI-03", journal=journal) == ["ouverture", "avis AOI-03"]
    assert journal == ["ouverture", "avis AOI-03"]


def test_journal_seulement_par_son_nom():
    with pytest.raises(TypeError):
        noter("avis AOI-03", [])
