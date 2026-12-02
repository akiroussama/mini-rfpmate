"""Corrigé du défi 2, à recopier à la place de d2_collections.py en dernier recours."""


def par_organisme(avis: list[dict]) -> dict[str, list[str]]:
    groupes: dict[str, list[str]] = {}
    for a in avis:
        organisme = a["reference"].split("/", 1)[0]
        groupes.setdefault(organisme, []).append(a["reference"])
    # sorted() rend une nouvelle liste ; list.sort() trierait sur place.
    return {org: sorted(refs) for org, refs in sorted(groupes.items())}


def doublons(references: list[str]) -> list[str]:
    vus: set[str] = set()
    resultat: list[str] = []
    for brute in references:
        ref = brute.strip().upper()
        if ref in vus and ref not in resultat:
            resultat.append(ref)
        vus.add(ref)
    return resultat


def plus_gros(avis: list[dict], n: int) -> list[str]:
    avec_budget = [a for a in avis if a.get("budget") is not None]  # 0 reste dedans
    # Une clé de tri en tuple : budget décroissant (le signe moins), puis référence.
    tries = sorted(avec_budget, key=lambda a: (-a["budget"], a["reference"]))
    return [a["reference"] for a in tries[:n]]
