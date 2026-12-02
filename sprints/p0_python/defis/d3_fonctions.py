"""Défi 3 · Des fonctions qui ne mentent pas (après le cycle 3). 10 minutes.

Les tests :  uv run pytest sprints/p0_python/defis/verifier_d3.py
"""

from datetime import date


class DateIllisible(ValueError):
    """Levée quand un texte n'est pas une date ISO. Elle garde la ligne fautive."""

    # À compléter : le constructeur reçoit (numero: int, texte: str), garde les deux
    # dans self.numero et self.texte, et son message est :
    #   ligne 2 : « 15/03/2027 » n'est pas une date


def lire_lot(lignes: list[str]) -> list[date]:
    """Lit une date ISO par ligne (« 2027-03-15 »), espaces autour ignorés,
    lignes vides sautées. À la première ligne illisible, lève DateIllisible avec
    son numéro (la première ligne est la ligne 1), en gardant l'erreur d'origine
    comme cause (`raise ... from ...`).
    """
    raise NotImplementedError


def lire_tout(lignes: list[str]) -> tuple[list[date], list[str]]:
    """Comme lire_lot, mais ne s'arrête pas : rend (les dates lues, les messages
    d'erreur), dans l'ordre. Un agent qui traite 200 avis ne s'arrête pas au troisième.
    """
    raise NotImplementedError


def noter(message: str, journal: list[str] | None = None) -> list[str]:
    """Ajoute message au journal et le rend. Sans journal, en crée un nouveau à
    chaque appel (souvenez-vous de l'extrait 2 de « Devine la sortie »).
    journal ne se passe que par son nom : noter("x", journal=j), jamais noter("x", j).
    """
    raise NotImplementedError
