"""Corrigé de l'exercice 3 · L'API complète, à recopier à la place de api.py si vous êtes bloqué.

Exercice 3 · Votre API : elle reçoit le texte d'un avis et rend son échéance.

Lancer le serveur :  uv run uvicorn sprints.p0_python.api:app --reload
Puis ouvrir       :  http://127.0.0.1:8000/docs
Les tests         :  uv run pytest sprints/p0_python/test_api.py
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, ValidationError

from .faux import relever
from .modeles import Echeance

app = FastAPI(title="Mini RFP Mate · échéances")


class Demande(BaseModel):
    texte: str = Field(min_length=1, description="Le texte de l'avis, ou un extrait")


@app.get("/sante")
def sante() -> dict[str, str]:
    return {"statut": "ok"}


@app.post("/echeance")
def echeance(demande: Demande) -> Echeance:
    try:
        return Echeance.model_validate(relever(demande.texte))
    except ValidationError:
        raise HTTPException(status_code=422, detail="échéance introuvable")
