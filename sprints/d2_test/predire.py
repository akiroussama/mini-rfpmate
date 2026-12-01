"""D2 · Prédire.

Lisez ce fichier sans le lancer. Écrivez dans votre journal :
combien de tests passent, lequel échoue, et ce que le rapport va montrer.

Puis lancez :  uv run pytest sprints/d2_test/predire.py
"""

from datetime import date

LIMITE = date(2026, 12, 17)  # la remise des offres de l'avis fictif ONFE


def est_ouvert(date_limite: date, aujourd_hui: date) -> bool:
    """Un avis est ouvert jusqu'à sa date limite incluse."""
    return aujourd_hui < date_limite


def test_la_veille_l_avis_est_ouvert():
    assert est_ouvert(LIMITE, date(2026, 12, 16)) is True


def test_le_lendemain_l_avis_est_clos():
    assert est_ouvert(LIMITE, date(2026, 12, 18)) is False


def test_le_jour_meme_l_avis_est_encore_ouvert():
    assert est_ouvert(LIMITE, date(2026, 12, 17)) is True
