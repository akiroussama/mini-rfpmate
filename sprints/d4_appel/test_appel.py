"""D4 · Les tests. Rien à modifier ici : faites-les passer en écrivant `appel.py`.

Aucun de ces tests ne sort du poste : le client HTTP reçoit un faux transport.
"""

import json

import httpx
import pytest

from .appel import construire_requete, demander, lire_reponse
from .faux_modele import URL_FACTICE, transport


def test_la_requete_porte_le_modele_et_un_message_user():
    assert construire_requete("Bonjour", "mon-modele") == {
        "model": "mon-modele",
        "messages": [{"role": "user", "content": "Bonjour"}],
    }


def test_on_lit_le_texte_du_premier_choix():
    corps = {"choices": [{"message": {"role": "assistant", "content": "Bonjour !"}}]}
    assert lire_reponse(corps) == "Bonjour !"


def test_une_reponse_sans_choix_leve_une_erreur_claire():
    with pytest.raises(ValueError):
        lire_reponse({"choices": []})


def test_demander_envoie_la_bonne_requete_au_bon_endroit():
    vues = []

    def espion(requete: httpx.Request) -> httpx.Response:
        vues.append(requete)
        return httpx.Response(
            200, json={"choices": [{"message": {"role": "assistant", "content": "ok"}}]}
        )

    client = httpx.Client(transport=httpx.MockTransport(espion))
    texte = demander(
        "Bonjour", client, url="http://modele.test/v1", modele="mon-modele", cle="cle-de-test"
    )

    assert texte == "ok"
    (requete,) = vues  # une seule requête est partie
    assert requete.method == "POST"
    assert str(requete.url) == "http://modele.test/v1/chat/completions"
    assert requete.headers["authorization"] == "Bearer cle-de-test"
    assert json.loads(requete.content) == construire_requete("Bonjour", "mon-modele")


def test_demander_obtient_la_reponse_du_faux_modele():
    client = httpx.Client(transport=transport())
    texte = demander(
        "Bonjour", client, url=URL_FACTICE, modele="faux-modele-1", cle="cle-de-test"
    )
    assert texte == "Faux modèle : j'ai reçu 1 message(s). Le dernier fait 7 caractères."


def test_une_cle_refusee_leve_une_erreur_http():
    client = httpx.Client(transport=transport())
    with pytest.raises(httpx.HTTPStatusError):
        demander("Bonjour", client, url=URL_FACTICE, modele="faux-modele-1", cle="")
