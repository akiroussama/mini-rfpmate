"""Défi 5 · Une petite API d'avis (après le cycle 5). 12 minutes.

Les tests :  uv run pytest sprints/p0_python/defis/verifier_d5.py
Le serveur :  uv run uvicorn sprints.p0_python.defis.d5_api:app --reload

Les avis vivent en mémoire, dans un dictionnaire créé par creer_app() :
chaque test repart d'une application neuve.

Les routes à écrire :
- POST /avis   {"reference": "...", "type": "AOI" | "AON", "statut": "ouvert" | "clos"}
               -> 201 et l'avis ; 409 si la référence existe déjà.
- GET  /avis   -> la liste, filtrable : /avis?statut=ouvert&type=AOI
- GET  /avis/{reference} -> l'avis, ou 404 avec {"detail": "avis inconnu"}.
               Attention : une référence contient des « / ». Essayez, puis cherchez.
"""

from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel


class Avis(BaseModel):
    reference: str
    type: Literal["AOI", "AON"]
    statut: Literal["ouvert", "clos"] = "ouvert"


def creer_app() -> FastAPI:
    app = FastAPI(title="Défi 5 · les avis")
    avis: dict[str, Avis] = {}

    # À compléter : vos trois routes ici, à l'intérieur de creer_app.

    return app


app = creer_app()
