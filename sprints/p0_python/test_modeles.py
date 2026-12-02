from datetime import date

import pytest
from pydantic import ValidationError

from .modeles import Echeance


def test_une_echeance_complete():
    e = Echeance.model_validate({"reference": "ONFE/BM/2026/AOI-03", "date_limite": "2026-12-17", "heure": "11"})
    assert e.date_limite == date(2026, 12, 17)
    assert e.heure == 11


def test_la_date_en_lettres_passe_par_lire_date():
    e = Echeance.model_validate({"reference": "AOI-03", "date_limite": "17 décembre 2026"})
    assert e.date_limite == date(2026, 12, 17)


def test_l_heure_est_facultative():
    assert Echeance(reference="AOI-03", date_limite=date(2026, 12, 17)).heure is None


@pytest.mark.parametrize(
    "donnees",
    [
        {"reference": "", "date_limite": "2026-12-17"},
        {"reference": "AOI-03", "date_limite": "15/03/2027"},
        {"reference": "AOI-03", "date_limite": "2026-12-17", "heure": 24},
        {"reference": "AOI-03", "date_limite": "2026-12-17", "devise": "USD"},
        {"date_limite": "2026-12-17"},
    ],
)
def test_ce_qui_est_refuse(donnees):
    with pytest.raises(ValidationError):
        Echeance.model_validate(donnees)
