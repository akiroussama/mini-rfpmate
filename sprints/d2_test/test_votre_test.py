"""D2 · Fourni. Ne modifiez pas ce fichier, mais lisez-le : il teste votre test.

Un test qui ne peut pas échouer ne prouve rien. On lance donc le vôtre deux fois :
contre une fonction correcte, il doit passer ; contre la fonction avec son bogue,
il doit échouer.
"""

import pytest

from . import test_echeance


def _correcte(date_limite, aujourd_hui, minimum=15):
    return (date_limite - aujourd_hui).days >= minimum


def _avec_le_bogue(date_limite, aujourd_hui, minimum=15):
    return (date_limite - aujourd_hui).days > minimum


def test_votre_test_passe_sur_une_fonction_correcte(monkeypatch):
    monkeypatch.setattr(test_echeance, "delai_suffisant", _correcte)
    test_echeance.test_quinze_jours_pile_suffisent()


def test_votre_test_attrape_le_bogue(monkeypatch):
    monkeypatch.setattr(test_echeance, "delai_suffisant", _avec_le_bogue)
    try:
        test_echeance.test_quinze_jours_pile_suffisent()
    except AssertionError:
        return  # votre test a échoué sur la fonction fausse : il fait son travail
    pytest.fail(
        "Votre test passe même quand la fonction est fausse : "
        "il ne vérifie pas le cas des 15 jours pile."
    )
