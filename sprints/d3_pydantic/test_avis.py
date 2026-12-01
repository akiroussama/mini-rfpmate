"""D3 · Les tests. Rien à modifier ici : faites-les passer en écrivant `avis.py`."""

from datetime import date

import pytest
from pydantic import ValidationError

from .avis import lire_avis, motifs

# Les valeurs de l'avis fictif ONFE, telles qu'un modèle pourrait les rendre.
BON = {
    "reference": "ONFE/BM/2026/AOI-03",
    "date_limite": "2026-12-17",
    "garantie_usd": 45000,
    "bailleur": "Banque mondiale",
}


def test_un_avis_complet_est_accepte():
    avis = lire_avis(BON)
    assert avis.reference == "ONFE/BM/2026/AOI-03"
    assert avis.date_limite == date(2026, 12, 17)  # une vraie date, plus une chaîne
    assert avis.garantie_usd == 45000
    assert avis.bailleur == "Banque mondiale"


def test_la_garantie_et_le_bailleur_sont_facultatifs():
    avis = lire_avis({"reference": "AO-1", "date_limite": "2026-12-17"})
    assert avis.garantie_usd is None
    assert avis.bailleur is None


def test_les_espaces_autour_de_la_reference_sont_retires():
    avis = lire_avis({**BON, "reference": "  ONFE/BM/2026/AOI-03 "})
    assert avis.reference == "ONFE/BM/2026/AOI-03"


def test_une_reference_vide_est_refusee():
    with pytest.raises(ValidationError):
        lire_avis({**BON, "reference": "   "})


def test_une_reference_absente_est_refusee():
    with pytest.raises(ValidationError):
        lire_avis({"date_limite": "2026-12-17"})


def test_une_date_au_format_francais_est_refusee():
    with pytest.raises(ValidationError):
        lire_avis({**BON, "date_limite": "17/12/2026"})


@pytest.mark.parametrize("montant", [0, -45000])
def test_une_garantie_nulle_ou_negative_est_refusee(montant):
    with pytest.raises(ValidationError):
        lire_avis({**BON, "garantie_usd": montant})


def test_un_montant_ecrit_avec_un_espace_est_refuse():
    with pytest.raises(ValidationError):
        lire_avis({**BON, "garantie_usd": "45 000"})


def test_un_champ_inconnu_est_refuse():
    with pytest.raises(ValidationError):
        lire_avis({**BON, "confiance": "élevée"})


def test_un_avis_valide_n_a_aucun_motif():
    assert motifs(BON) == []


def test_chaque_erreur_donne_un_motif_qui_nomme_son_champ():
    lignes = motifs({"reference": "AO-1", "date_limite": "17/12/2026", "garantie_usd": -1})
    assert len(lignes) == 2
    assert any(ligne.startswith("date_limite : ") for ligne in lignes)
    assert any(ligne.startswith("garantie_usd : ") for ligne in lignes)
