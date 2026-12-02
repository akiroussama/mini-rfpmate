from fastapi.testclient import TestClient

from .api import app

client = TestClient(app)
AVIS = (
    "AVIS D'APPEL D'OFFRES INTERNATIONAL N° ONFE/BM/2026/AOI-03 (fictif). "
    "Les offres doivent être remises au plus tard le jeudi 17 décembre 2026 à 11 heures."
)


def test_la_sante():
    assert client.get("/sante").json() == {"statut": "ok"}


def test_l_echeance_d_un_avis():
    reponse = client.post("/echeance", json={"texte": AVIS})
    assert reponse.status_code == 200
    assert reponse.json() == {"reference": "ONFE/BM/2026/AOI-03", "date_limite": "2026-12-17", "heure": 11}


def test_un_corps_sans_texte_est_refuse():
    assert client.post("/echeance", json={}).status_code == 422


def test_un_autre_avis_une_autre_date():
    autre = "Avis d'appel d'offres national N° ORHA/AON/2027-05 (fictif). Date limite : le 1er mars 2027 à 10 heures."
    assert client.post("/echeance", json={"texte": autre}).json()["date_limite"] == "2027-03-01"


def test_un_texte_vide_est_refuse():
    assert client.post("/echeance", json={"texte": ""}).status_code == 422


def test_un_avis_sans_date():
    reponse = client.post("/echeance", json={"texte": "Avis N° AON-12, date à venir."})
    assert reponse.status_code == 422
    assert reponse.json()["detail"] == "échéance introuvable"
