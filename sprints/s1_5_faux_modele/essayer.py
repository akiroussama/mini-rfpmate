"""S1.5 · Fourni : la même question, cinq fois de suite.

    uv run python sprints/s1_5_faux_modele/essayer.py --fictif
    uv run --env-file .env python sprints/s1_5_faux_modele/essayer.py

D'abord cinq appels à votre faux modèle. Puis cinq appels au vrai modèle, si le
fichier .env est rempli et sans --fictif. Pour chacun : les cinq réponses, le nombre
de formulations différentes, la durée et les tokens comptés. Ce script se sert de
votre classe `FauxModele` : il ne marche que lorsque `faux_modele.py` est écrit.
"""

import os
import sys
import time

import httpx

from faux_modele import NOM, URL_FACTICE, FauxModele

FOIS = 5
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
    400: "Le fournisseur refuse cette demande : son message, ci-dessous, dit ce qu'il n'accepte pas.",
    401: "La clé est absente ou refusée : vérifiez MODELE_CLE dans .env.",
    403: "Cette clé n'a pas le droit d'utiliser ce modèle.",
    404: "Adresse ou modèle inconnu : vérifiez MODELE_URL et MODELE_NOM.",
    429: "Trop de demandes, ou plafond de dépense atteint : attendez une minute, puis prévenez Oussama.",
}


def transport() -> httpx.MockTransport:
    """Votre faux modèle, avec une règle pour la question de ce script."""
    return FauxModele(regles={"date limite": "La date limite est le 17 décembre 2026."}).transport()


def brancher(fictif: bool) -> tuple[httpx.Client, str, str, str]:
    """Le client HTTP et les trois réglages : ceux de l'environnement, sinon ceux du faux modèle."""
    url, modele, cle = (
        os.environ.get(nom, "").strip() for nom in ("MODELE_URL", "MODELE_NOM", "MODELE_CLE")
    )
    url = url.rstrip("/")  # une adresse finie par « / » donnerait « //chat/completions »
    if fictif:
        print("[faux modèle : demandé par --fictif]")
    elif url and modele and cle:
        print(f"[vrai modèle : {modele}]")
        return httpx.Client(timeout=60), url, modele, cle
    else:
        print("[faux modèle : MODELE_URL, MODELE_NOM ou MODELE_CLE est vide]")
    return httpx.Client(transport=transport()), URL_FACTICE, NOM, "cle-de-test"


def appeler(messages: list[dict], client: httpx.Client, url: str, modele: str, cle: str) -> dict:
    """Un appel : la liste de messages part, tout le corps de la réponse revient."""
    reponse = client.post(
        f"{url}/chat/completions",
        headers={"Authorization": f"Bearer {cle}"},
        json={"model": modele, "messages": messages},
    )
    reponse.raise_for_status()
    return reponse.json()


def cinq_fois(titre: str, branchement: tuple) -> None:
    """Cinq appels identiques : affiche les réponses, puis ce qui a varié, la durée et les tokens."""
    print(f"\n{titre}")
    messages = [{"role": "user", "content": f"{EXTRAIT}\n\nQuestion : {QUESTION}"}]
    reponses, entree, sortie = [], 0, 0
    debut = time.perf_counter()
    for numero in range(1, FOIS + 1):
        corps = appeler(messages, *branchement)
        texte = (corps["choices"][0]["message"].get("content") or "").strip()
        usage = corps.get("usage") or {}
        entree += usage.get("prompt_tokens", 0)
        sortie += usage.get("completion_tokens", 0)
        reponses.append(texte)
        print(f"  {numero}. {texte}")
    duree = time.perf_counter() - debut
    print(f"  formulations différentes : {len(set(reponses))} sur {FOIS}")
    print(f"  durée des {FOIS} appels       : {duree:.2f} s")
    print(f"  tokens comptés           : {entree} en entrée, {sortie} en sortie")


def main(arguments: list[str]) -> int:
    # Une console ancienne ne sait pas afficher tous les caractères : on remplace plutôt que planter.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    branchement = brancher("--fictif" in arguments)
    try:
        cinq_fois("Votre faux modèle", (httpx.Client(transport=transport()), URL_FACTICE, NOM, "cle-de-test"))
        if branchement[1] != URL_FACTICE:
            cinq_fois(f"Le vrai modèle, {branchement[2]}", branchement)
        else:
            print("\nPour comparer avec un vrai modèle : remplissez .env, puis relancez sans --fictif.")
    except NotImplementedError:
        print("Écrivez d'abord `faux_modele.py` : ce script appelle votre classe.")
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
