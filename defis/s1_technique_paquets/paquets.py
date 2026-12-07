"""Défi S1 technique · À vous : découper un long document en paquets.

Un modèle ne lit pas un document sans limite, et tout ce qu'on lui envoie se paie.
Un document trop long part donc en plusieurs demandes : des paquets de pages, chacun
sous un seuil. Deux fonctions à écrire : `decouper`, puis `estimer`.
"""

import math
from dataclasses import dataclass

# Le seuil de la vraie app, d'après son document d'explication.
TAILLE_MAX = 30_000
CARACTERES_PAR_TOKEN = 4


@dataclass(frozen=True)
class Morceau:
    """Fourni. Un morceau de page : le numéro de sa page, à partir de 1, et son texte."""

    page: int
    texte: str


def decouper(pages: list[str], taille_max: int = TAILLE_MAX) -> list[list[Morceau]]:
    """Les pages d'un document, rangées en paquets. Un paquet est une liste de morceaux.

    Les règles, que les tests vérifient :
    - la taille d'un paquet est la somme des longueurs de ses morceaux, et ne dépasse
      jamais `taille_max` ;
    - rien n'est perdu, rien n'est ajouté, l'ordre est gardé : les textes des morceaux,
      mis bout à bout, redonnent le document ;
    - un paquet se remplit dans l'ordre des pages : une page y entre si elle tient
      encore, sinon elle ouvre le paquet suivant ;
    - une page qui tient dans un paquet n'est jamais coupée ;
    - une page plus longue que `taille_max` est coupée en morceaux : chacun s'arrête
      juste après le dernier saut de ligne qui tient, ou à `taille_max` caractères
      s'il n'y a aucun saut de ligne ;
    - une page vide ne donne aucun morceau ;
    - `taille_max` vaut au moins 1, sinon ValueError.
    """
    raise NotImplementedError("À écrire")


def texte_du_paquet(paquet: list[Morceau]) -> str:
    """Fourni. Le texte d'un paquet tel qu'il part : chaque morceau sous l'en-tête de sa page."""
    return "\n\n".join(f"[page {morceau.page}]\n{morceau.texte.strip()}" for morceau in paquet)


def estimer(paquet: list[Morceau], consigne: str) -> int:
    """Les tokens d'entrée prévus pour l'appel de ce paquet, avant de l'envoyer.

    Un token pour quatre caractères, arrondi au-dessus, sur tout ce qui part : la
    consigne, puis le texte du paquet rendu par `texte_du_paquet`.
    """
    raise NotImplementedError("À écrire")
