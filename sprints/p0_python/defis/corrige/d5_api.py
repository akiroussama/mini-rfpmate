"""Corrigé du défi 5, à recopier à la place de d5_api.py en dernier recours.

Le serveur :  uv run uvicorn sprints.p0_python.defis.d5_api:app --reload
"""

from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


class Avis(BaseModel):
    reference: str
    type: Literal["AOI", "AON"]
    statut: Literal["ouvert", "clos"] = "ouvert"


def creer_app() -> FastAPI:
    app = FastAPI(title="Défi 5 · les avis")
    avis: dict[str, Avis] = {}

    @app.post("/avis", status_code=201)
    def creer(nouvel: Avis) -> Avis:
        if nouvel.reference in avis:
            raise HTTPException(status_code=409, detail="avis déjà connu")
        avis[nouvel.reference] = nouvel
        return nouvel

    @app.get("/avis")
    def lister(
        statut: Literal["ouvert", "clos"] | None = None,
        type: Literal["AOI", "AON"] | None = None,
    ) -> list[Avis]:
        return [
            a for a in avis.values()
            if (statut is None or a.statut == statut) and (type is None or a.type == type)
        ]

    # « :path » laisse passer les « / » ; sans lui, /avis/ONFE/BM/... rend 404.
    @app.get("/avis/{reference:path}")
    def lire(reference: str) -> Avis:
        if reference not in avis:
            raise HTTPException(status_code=404, detail="avis inconnu")
        return avis[reference]

    return app


app = creer_app()
