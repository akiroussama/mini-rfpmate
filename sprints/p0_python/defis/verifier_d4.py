from decimal import Decimal

import pytest
from pydantic import ValidationError

from .d4_pydantic import AvisLots, Lot

REPONSE_DU_MODELE = """
{
  "reference": "ONFE/BM/2026/AOI-03",
  "lots": [
    {"numero": 1, "intitule": "  Serveurs  ", "montant": "450 000"},
    {"numero": 2, "intitule": "Licences", "montant": "12 000,500", "devise": "TND"},
    {"numero": 3, "intitule": "Formation"}
  ]
}
"""


def test_la_reponse_du_modele_est_acceptee():
    avis = AvisLots.model_validate_json(REPONSE_DU_MODELE)
    assert avis.lots[0].intitule == "Serveurs"
    assert avis.lots[0].montant == Decimal("450000")
    assert avis.lots[1].montant == Decimal("12000.500")
    assert avis.lots[2].montant is None
    assert avis.lots[2].devise == "TND"


def test_le_total():
    assert AvisLots.model_validate_json(REPONSE_DU_MODELE).total == Decimal("462000.500")


def test_un_numero_zero():
    with pytest.raises(ValidationError):
        Lot(numero=0, intitule="Serveurs")


def test_un_intitule_blanc():
    with pytest.raises(ValidationError):
        Lot(numero=1, intitule="   ")


def test_une_devise_inconnue():
    with pytest.raises(ValidationError):
        Lot(numero=1, intitule="Serveurs", devise="DZD")


def test_un_montant_negatif():
    with pytest.raises(ValidationError):
        Lot(numero=1, intitule="Serveurs", montant="-5")


def test_un_avis_sans_lot():
    with pytest.raises(ValidationError):
        AvisLots(reference="AOI-03", lots=[])


def test_deux_lots_au_meme_numero():
    with pytest.raises(ValidationError):
        AvisLots(reference="AOI-03", lots=[
            {"numero": 1, "intitule": "Serveurs"}, {"numero": 1, "intitule": "Licences"},
        ])


def test_un_champ_invente_dans_un_lot():
    with pytest.raises(ValidationError) as info:
        AvisLots(reference="AOI-03", lots=[{"numero": 1, "intitule": "Serveurs", "remise": 10}])
    # L'erreur dit où : dans la liste lots, à l'index 0, le champ remise.
    assert info.value.errors()[0]["loc"] == ("lots", 0, "remise")


def test_l_erreur_dit_quel_lot():
    with pytest.raises(ValidationError) as info:
        AvisLots(reference="AOI-03", lots=[{"numero": 1, "intitule": "A"}, {"numero": -2, "intitule": "B"}])
    assert info.value.errors()[0]["loc"] == ("lots", 1, "numero")
