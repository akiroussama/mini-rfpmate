"""Corrigé du défi 3, à recopier à la place de d3_fonctions.py en dernier recours."""

from datetime import date


class DateIllisible(ValueError):
    def __init__(self, numero: int, texte: str):
        super().__init__(f"ligne {numero} : « {texte} » n'est pas une date")
        self.numero = numero
        self.texte = texte


def lire_lot(lignes: list[str]) -> list[date]:
    dates = []
    for numero, ligne in enumerate(lignes, start=1):  # enumerate : l'index sans compteur à la main
        texte = ligne.strip()
        if not texte:
            continue
        try:
            dates.append(date.fromisoformat(texte))
        except ValueError as erreur:
            raise DateIllisible(numero, texte) from erreur
    return dates


def lire_tout(lignes: list[str]) -> tuple[list[date], list[str]]:
    dates, erreurs = [], []
    for numero, ligne in enumerate(lignes, start=1):
        try:
            # On réutilise lire_lot sur une seule ligne, puis on corrige le numéro.
            dates.extend(lire_lot([ligne]))
        except DateIllisible as erreur:
            erreurs.append(str(DateIllisible(numero, erreur.texte)))
    return dates, erreurs


def noter(message: str, *, journal: list[str] | None = None) -> list[str]:
    if journal is None:  # la valeur par défaut est créée à chaque appel, pas une fois pour toutes
        journal = []
    journal.append(message)
    return journal
