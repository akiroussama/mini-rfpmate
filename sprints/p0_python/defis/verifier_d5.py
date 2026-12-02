import pytest
from fastapi.testclient import TestClient

from .d5_api import creer_app


@pytest.fixture
def client():
    return TestClient(creer_app())


def poster(client, reference, type_="AOI", statut="ouvert"):
    return client.post("/avis", json={"reference": reference, "type": type_, "statut": statut})


def test_creer_un_avis(client):
    reponse = poster(client, "AOI-03")
    assert reponse.status_code == 201
    assert reponse.json() == {"reference": "AOI-03", "type": "AOI", "statut": "ouvert"}


def test_un_doublon_est_refuse(client):
    poster(client, "AOI-03")
    assert poster(client, "AOI-03").status_code == 409


def test_un_type_inconnu(client):
    assert poster(client, "AOI-03", type_="AOX").status_code == 422


def test_la_liste(client):
    poster(client, "AOI-03")
    poster(client, "AON-12", type_="AON", statut="clos")
    assert [a["reference"] for a in client.get("/avis").json()] == ["AOI-03", "AON-12"]


def test_filtrer(client):
    poster(client, "AOI-03")
    poster(client, "AOI-04", statut="clos")
    poster(client, "AON-12", type_="AON")
    assert [a["reference"] for a in client.get("/avis?statut=ouvert&type=AOI").json()] == ["AOI-03"]
    assert len(client.get("/avis?statut=ouvert").json()) == 2


def test_un_filtre_invalide(client):
    assert client.get("/avis?statut=peut-etre").status_code == 422


def test_lire_un_avis(client):
    poster(client, "AON-12", type_="AON")
    assert client.get("/avis/AON-12").json()["type"] == "AON"


def test_un_avis_inconnu(client):
    reponse = client.get("/avis/AOI-99")
    assert reponse.status_code == 404
    assert reponse.json() == {"detail": "avis inconnu"}


def test_une_reference_avec_des_barres(client):
    poster(client, "ONFE/BM/2026/AOI-03")
    reponse = client.get("/avis/ONFE/BM/2026/AOI-03")
    assert reponse.status_code == 200
    assert reponse.json()["reference"] == "ONFE/BM/2026/AOI-03"


def test_chaque_application_repart_de_zero():
    premier = TestClient(creer_app())
    poster(premier, "AOI-03")
    assert TestClient(creer_app()).get("/avis").json() == []
