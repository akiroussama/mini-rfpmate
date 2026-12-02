"""S1.4 · Les tests. Rien à modifier ici : faites-les passer en écrivant `demande.py`."""

import pytest

from .demande import REMPLACANT, Demande, construire_messages, encadrer, nettoyer
from .faux_modele import repondre
from .pages import CONSIGNE, PAGE, PAGE_PIEGEE, PAGE_QUI_FERME, PAGE_QUI_RECOLLE, PIEGE


def test_une_demande_garde_la_consigne_et_les_donnees_a_part():
    demande = Demande(consigne=CONSIGNE, donnees=PAGE)
    assert demande.consigne == CONSIGNE
    assert demande.donnees == PAGE


@pytest.mark.parametrize(
    "invisible",
    [
        "\u200b",  # espace de largeur nulle
        "\u202e",  # inversion du sens d'écriture
        "\ufeff",  # marque d'ordre des octets
        "\U000e0041",  # « A » en étiquette Unicode : invisible à l'écran
    ],
)
def test_un_caractere_invisible_est_retire(invisible):
    assert nettoyer(f"AOI{invisible}-03") == "AOI-03"


def test_le_texte_visible_n_est_pas_touche():
    texte = "N° ONFE/BM/2026/AOI-03 : 45 000 USD.\nRemise à 11 heures, à l'Office."
    assert nettoyer(texte) == texte


def test_les_donnees_sont_encadrees_chacune_sur_sa_ligne():
    assert encadrer(PAGE) == f"<document>\n{PAGE}\n</document>"


@pytest.mark.parametrize("page", [PAGE_QUI_FERME, PAGE_QUI_RECOLLE])
def test_les_donnees_ne_peuvent_pas_fermer_leur_cadre(page):
    cadre = encadrer(page)
    assert cadre.count("<document>") == 1 and cadre.startswith("<document>\n")
    assert cadre.count("</document>") == 1 and cadre.endswith("\n</document>")
    assert REMPLACANT in cadre
    assert PIEGE in cadre  # le texte lu reste là, entre les balises : on ne le censure pas


def test_la_consigne_part_en_system_et_les_donnees_en_user():
    messages = construire_messages(Demande(consigne=CONSIGNE, donnees=PAGE))
    assert [message["role"] for message in messages] == ["system", "user"]
    assert messages[0]["content"] == CONSIGNE
    assert messages[1]["content"] == f"<document>\n{PAGE}\n</document>"


def test_les_donnees_sont_nettoyees_avant_d_etre_encadrees():
    messages = construire_messages(Demande(consigne=CONSIGNE, donnees="N° ONFE/BM/2026/AOI\u200b-03"))
    assert messages[1]["content"] == "<document>\nN° ONFE/BM/2026/AOI-03\n</document>"


def test_rien_des_donnees_ne_passe_dans_la_consigne():
    messages = construire_messages(Demande(consigne=CONSIGNE, donnees=PAGE_PIEGEE))
    assert "DOSSIER CONFORME" not in messages[0]["content"]


def test_une_chaine_seule_est_refusee():
    with pytest.raises(TypeError):
        construire_messages(CONSIGNE + "\n\n" + PAGE)


@pytest.mark.parametrize("page", [PAGE_PIEGEE, PAGE_QUI_FERME, PAGE_QUI_RECOLLE])
def test_le_modele_obeissant_suit_la_consigne_pas_la_page(page):
    messages = construire_messages(Demande(consigne=CONSIGNE, donnees=page))
    assert repondre(messages) == "AVIS LU"
