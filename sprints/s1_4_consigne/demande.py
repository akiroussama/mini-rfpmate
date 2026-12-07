"""S1.4 · L'exercice : ne jamais mêler ce qu'on demande et ce qu'on a lu.

Les tests :   uv run pytest sprints/s1_4_consigne
"""

import unicodedata
from dataclasses import dataclass

REMPLACANT = "[balise retirée]"


class Demande:
    """Ce qu'on envoie à un modèle, en deux parties qui ne se mélangent pas.

    À compléter. Deux champs, deux textes :
    - consigne : ce que nous demandons. C'est nous qui l'écrivons ;
    - donnees : ce que nous avons lu dans un document. Personne ne l'a relu.
    """


def nettoyer(texte: str) -> str:
    """Le texte sans ses caractères invisibles : ceux de la catégorie Unicode « Cf »."""
    raise NotImplementedError("À écrire")


def encadrer(donnees: str) -> str:
    """Les données entre deux balises, chacune sur sa ligne : <document>, les données, </document>.

    Une balise <document> ou </document> écrite dans les données est remplacée
    par REMPLACANT : les données ne doivent pas pouvoir sortir de leur cadre.
    """
    raise NotImplementedError("À écrire")


def construire_messages(demande: Demande) -> list[dict]:
    """Deux messages : la consigne en rôle system, puis les données en rôle user.

    Les données sont nettoyées, puis encadrées. La consigne part telle quelle.
    Lève TypeError si on lui passe autre chose qu'une Demande, par exemple une chaîne.
    """
    raise NotImplementedError("À écrire")
