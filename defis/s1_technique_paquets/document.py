"""Défi S1 technique · Fourni : un long document d'essai.

Quarante pages. Trois lignes viennent de l'avis fictif ONFE, mot pour mot : le titre
et la garantie en page 1, la date limite en page 27. Tout le reste est du texte de
remplissage, inventé pour l'exercice et fabriqué par ce fichier : il ne dit rien.
La page 33 est une annexe trop longue pour tenir dans un seul paquet.
"""

TITRE = "AVIS D'APPEL D'OFFRES INTERNATIONAL N° ONFE/BM/2026/AOI-03 (fictif)"
GARANTIE = (
    "Toute offre doit être accompagnée d'une garantie de l'offre de quarante-cinq mille "
    "dollars des États-Unis (45 000 USD) ou son équivalent."
)
ECHEANCE = (
    "Les offres doivent être remises au plus tard le jeudi 17 décembre 2026 "
    "à 11 heures (heure de Tunis)."
)
PAGE_DE_L_ECHEANCE = 27
PAGE_TROP_LONGUE = 33

_SUJETS = ("Le soumissionnaire", "L'acheteur", "Le titulaire", "La commission d'évaluation", "Le chef de projet")
_VERBES = ("remet", "vérifie", "conserve", "transmet", "signe", "met à jour")
_OBJETS = (
    "le bordereau des prix",
    "le planning de reprise des données",
    "la liste du personnel proposé",
    "le plan de formation des agents",
    "le procès-verbal de réception",
    "le registre des anomalies",
    "la description des interfaces",
)
_CADRES = (
    "avant le démarrage des prestations",
    "à chaque étape du projet",
    "selon le modèle donné en annexe",
    "sous la forme demandée par l'acheteur",
    "en deux exemplaires",
)


def _clause(page: int, rang: int) -> str:
    """Une clause de remplissage. Elle dépend seulement du numéro de page et de son rang."""
    n = page * 31 + rang * 7
    return (
        f"Clause {page}.{rang} (texte de remplissage, inventé pour l'exercice). "
        f"{_SUJETS[n % 5]} {_VERBES[n % 6]} {_OBJETS[n % 7]} {_CADRES[(n // 3) % 5]}. "
        f"{_SUJETS[(n + 2) % 5]} {_VERBES[(n + 1) % 6]} ensuite {_OBJETS[(n + 3) % 7]} {_CADRES[(n + 1) % 5]}."
    )


def _page(numero: int) -> str:
    lignes = [_clause(numero, rang) for rang in range(1, 11 + numero % 4)]
    if numero == 1:
        lignes = [TITRE, GARANTIE, *lignes]
    if numero == PAGE_DE_L_ECHEANCE:
        lignes.insert(5, ECHEANCE)
    if numero == PAGE_TROP_LONGUE:
        # Une annexe : un tableau de 420 lignes, recopié tel quel par le lecteur de PDF.
        lignes += [
            f"Ligne {rang:03d} de l'annexe (remplissage) : {_OBJETS[rang % 7]}, {_CADRES[rang % 5]}."
            for rang in range(1, 421)
        ]
    return "\n".join(lignes) + "\n"


def pages() -> list[str]:
    """Les quarante pages du document, dans l'ordre. La première est la page 1."""
    return [_page(numero) for numero in range(1, 41)]
