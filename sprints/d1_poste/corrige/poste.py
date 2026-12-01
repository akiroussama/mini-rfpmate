"""D1 · Le corrigé. À ouvrir après dix minutes seul et les trois indices."""

import sys
import tomllib
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path


def version_python() -> str:
    """La version de Python qui exécute ce code, sous la forme « 3.14 »."""
    return f"{sys.version_info.major}.{sys.version_info.minor}"


def dans_un_environnement() -> bool:
    """Vrai si ce code tourne dans un environnement virtuel, comme le `.venv` du projet."""
    # Dans un environnement virtuel, `prefix` désigne l'environnement
    # et `base_prefix` le Python qui a servi à le créer.
    return sys.prefix != sys.base_prefix


def version_installee(nom: str) -> str | None:
    """La version installée de la bibliothèque `nom`, ou None si elle est absente."""
    try:
        return version(nom)
    except PackageNotFoundError:
        return None


def version_verrouillee(nom: str, verrou: Path) -> str | None:
    """La version de `nom` écrite dans le fichier `uv.lock`, ou None si elle n'y est pas."""
    # `tomllib` lit des octets : le fichier s'ouvre en mode binaire.
    with open(verrou, "rb") as fichier:
        contenu = tomllib.load(fichier)
    for paquet in contenu["package"]:
        if paquet["name"] == nom:
            return paquet["version"]
    return None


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
