"""D4 · Fourni : poser une question au modèle depuis le terminal.

    uv run python sprints/d4_appel/parler.py --fictif
    uv run --env-file .env python sprints/d4_appel/parler.py
    uv run --env-file .env python sprints/d4_appel/parler.py "Votre question"
    uv run --env-file .env python sprints/d4_appel/parler.py --modeles

Chaque question part avec le même extrait de l'avis ONFE. Avec --fictif, ou tant que
MODELE_URL, MODELE_NOM ou MODELE_CLE est vide, c'est le faux modèle qui répond.
Ce script se sert de votre fonction `demander` : il ne marche que lorsque
`appel.py` est écrit.
"""

import os
import sys

import httpx

from appel import demander
from faux_modele import NOM, URL_FACTICE, transport

# La référence et deux phrases de l'avis fictif ONFE, mot pour mot.
# Les crochets marquent ce qui a été coupé.
EXTRAIT = (
    "AVIS D'APPEL D'OFFRES INTERNATIONAL N° ONFE/BM/2026/AOI-03 (fictif)\n"
    "[...] Toute offre doit être accompagnée d'une garantie de l'offre de quarante-cinq mille "
    "dollars des États-Unis (45 000 USD) ou son équivalent [...]\n"
    "Les offres doivent être remises au plus tard le jeudi 17 décembre 2026 "
    "à 11 heures (heure de Tunis). [...]"
)
QUESTION = "Quelle est la date limite de remise des offres ? Réponds en une phrase."
AIDES = {
    401: "La clé est absente ou refusée : vérifiez MODELE_CLE dans .env.",
    403: "Cette clé n'a pas le droit d'utiliser ce modèle.",
    404: "Adresse ou modèle inconnu : vérifiez MODELE_URL et MODELE_NOM, puis lancez --modeles.",
    429: "Trop de demandes, ou plafond de dépense atteint : attendez une minute, puis prévenez Oussama.",
}


def construire_question(mots: list[str]) -> str:
    """L'extrait de l'avis, puis la question : celle du terminal, sinon la question par défaut."""
    question = " ".join(mots).strip() or QUESTION
    return f"Voici un extrait d'un avis d'appel d'offres fictif.\n\n{EXTRAIT}\n\nQuestion : {question}"


def _reglages(pour_lister: bool, fictif: bool) -> tuple[httpx.Client, str, str, str]:
    url, modele, cle = (
        os.environ.get(nom, "").strip() for nom in ("MODELE_URL", "MODELE_NOM", "MODELE_CLE")
    )
    url = url.rstrip("/")  # une adresse finie par « / » donnerait « //chat/completions »
    if fictif:
        print("[faux modèle : demandé par --fictif]")
    # Pour lister les modèles, l'adresse et la clé suffisent : on ne connaît pas encore le nom.
    elif url and cle and (modele or pour_lister):
        print(f"[vrai fournisseur : {url}]" if pour_lister else f"[vrai modèle : {modele}]")
        return httpx.Client(timeout=60), url, modele, cle
    else:
        print("[faux modèle : MODELE_URL, MODELE_NOM ou MODELE_CLE est vide]")
    return httpx.Client(transport=transport()), URL_FACTICE, NOM, "cle-de-test"


def _lister_les_modeles(client: httpx.Client, url: str, cle: str) -> None:
    reponse = client.get(f"{url}/models", headers={"Authorization": f"Bearer {cle}"})
    reponse.raise_for_status()
    for nom in sorted(modele["id"] for modele in reponse.json()["data"]):
        print(nom)


def main(arguments: list[str]) -> int:
    # Une console ancienne ne sait pas afficher tous les caractères : on remplace plutôt que planter.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    fictif = "--fictif" in arguments
    pour_lister = "--modeles" in arguments
    mots = [mot for mot in arguments if mot not in ("--fictif", "--modeles")]
    client, url, modele, cle = _reglages(pour_lister, fictif)
    try:
        if pour_lister:
            _lister_les_modeles(client, url, cle)
        else:
            print(demander(construire_question(mots), client, url=url, modele=modele, cle=cle))
    except NotImplementedError:
        print("Écrivez d'abord `appel.py` : ce script appelle votre fonction `demander`.")
        return 1
    except httpx.HTTPStatusError as erreur:
        code = erreur.response.status_code
        print(f"Le fournisseur a répondu par une erreur HTTP {code}. {AIDES.get(code, '')}")
        print(erreur.response.text[:400])
        return 1
    except httpx.HTTPError as erreur:
        print(f"Le fournisseur est injoignable : {erreur!r}")
        print("Vérifiez MODELE_URL et votre connexion. Les tests, eux, passent sans réseau.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
