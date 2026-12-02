"""Le jeu « Devine la sortie ». Lisez l'extrait dans le README, écrivez votre réponse, puis :

    uv run python sprints/p0_python/devine.py 3

Sans numéro, les quatre extraits s'exécutent l'un après l'autre.
"""

import sys


def extrait_1():
    def jours(n: int) -> int:
        return n * 2

    print(jours("15"))


def extrait_2():
    def ajouter(message: str, historique: list[str] = []) -> list[str]:
        historique.append(message)
        return historique

    ajouter("avis AOI-03")
    print(ajouter("avis AON-12"))


def extrait_3():
    garantie = 0
    print("renseignée" if garantie else "absente")
    print("renseignée" if garantie is not None else "absente")


def extrait_4():
    reponse = {"choices": [], "model": "faux-modele-1"}
    print(reponse.get("usage", "absent"))
    print(reponse["usage"])


EXTRAITS = [extrait_1, extrait_2, extrait_3, extrait_4]

if __name__ == "__main__":
    choix = [int(a) for a in sys.argv[1:]] or range(1, len(EXTRAITS) + 1)
    for n in choix:
        print(f"--- extrait {n}")
        try:
            EXTRAITS[n - 1]()
        except Exception as erreur:
            print(f"{type(erreur).__name__}: {erreur}")
