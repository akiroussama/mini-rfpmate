"""Mardi 8 décembre · La veille, en petit (À VOUS).

Trois gestes de la veille de RFP Mate, en une centaine de lignes :
  1. recevoir un avis, et garder son brut avec une empreinte ;
  2. refuser un doublon, et regrouper le même avis lu sur deux sources ;
  3. faire résumer l'avis par un modèle, et vérifier sa réponse comme une entrée utilisateur.
"""

import hashlib
import re
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

# ---------------------------------------------------------------- exercice 1


class AvisRecu(BaseModel):
    """Ce qu'un connecteur nous envoie : un avis lu sur une source."""

    # À VOUS (ex. 1) : quatre champs, et refuser tout champ inventé.
    #   source      : une des trois valeurs "banque-mondiale", "undb", "tuneps"
    #   identifiant : jamais vide
    #   titre       : jamais vide, 400 caractères au plus
    #   texte       : jamais vide
    pass


def empreinte(texte: str) -> str:
    """L'empreinte SHA-256 du texte, après avoir réduit les espaces. Même avis, même empreinte."""
    # À VOUS (ex. 1) : " ".join(texte.split()) réduit les espaces ; hashlib.sha256(...).hexdigest() fait le reste.
    raise NotImplementedError("ex. 1")


# ---------------------------------------------------------------- exercice 2


class AvisDejaRecu(Exception):
    """Cette source nous a déjà envoyé cet identifiant."""


class Veille:
    """Les avis reçus, en mémoire. Rien n'est jamais effacé."""

    def __init__(self):
        self.avis: dict[tuple[str, str], dict] = {}     # (source, identifiant) -> fiche
        self.groupes: dict[str, str] = {}               # empreinte -> clé du premier avis

    def recevoir(self, avis: AvisRecu) -> dict:
        # Ex. 1 : on range l'avis et on rend sa fiche, avec son empreinte.
        cle = (avis.source, avis.identifiant)
        e = empreinte(avis.texte)
        # À VOUS (ex. 2) :
        #   - si cle est déjà dans self.avis : lever AvisDejaRecu, sans rien écraser ;
        #   - le groupe d'un avis est "source/identifiant" du PREMIER avis reçu avec la même empreinte
        #     (indice : self.groupes.setdefault).
        premier = f"{avis.source}/{avis.identifiant}"
        fiche = {**avis.model_dump(), "empreinte": e, "groupe": premier}
        self.avis[cle] = fiche
        return fiche


app = FastAPI(title="Veille")
veille = Veille()


@app.post("/veille", status_code=201)
def recevoir(avis: AvisRecu) -> dict:
    # À VOUS (ex. 2) : l'erreur métier AvisDejaRecu doit devenir un HTTP 409.
    return veille.recevoir(avis)


@app.get("/veille")
def lister() -> list[dict]:
    return list(veille.avis.values())


# ---------------------------------------------------------------- exercice 3

VERBES = ("Concevoir", "Développer", "Fournir", "Déployer", "Maintenir", "Moderniser", "Auditer", "Former")


class Resume(BaseModel):
    """Ce que le modèle doit rendre. Il ne recopie pas de citation : il choisit un numéro d'extrait."""

    # À VOUS (ex. 3) : quatre champs, aucun champ inventé.
    #   verbe                : un des VERBES (Literal[VERBES])
    #   objet                : de 3 à 80 caractères
    #   domaine_informatique : un booléen
    #   extrait              : un entier, au moins 1
    pass


class ResumeRefuse(Exception):
    """Le résumé est bien formé, mais il dit quelque chose que l'avis ne dit pas."""


def extraits(texte: str) -> dict[int, str]:
    """L'avis découpé en extraits numérotés à partir de 1 : une ligne non vide par extrait."""
    # À VOUS (ex. 3) : texte.splitlines(), strip(), enumerate(..., start=1).
    raise NotImplementedError("ex. 3")


def verifier(resume: Resume, texte: str) -> str:
    """Rend la phrase « verbe objet » si le résumé tient, lève ResumeRefuse sinon."""
    # À VOUS (ex. 3) : deux refus, puis la phrase.
    #   - un numéro d'extrait qui n'existe pas dans extraits(texte) -> ResumeRefuse
    #   - un nombre de l'objet (re.findall(r"\d+", ...)) absent du texte -> ResumeRefuse
    raise NotImplementedError("ex. 3")


# ---------------------------------------------------------------- défi

# Le filtre écrit en cinq minutes par un stagiaire. Il retient trop, et il n'a que deux réponses.
# DÉFI (8 min, chronométré) : faites passer les 8 cas de test_defi_domaine.
#   - mots entiers seulement (« sig » ne doit pas trouver « signature ») : re.search(rf"\b{re.escape(m)}\b", t)
#   - des exclus (« adduction », « métallique », « logistique », « capacity building »…)
#   - un terme ET un exclu : « à vérifier », une personne tranche.
MOTS = ("réseau", "portail", "plateforme", "système", "building", "sig", "logiciel")


def domaine(titre: str) -> Literal["remplie", "non remplie", "à vérifier"]:
    t = titre.lower()
    return "remplie" if any(m in t for m in MOTS) else "non remplie"
