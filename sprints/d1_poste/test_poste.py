"""D1 · Les tests. Rien à modifier ici : faites-les passer en écrivant `poste.py`."""

from pathlib import Path

import httpx

from .poste import (
    dans_un_environnement,
    diagnostic,
    version_installee,
    version_python,
    version_verrouillee,
)

VERROU = Path(__file__).resolve().parents[2] / "uv.lock"


def test_le_projet_tourne_en_python_3_14():
    assert version_python() == "3.14"


def test_le_code_tourne_dans_l_environnement_du_projet():
    assert dans_un_environnement() is True


def test_la_version_installee_est_celle_que_la_bibliotheque_annonce():
    assert version_installee("httpx") == httpx.__version__


def test_une_bibliotheque_absente_rend_none():
    assert version_installee("bibliotheque-qui-n-existe-pas") is None


def test_le_verrou_donne_la_version_de_httpx():
    assert version_verrouillee("httpx", VERROU) == httpx.__version__


def test_une_bibliotheque_absente_du_verrou_rend_none():
    assert version_verrouillee("bibliotheque-qui-n-existe-pas", VERROU) is None


def test_ce_qui_est_installe_est_ce_qui_est_verrouille():
    for nom in ("httpx", "pydantic", "pytest"):
        assert version_installee(nom) == version_verrouillee(nom, VERROU), nom


def test_le_diagnostic_ne_signale_aucun_ecart():
    assert "ÉCART" not in diagnostic()
