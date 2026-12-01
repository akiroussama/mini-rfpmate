"""D2 · Le corrigé de `test_echeance.py` : seul le dernier test change."""

from datetime import date

from .echeance import delai_suffisant, jours_restants

LIMITE = date(2026, 12, 17)  # la remise des offres de l'avis fictif ONFE


# --- jours_restants : trois tests à faire passer -----------------------------


def test_le_3_decembre_il_reste_quatorze_jours():
    assert jours_restants(LIMITE, date(2026, 12, 3)) == 14


def test_le_jour_meme_il_reste_zero_jour():
    assert jours_restants(LIMITE, date(2026, 12, 17)) == 0


def test_une_date_passee_donne_un_nombre_negatif():
    assert jours_restants(LIMITE, date(2026, 12, 20)) == -3


# --- delai_suffisant : ces deux tests passent dès que jours_restants est écrite


def test_vingt_jours_suffisent():
    assert delai_suffisant(LIMITE, date(2026, 11, 27)) is True


def test_trois_jours_ne_suffisent_pas():
    assert delai_suffisant(LIMITE, date(2026, 12, 14)) is False


# --- À VOUS : le test qui manque ---------------------------------------------


def test_quinze_jours_pile_suffisent():
    # Le 2 décembre, il reste exactement 15 jours : c'est la borne de la règle.
    assert delai_suffisant(LIMITE, date(2026, 12, 2)) is True
