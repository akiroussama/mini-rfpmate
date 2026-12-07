"""S1.2 · Fourni : mesurer ce qu'un appel consomme, et ce qu'il coûte.

    uv run python sprints/s1_2_tokens/essayer.py --fictif
    uv run --env-file .env python sprints/s1_2_tokens/essayer.py
    uv run --env-file .env python sprints/s1_2_tokens/essayer.py 2.00 8.00

Deux appels : la question avec l'extrait de l'avis ONFE, puis la même question avec
l'extrait répété dix fois. Les deux nombres sont les prix de votre modèle, par million
de tokens : l'entrée, puis la sortie. Sans eux, le script prend des prix d'exemple.
Avec --fictif, ou tant que MODELE_URL, MODELE_NOM ou MODELE_CLE est vide, c'est le
faux modèle qui répond. Ce script se sert de vos fonctions `estimer_tokens` et
`cout_appel` : il ne marche que lorsque `cout.py` est écrit.
"""

import os
import sys

import httpx

from cout import cout_appel, estimer_tokens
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
PRIX_D_EXEMPLE = (2.00, 8.00)
AIDES = {
    400: "Le fournisseur refuse cette demande : son message, ci-dessous, dit ce qu'il n'accepte pas.",
    401: "La clé est absente ou refusée : vérifiez MODELE_CLE dans .env.",
    403: "Cette clé n'a pas le droit d'utiliser ce modèle.",
    404: "Adresse ou modèle inconnu : vérifiez MODELE_URL et MODELE_NOM.",
    429: "Trop de demandes, ou plafond de dépense atteint : attendez une minute, puis prévenez Oussama.",
}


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


def lire_les_prix(mots: list[str]) -> tuple[float, float, bool]:
    """Les deux prix du terminal, sinon les prix d'exemple. Le troisième élément dit lequel des deux."""
    try:
        entree, sortie = (float(mot.replace(",", ".")) for mot in mots)
    except ValueError:
        return (*PRIX_D_EXEMPLE, True)
    return entree, sortie, False


def mesurer(titre: str, texte: str, prix: tuple[float, float], branchement: tuple) -> int:
    """Estime, appelle, puis affiche le compte du fournisseur et le coût. Rend les tokens d'entrée."""
    print(f"\n{titre} · {len(texte)} caractères envoyés")
    print(f"  estimation avant l'appel : {estimer_tokens(texte)} tokens")
    corps = appeler([{"role": "user", "content": texte}], *branchement)
    usage = corps.get("usage")
    if not usage:
        print("  ce fournisseur ne renvoie pas le champ `usage` : aucun compte, aucun coût")
        return 0
    entree, sortie = usage["prompt_tokens"], usage["completion_tokens"]
    print(f"  compte du fournisseur    : {entree} tokens en entrée, {sortie} en sortie")
    reflexion = (usage.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0
    if reflexion:
        print(f"  dont {reflexion} tokens de réflexion : payés en sortie, absents de la réponse")
    cout = cout_appel(usage, *prix)
    print(f"  coût de cet appel        : {cout:.6f} · mille appels pareils : {1000 * cout:.2f}")
    print(f"  réponse                  : {corps['choices'][0]['message']['content']}")
    return entree


def main(arguments: list[str]) -> int:
    # Une console ancienne ne sait pas afficher tous les caractères : on remplace plutôt que planter.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    *prix, d_exemple = lire_les_prix([mot for mot in arguments if mot != "--fictif"])
    branchement = brancher("--fictif" in arguments)
    try:
        une_fois = f"{EXTRAIT}\n\nQuestion : {QUESTION}"
        dix_fois = "\n\n".join([EXTRAIT] * 10) + f"\n\nQuestion : {QUESTION}"
        petit = mesurer("Premier appel : l'extrait et la question", une_fois, tuple(prix), branchement)
        grand = mesurer("Deuxième appel : l'extrait dix fois, et la même question", dix_fois, tuple(prix), branchement)
        if petit and grand:
            print(f"\nLe second appel envoie {grand / petit:.1f} fois plus de tokens, pour la même question.")
    except NotImplementedError:
        print("Écrivez d'abord `cout.py` : ce script appelle vos fonctions.")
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
    if d_exemple:
        print(
            f"\n[Prix d'exemple : {PRIX_D_EXEMPLE[0]:.2f} en entrée et {PRIX_D_EXEMPLE[1]:.2f} en sortie, "
            "par million de tokens. Pour les prix de votre modèle : essayer.py 0.40 1.60]"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
