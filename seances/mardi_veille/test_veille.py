"""Les tests de la séance du mardi. Lancer : uv run pytest seances/mardi_veille -q

Chaque test porte le numéro de son exercice. Commencez par l'exercice 1 :
uv run pytest seances/mardi_veille -q -k ex1
"""

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from . import veille as v

ONFE = """Office National Fictif de l'Eau (ONFE) · Avis d'appel d'offres international N° ONFE/BM/2026/AOI-03 (fictif)
Financement : Banque mondiale
Objet : système intégré de gestion de la clientèle et de facturation
Garantie de soumission : 45 000 USD
Date limite de remise des offres : le jeudi 17 décembre 2026 à 11 heures, heure de Tunis"""


def avis(**changes) -> dict:
    base = {"source": "banque-mondiale", "identifiant": "OP00123", "titre": "Système de facturation ONFE", "texte": ONFE}
    return {**base, **changes}


@pytest.fixture
def client():
    v.veille = v.Veille()          # chaque test part d'une veille vide, comme un @BeforeEach
    return TestClient(v.app)


# ---------------------------------------------------------------- exercice 1 · recevoir


def test_ex1_un_avis_bien_forme_est_accepte():
    assert v.AvisRecu(**avis()).identifiant == "OP00123"


def test_ex1_une_source_inconnue_est_refusee():
    with pytest.raises(ValidationError):
        v.AvisRecu(**avis(source="google"))


def test_ex1_un_champ_invente_est_refuse():
    with pytest.raises(ValidationError):
        v.AvisRecu(**avis(budget=10))


def test_ex1_l_empreinte_ne_depend_pas_des_espaces():
    assert v.empreinte("Avis   N° 3\n") == v.empreinte("Avis N° 3")
    assert len(v.empreinte("Avis N° 3")) == 64


def test_ex1_post_rend_201_et_l_empreinte(client):
    r = client.post("/veille", json=avis())
    assert r.status_code == 201
    assert r.json()["empreinte"] == v.empreinte(ONFE)


def test_ex1_post_mal_forme_rend_422(client):
    assert client.post("/veille", json=avis(titre="")).status_code == 422


# ---------------------------------------------------------------- exercice 2 · doublons


def test_ex2_meme_source_meme_identifiant_rend_409(client):
    client.post("/veille", json=avis())
    assert client.post("/veille", json=avis()).status_code == 409


def test_ex2_le_doublon_n_ecrase_rien(client):
    client.post("/veille", json=avis())
    client.post("/veille", json=avis(titre="Autre titre"))
    assert [a["titre"] for a in client.get("/veille").json()] == ["Système de facturation ONFE"]


def test_ex2_meme_avis_sur_deux_sources_est_regroupe(client):
    client.post("/veille", json=avis())
    r = client.post("/veille", json=avis(source="undb", identifiant="UNDB-778", texte=ONFE + "\n"))
    assert r.status_code == 201
    assert r.json()["groupe"] == "banque-mondiale/OP00123"


def test_ex2_deux_avis_differents_ont_deux_groupes(client):
    client.post("/veille", json=avis())
    r = client.post("/veille", json=avis(identifiant="OP00999", texte="Un autre avis"))
    assert r.json()["groupe"] == "banque-mondiale/OP00999"


# ---------------------------------------------------------------- exercice 3 · résumé vérifié


def test_ex3_les_extraits_sont_numerotes_a_partir_de_1():
    e = v.extraits(ONFE)
    assert e[2] == "Financement : Banque mondiale"
    assert len(e) == 5


def test_ex3_un_bon_resume_donne_sa_phrase():
    r = v.Resume(verbe="Concevoir", objet="le système de facturation de l'ONFE", domaine_informatique=True, extrait=3)
    assert v.verifier(r, ONFE) == "Concevoir le système de facturation de l'ONFE"


def test_ex3_un_verbe_hors_liste_est_refuse():
    with pytest.raises(ValidationError):
        v.Resume(verbe="Révolutionner", objet="la facturation", domaine_informatique=True, extrait=3)


def test_ex3_un_extrait_inconnu_est_refuse():
    r = v.Resume(verbe="Concevoir", objet="la facturation", domaine_informatique=True, extrait=42)
    with pytest.raises(v.ResumeRefuse):
        v.verifier(r, ONFE)


def test_ex3_un_nombre_invente_est_refuse():
    r = v.Resume(verbe="Fournir", objet="500 serveurs pour l'ONFE", domaine_informatique=True, extrait=3)
    with pytest.raises(v.ResumeRefuse):
        v.verifier(r, ONFE)


def test_ex3_un_nombre_present_dans_l_avis_est_accepte():
    r = v.Resume(verbe="Concevoir", objet="la facturation de l'ONFE pour 2026", domaine_informatique=True, extrait=3)
    assert v.verifier(r, ONFE).endswith("2026")


# ---------------------------------------------------------------- défi · le piège des mots-clés


@pytest.mark.parametrize("titre, attendu", [
    ("Système de facturation pour un office de l'eau", "remplie"),
    ("Travaux de réseau d'adduction d'eau potable", "non remplie"),
    ("Fourniture d'un portail métallique pour le siège", "non remplie"),
    ("Capacity building for women entrepreneurs network", "non remplie"),
    ("Plateforme logistique du port de Radès", "non remplie"),
    ("Logiciel de suivi de la plateforme logistique", "à vérifier"),
    ("Signature électronique des contrats", "non remplie"),
    ("Mise en place d'un SIG pour le cadastre", "remplie"),
])
def test_defi_domaine(titre, attendu):
    assert v.domaine(titre) == attendu
