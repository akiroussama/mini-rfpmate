"""S1.1 · Les tests. Rien à modifier ici : faites-les passer en écrivant `messages.py`."""

import pytest

from .faux_modele import repondre
from .messages import ajouter_reponse, conversation, message

CONSIGNE = "Tu réponds en une phrase."
DIRE = "La référence de mon avis est ONFE/BM/2026/AOI-03."
DEMANDER = "Quelle est la référence de mon avis ?"


def test_un_message_a_un_role_et_un_contenu():
    assert message("user", "Bonjour") == {"role": "user", "content": "Bonjour"}


@pytest.mark.parametrize("role", ["robot", "User", "systeme", ""])
def test_un_role_inconnu_est_refuse(role):
    with pytest.raises(ValueError):
        message(role, "Bonjour")


@pytest.mark.parametrize("contenu", ["", "   ", "\n"])
def test_un_contenu_vide_est_refuse(contenu):
    with pytest.raises(ValueError):
        message("user", contenu)


def test_sans_passe_la_conversation_tient_en_deux_messages():
    assert conversation(CONSIGNE, [], "Bonjour") == [
        {"role": "system", "content": CONSIGNE},
        {"role": "user", "content": "Bonjour"},
    ]


def test_les_echanges_passes_sont_renvoyes_dans_l_ordre():
    messages = conversation(CONSIGNE, [("Q1", "R1"), ("Q2", "R2")], "Q3")
    assert [m["role"] for m in messages] == ["system", "user", "assistant", "user", "assistant", "user"]
    assert [m["content"] for m in messages] == [CONSIGNE, "Q1", "R1", "Q2", "R2", "Q3"]


def test_ajouter_la_reponse_ne_modifie_pas_la_liste_recue():
    avant = conversation(CONSIGNE, [], DIRE)
    apres = ajouter_reponse(avant, "C'est noté.")
    assert len(avant) == 2  # la liste d'origine n'a pas bougé
    assert apres == avant + [{"role": "assistant", "content": "C'est noté."}]


def test_un_deuxieme_tour_renvoie_tout_le_premier():
    premier = conversation(CONSIGNE, [], DIRE)
    avec_reponse = ajouter_reponse(premier, "C'est noté.")
    deuxieme = conversation(CONSIGNE, [(DIRE, "C'est noté.")], DEMANDER)
    assert deuxieme == avec_reponse + [{"role": "user", "content": DEMANDER}]


def test_sans_le_passe_le_modele_ne_sait_rien():
    assert repondre(conversation(CONSIGNE, [], DEMANDER)) == "Je ne connais pas cette référence."


def test_avec_le_passe_le_modele_retrouve_la_reference():
    messages = conversation(CONSIGNE, [(DIRE, "C'est noté.")], DEMANDER)
    assert repondre(messages) == "La référence est ONFE/BM/2026/AOI-03."
