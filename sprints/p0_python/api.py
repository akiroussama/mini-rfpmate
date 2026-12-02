"""Exercice 3 · Votre API : elle reçoit le texte d'un avis et rend son échéance.

Lancer le serveur :  uv run uvicorn sprints.p0_python.api:app --reload
Puis ouvrir       :  http://127.0.0.1:8000/docs
Les tests         :  uv run pytest sprints/p0_python/test_api.py
"""

from fastapi import FastAPI
from pydantic import BaseModel, Field

from .faux import relever
from .modeles import Echeance

app = FastAPI(title="Mini RFP Mate · échéances")


class Demande(BaseModel):
    texte: str = Field(min_length=1, description="Le texte de l'avis, ou un extrait")


@app.get("/sante")
def sante() -> dict[str, str]:
    return {"statut": "ok"}


# À écrire : une route POST /echeance qui reçoit une Demande et rend une Echeance.
# 1. relever(demande.texte) rend un dictionnaire de textes ;
# 2. Echeance.model_validate(...) le valide ;
# 3. si la validation échoue (date introuvable, par exemple), répondre 422
#    avec le détail « échéance introuvable » (HTTPException).
