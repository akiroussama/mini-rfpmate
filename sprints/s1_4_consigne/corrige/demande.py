"""S1.4 · Le corrigé. À ouvrir après dix minutes seul et les trois indices."""

import unicodedata
from dataclasses import dataclass

REMPLACANT = "[balise retirée]"


@dataclass(frozen=True)  # frozen : une demande ne se modifie pas après coup
class Demande:
    """Ce qu'on envoie à un modèle, en deux parties qui ne se mélangent pas."""

    consigne: str  # ce que nous demandons : c'est nous qui l'écrivons
    donnees: str  # ce que nous avons lu dans un document : personne ne l'a relu


def nettoyer(texte: str) -> str:
    """Le texte sans ses caractères invisibles : ceux de la catégorie Unicode « Cf »."""
    return "".join(caractere for caractere in texte if unicodedata.category(caractere) != "Cf")


def encadrer(donnees: str) -> str:
    """Les données entre deux balises, chacune sur sa ligne : <document>, les données, </document>.

    Une balise <document> ou </document> écrite dans les données est remplacée
    par REMPLACANT : les données ne doivent pas pouvoir sortir de leur cadre.
    """
    # On remplace, on n'efface pas : effacer la balise du milieu de « </docu</document>ment> »
    # recollerait une balise entière.
    sans_balise = donnees.replace("</document>", REMPLACANT).replace("<document>", REMPLACANT)
    return f"<document>\n{sans_balise}\n</document>"


def construire_messages(demande: Demande) -> list[dict]:
    """Deux messages : la consigne en rôle system, puis les données en rôle user.

    Les données sont nettoyées, puis encadrées. La consigne part telle quelle.
    Lève TypeError si on lui passe autre chose qu'une Demande, par exemple une chaîne.
    """
    if not isinstance(demande, Demande):
        raise TypeError("une Demande est attendue : la consigne et les données se passent à part")
    return [
        {"role": "system", "content": demande.consigne},
        {"role": "user", "content": encadrer(nettoyer(demande.donnees))},
    ]
