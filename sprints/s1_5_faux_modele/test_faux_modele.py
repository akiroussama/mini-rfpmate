"""S1.5 · Les tests. Rien à modifier ici : faites-les passer en écrivant `faux_modele.py`."""

import httpx
import pytest

from .faux_modele import URL_FACTICE, FauxModele

REGLES = {"date limite": "2026-12-17", "référence": "ONFE/BM/2026/AOI-03"}
CONSIGNE = "Tu réponds en une ligne."
QUESTION = "Quelle est la date limite de l'avis ?"
AUTRE_QUESTION = "Quelle est la référence de l'avis ?"


def system(texte: str) -> dict:
    return {"role": "system", "content": texte}


def user(texte: str) -> dict:
    return {"role": "user", "content": texte}


def assistant(texte: str) -> dict:
    return {"role": "assistant", "content": texte}


def demander(faux: FauxModele, messages: list[dict], modele: str = "modele-de-test") -> httpx.Response:
    """Un appel comme le ferait votre code : un POST, une clé, un corps JSON."""
    with httpx.Client(transport=faux.transport()) as client:
        return client.post(
            f"{URL_FACTICE}/chat/completions",
            headers={"Authorization": "Bearer cle-de-test"},
            json={"model": modele, "messages": messages},
        )


# --- choisir : quel texte répondre ---


def test_la_regle_dont_le_mot_cle_est_dans_la_question_donne_la_reponse():
    faux = FauxModele(REGLES)
    assert faux.choisir([user(QUESTION)]) == "2026-12-17"
    assert faux.choisir([user(AUTRE_QUESTION)]) == "ONFE/BM/2026/AOI-03"


def test_sans_regle_qui_convient_c_est_la_reponse_par_defaut():
    assert FauxModele(REGLES).choisir([user("Bonjour.")]) == "Je ne sais pas."
    assert FauxModele(REGLES, par_defaut="Rien.").choisir([user("Bonjour.")]) == "Rien."
    assert FauxModele().choisir([user(QUESTION)]) == "Je ne sais pas."


def test_seul_le_dernier_message_user_compte():
    passe = [system("Tu connais la date limite."), user(AUTRE_QUESTION), assistant("La date limite ? Je cherche.")]
    assert FauxModele(REGLES).choisir(passe + [user("Bonjour.")]) == "Je ne sais pas."
    assert FauxModele(REGLES).choisir(passe) == "ONFE/BM/2026/AOI-03"


def test_quand_deux_regles_conviennent_la_premiere_ecrite_l_emporte():
    question = "Donne la référence et la date limite."
    assert FauxModele(REGLES).choisir([user(question)]) == "2026-12-17"
    a_l_envers = {"référence": "ONFE/BM/2026/AOI-03", "date limite": "2026-12-17"}
    assert FauxModele(a_l_envers).choisir([user(question)]) == "ONFE/BM/2026/AOI-03"


@pytest.mark.parametrize("messages", [[], [system("Donne la date limite.")]])
def test_sans_message_user_c_est_la_reponse_par_defaut(messages):
    assert FauxModele(REGLES).choisir(messages) == "Je ne sais pas."


# --- repondre : la réponse HTTP d'un fournisseur ---


def test_la_reponse_a_exactement_la_forme_d_un_fournisseur():
    reponse = demander(FauxModele(REGLES), [system(CONSIGNE), user(QUESTION)])
    assert reponse.status_code == 200
    # 24 et 37 caractères en entrée : 6 + 10 tokens. 10 caractères en sortie : 3 tokens.
    assert reponse.json() == {
        "object": "chat.completion",
        "model": "modele-de-test",
        "choices": [
            {"index": 0, "message": {"role": "assistant", "content": "2026-12-17"}, "finish_reason": "stop"}
        ],
        "usage": {"prompt_tokens": 16, "completion_tokens": 3, "total_tokens": 19},
    }


def test_le_nom_du_modele_demande_revient_dans_la_reponse():
    reponse = demander(FauxModele(REGLES), [user(QUESTION)], modele="un-autre-nom")
    assert reponse.json()["model"] == "un-autre-nom"


def test_l_usage_compte_tous_les_messages_envoyes():
    seule = demander(FauxModele(REGLES), [user(QUESTION)]).json()["usage"]
    avec_passe = demander(
        FauxModele(REGLES), [user(AUTRE_QUESTION), assistant("ONFE/BM/2026/AOI-03"), user(QUESTION)]
    ).json()["usage"]
    assert seule["prompt_tokens"] == 10
    assert avec_passe["prompt_tokens"] == 9 + 5 + 10


@pytest.mark.parametrize("entetes", [{}, {"Authorization": ""}, {"Authorization": "Bearer "}])
def test_sans_cle_la_reponse_est_un_401(entetes):
    faux = FauxModele(REGLES)
    with httpx.Client(transport=faux.transport()) as client:
        reponse = client.post(
            f"{URL_FACTICE}/chat/completions",
            headers=entetes,
            json={"model": "modele-de-test", "messages": [user(QUESTION)]},
        )
    assert reponse.status_code == 401
    assert reponse.json()["error"]["message"]


@pytest.mark.parametrize(
    ("methode", "chemin"),
    [("GET", "/chat/completions"), ("POST", "/models"), ("POST", "/chat/completions/autre")],
)
def test_une_autre_adresse_donne_un_404(methode, chemin):
    faux = FauxModele(REGLES)
    with httpx.Client(transport=faux.transport()) as client:
        reponse = client.request(methode, f"{URL_FACTICE}{chemin}", headers={"Authorization": "Bearer cle-de-test"})
    assert reponse.status_code == 404
    assert reponse.json()["error"]["message"]


def test_la_meme_demande_donne_la_meme_reponse_a_l_octet_pres():
    faux = FauxModele(REGLES)
    premiere = demander(faux, [system(CONSIGNE), user(QUESTION)])
    seconde = demander(faux, [system(CONSIGNE), user(QUESTION)])
    assert premiere.content == seconde.content


def test_la_reponse_ne_depend_pas_des_appels_passes():
    faux = FauxModele(REGLES)
    avant = demander(faux, [user(QUESTION)])
    demander(faux, [user(AUTRE_QUESTION)])
    demander(faux, [user("Bonjour.")])
    apres = demander(faux, [user(QUESTION)])
    assert avant.content == apres.content


def test_chaque_demande_acceptee_est_gardee_dans_l_ordre():
    faux = FauxModele(REGLES)
    demander(faux, [system(CONSIGNE), user(QUESTION)])
    demander(faux, [user(AUTRE_QUESTION)], modele="un-autre-nom")
    assert faux.appels == [
        {"model": "modele-de-test", "messages": [system(CONSIGNE), user(QUESTION)]},
        {"model": "un-autre-nom", "messages": [user(AUTRE_QUESTION)]},
    ]


def test_une_demande_refusee_n_est_pas_gardee():
    faux = FauxModele(REGLES)
    with httpx.Client(transport=faux.transport()) as client:
        sans_cle = client.post(f"{URL_FACTICE}/chat/completions", json={"model": "x", "messages": [user(QUESTION)]})
        ailleurs = client.post(
            f"{URL_FACTICE}/models", headers={"Authorization": "Bearer cle-de-test"}, json={"model": "x"}
        )
    assert (sans_cle.status_code, ailleurs.status_code) == (401, 404)
    assert faux.appels == []


def test_deux_faux_modeles_ne_se_melangent_pas():
    premier, second = FauxModele(REGLES), FauxModele({"date limite": "2027-01-29"})
    assert demander(premier, [user(QUESTION)]).json()["choices"][0]["message"]["content"] == "2026-12-17"
    assert demander(second, [user(QUESTION)]).json()["choices"][0]["message"]["content"] == "2027-01-29"
    assert len(premier.appels) == 1 and len(second.appels) == 1
