"""S1.1 · Fourni : une conversation en trois appels, depuis le terminal.

    uv run python sprints/s1_1_messages/essayer.py --fictif
    uv run --env-file .env python sprints/s1_1_messages/essayer.py

Premier appel : on donne la référence de l'avis. Deuxième appel : on la redemande
sans renvoyer le passé. Troisième appel : on la redemande en renvoyant tout.
Avec --fictif, ou tant que MODELE_URL, MODELE_NOM ou MODELE_CLE est vide, c'est le
faux modèle qui répond. Ce script se sert de vos fonctions `conversation` et
`ajouter_reponse` : il ne marche que lorsque `messages.py` est écrit.
"""

import os
import sys

import httpx

from faux_modele import NOM, URL_FACTICE, transport
from messages import ajouter_reponse, conversation

CONSIGNE = "Tu es l'assistant d'une équipe qui répond à des appels d'offres. Tu réponds en une phrase."
DIRE = "La référence de mon avis est ONFE/BM/2026/AOI-03."
DEMANDER = "Quelle est la référence de mon avis ?"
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


def appeler(messages: list[dict], client: httpx.Client, url: str, modele: str, cle: str) -> str:
    """Un appel : la liste de messages part, le texte de la réponse revient."""
    reponse = client.post(
        f"{url}/chat/completions",
        headers={"Authorization": f"Bearer {cle}"},
        json={"model": modele, "messages": messages},
    )
    reponse.raise_for_status()
    return reponse.json()["choices"][0]["message"]["content"]


def montrer(titre: str, messages: list[dict], reponse: str) -> None:
    print(f"\n{titre} · {len(messages)} messages envoyés")
    print(f"  user      : {messages[-1]['content']}")
    print(f"  assistant : {reponse}")


def main(arguments: list[str]) -> int:
    # Une console ancienne ne sait pas afficher tous les caractères : on remplace plutôt que planter.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    client, url, modele, cle = brancher("--fictif" in arguments)
    try:
        premier = conversation(CONSIGNE, [], DIRE)
        reponse_1 = appeler(premier, client, url, modele, cle)
        montrer("Premier appel", premier, reponse_1)

        sans_passe = conversation(CONSIGNE, [], DEMANDER)
        montrer("Deuxième appel, sans le passé", sans_passe, appeler(sans_passe, client, url, modele, cle))

        avec_passe = conversation(CONSIGNE, [(DIRE, reponse_1)], DEMANDER)
        reponse_3 = appeler(avec_passe, client, url, modele, cle)
        montrer("Troisième appel, avec le passé", avec_passe, reponse_3)

        fin = ajouter_reponse(avec_passe, reponse_3)
        print(f"\nLa conversation tient maintenant en {len(fin)} messages, tous dans votre code.")
    except NotImplementedError:
        print("Écrivez d'abord `messages.py` : ce script appelle vos fonctions.")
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
