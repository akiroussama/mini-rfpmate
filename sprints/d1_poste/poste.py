"""D1 · L'exercice : savoir ce qui tourne vraiment sur votre poste.

Quatre petites fonctions à écrire. La bibliothèque standard suffit :
`sys`, `importlib.metadata` et `tomllib`.

Les tests :      uv run pytest sprints/d1_poste
Le diagnostic :  uv run python sprints/d1_poste/poste.py
"""

from pathlib import Path


def version_python() -> str:
    """La version de Python qui exécute ce code, sous la forme « 3.14 »."""
    raise NotImplementedError("À écrire")


def dans_un_environnement() -> bool:
    """Vrai si ce code tourne dans un environnement virtuel, comme le `.venv` du projet."""
    raise NotImplementedError("À écrire")


def version_installee(nom: str) -> str | None:
    """La version installée de la bibliothèque `nom`, ou None si elle est absente."""
    raise NotImplementedError("À écrire")


def version_verrouillee(nom: str, verrou: Path) -> str | None:
    """La version de `nom` écrite dans le fichier `uv.lock`, ou None si elle n'y est pas."""
    raise NotImplementedError("À écrire")


# ----------------------------------------------------------------------------
# Fourni : le diagnostic du poste. Rien à modifier sous cette ligne.
# En cas de blocage, joignez ce qu'il affiche à votre message.
# ----------------------------------------------------------------------------

VERROU = Path(__file__).resolve().parents[2] / "uv.lock"


def diagnostic() -> str:
    lignes = [
        f"Python {version_python()}",
        f"Environnement du projet : {'oui' if dans_un_environnement() else 'non'}",
    ]
    for nom in ("httpx", "pydantic", "pytest"):
        installee = version_installee(nom)
        verrouillee = version_verrouillee(nom, VERROU)
        accord = "d'accord" if installee == verrouillee else "ÉCART"
        lignes.append(f"{nom} : installée {installee}, verrouillée {verrouillee}, {accord}")
    return "\n".join(lignes)


if __name__ == "__main__":
    print(diagnostic())
