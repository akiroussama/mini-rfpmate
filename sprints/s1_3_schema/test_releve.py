"""S1.3 · Les tests. Rien à modifier ici : faites-les passer en écrivant `releve.py`.

Aucun de ces tests ne sort du poste : le client HTTP reçoit un faux transport.
"""

import json
from datetime import date

import httpx
import pytest

from .faux_modele import NOM, URL_FACTICE, transport
from .releve import Releve, ReponseInvalide, format_de_reponse, lire_objet

# Les valeurs de l'avis fictif ONFE, telles qu'un modèle pourrait les rendre.
BON = {
    "reference": "ONFE/BM/2026/AOI-03",
    "date_limite": "2026-12-17",
    "garantie_usd": 45000,
    "bailleur": "Banque mondiale",
}


def corps(contenu, finish_reason="stop", refusal=None) -> dict:
    """Une réponse de fournisseur, réduite à ce que `lire_objet` regarde."""
    return {
        "choices": [
            {
                "index": 0,
                "message": {"role": "assistant", "content": contenu, "refusal": refusal},
                "finish_reason": finish_reason,
            }
        ]
    }


def schema() -> dict:
    return format_de_reponse(Releve)["json_schema"]["schema"]


# --- La demande : un schéma strict -------------------------------------------


def test_le_format_de_reponse_demande_un_schema_strict_au_nom_de_la_classe():
    forme = format_de_reponse(Releve)
    assert forme["type"] == "json_schema"
    assert forme["json_schema"]["name"] == "Releve"
    assert forme["json_schema"]["strict"] is True
    assert forme["json_schema"]["schema"]["type"] == "object"


def test_tous_les_champs_sont_obligatoires():
    assert sorted(schema()["required"]) == ["bailleur", "date_limite", "garantie_usd", "reference"]
    assert sorted(schema()["properties"]) == sorted(schema()["required"])


def test_aucun_champ_inconnu_n_est_permis():
    assert schema()["additionalProperties"] is False


def test_chaque_champ_peut_valoir_null():
    for nom, champ in schema()["properties"].items():
        assert {"type": "null"} in champ["anyOf"], nom


def test_le_schema_envoye_ne_garde_que_la_structure():
    texte = json.dumps(schema())
    for mot in ('"title"', '"format"', '"default"'):
        assert mot not in texte, mot


def test_la_description_de_la_date_part_avec_le_schema():
    assert "AAAA-MM-JJ" in schema()["properties"]["date_limite"]["description"]


# --- La réponse : validée, ou refusée avec son motif --------------------------


def test_une_reponse_conforme_devient_un_objet():
    releve = lire_objet(corps(json.dumps(BON)), Releve)
    assert releve.reference == "ONFE/BM/2026/AOI-03"
    assert releve.date_limite == date(2026, 12, 17)  # une vraie date, plus une chaîne
    assert releve.garantie_usd == 45000


def test_un_champ_que_le_texte_ne_donne_pas_vaut_none():
    releve = lire_objet(corps(json.dumps({**BON, "bailleur": None})), Releve)
    assert releve.bailleur is None


def test_un_champ_manquant_est_refuse():
    sans_bailleur = {cle: valeur for cle, valeur in BON.items() if cle != "bailleur"}
    with pytest.raises(ReponseInvalide):
        lire_objet(corps(json.dumps(sans_bailleur)), Releve)


def test_un_champ_en_trop_est_refuse():
    with pytest.raises(ReponseInvalide):
        lire_objet(corps(json.dumps({**BON, "confiance": "élevée"})), Releve)


def test_une_date_en_toutes_lettres_est_refusee_et_le_motif_nomme_le_champ():
    with pytest.raises(ReponseInvalide) as info:
        lire_objet(corps(json.dumps({**BON, "date_limite": "jeudi 17 décembre 2026"})), Releve)
    assert "date_limite" in str(info.value)


def test_une_phrase_a_la_place_du_json_est_refusee():
    with pytest.raises(ReponseInvalide):
        lire_objet(corps("La date limite est le jeudi 17 décembre 2026."), Releve)


def test_une_reponse_coupee_est_refusee_et_le_motif_dit_pourquoi():
    coupee = corps('{"reference": "ONFE/BM/2026/AOI-03", "date_lim', finish_reason="length")
    with pytest.raises(ReponseInvalide) as info:
        lire_objet(coupee, Releve)
    assert "length" in str(info.value)


def test_une_reponse_interrompue_est_refusee_meme_si_son_json_est_complet():
    with pytest.raises(ReponseInvalide):
        lire_objet(corps(json.dumps(BON), finish_reason="content_filter"), Releve)


def test_un_refus_du_modele_est_refuse_avec_ses_mots():
    with pytest.raises(ReponseInvalide) as info:
        lire_objet(corps(None, refusal="Je ne peux pas traiter ce document."), Releve)
    assert "Je ne peux pas traiter ce document." in str(info.value)


def test_un_contenu_vide_est_refuse():
    with pytest.raises(ReponseInvalide):
        lire_objet(corps(None), Releve)


# --- De bout en bout, avec le faux fournisseur --------------------------------


def test_le_faux_fournisseur_rend_un_objet_qui_suit_le_schema():
    client = httpx.Client(transport=transport())
    reponse = client.post(
        f"{URL_FACTICE}/chat/completions",
        headers={"Authorization": "Bearer cle-de-test"},
        json={
            "model": NOM,
            "messages": [{"role": "user", "content": "Relève les champs de cet avis."}],
            "response_format": format_de_reponse(Releve),
        },
    )
    assert reponse.status_code == 200, reponse.text
    releve = lire_objet(reponse.json(), Releve)
    assert releve.date_limite == date(2026, 12, 17)
    assert releve.bailleur is None  # l'extrait ne nomme pas le bailleur : null, pas une invention
