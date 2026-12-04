"""S1.3 · Fourni : la même demande, en texte libre puis avec un schéma strict.

    uv run python sprints/s1_3_schema/essayer.py --fictif
    uv run --env-file .env python sprints/s1_3_schema/essayer.py

Premier appel : une question sur l'extrait de l'avis ONFE, sans schéma. Second appel :
le même extrait, avec le schéma de votre classe `Releve`. Avec --fictif, ou tant que
MODELE_URL, MODELE_NOM ou MODELE_CLE est vide, c'est le faux modèle qui répond.
Ce script se sert de vos fonctions `format_de_reponse` et `lire_objet` : il ne
marche que lorsque `releve.py` est écrit.
"""

import os
import sys
from datetime import date

import httpx

from faux_modele import NOM, URL_FACTICE, transport
from releve import Releve, ReponseInvalide, format_de_reponse, lire_objet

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
CONSIGNE = (
    "Tu relèves des champs dans un extrait d'avis d'appel d'offres. "
    "Si l'extrait ne donne pas un champ, réponds null pour ce champ."
)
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


def appeler(demande: dict, client: httpx.Client, url: str, cle: str) -> dict:
    """Un appel : le corps de la demande part, tout le corps de la réponse revient."""
    reponse = client.post(
        f"{url}/chat/completions", headers={"Authorization": f"Bearer {cle}"}, json=demande
    )
    reponse.raise_for_status()
    return reponse.json()


def main(arguments: list[str]) -> int:
    # Une console ancienne ne sait pas afficher tous les caractères : on remplace plutôt que planter.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    client, url, modele, cle = brancher("--fictif" in arguments)
    try:
        libre = {
            "model": modele,
            "messages": [{"role": "user", "content": f"{EXTRAIT}\n\nQuestion : {QUESTION}"}],
        }
        print("\nSans schéma")
        print(f"  texte reçu : {appeler(libre, client, url, cle)['choices'][0]['message']['content']}")

        structuree = {
            "model": modele,
            "messages": [
                {"role": "system", "content": CONSIGNE},
                {"role": "user", "content": EXTRAIT},
            ],
            "response_format": format_de_reponse(Releve),
        }
        corps = appeler(structuree, client, url, cle)
        print("\nAvec le schéma strict de votre classe Releve")
        print(f"  texte reçu : {corps['choices'][0]['message']['content']}")
        releve = lire_objet(corps, Releve)
        print("  objet validé :")
        for nom, valeur in releve.model_dump().items():
            print(f"    {nom:13}= {valeur!r}")
        if releve.date_limite is not None:
            restants = (releve.date_limite - date.today()).days
            print(f"  un calcul que seule une vraie date permet : {restants} jours avant la date limite")
    except NotImplementedError:
        print("Écrivez d'abord `releve.py` : ce script appelle vos fonctions.")
        return 1
    except ReponseInvalide as erreur:
        print(f"  Votre code a refusé cette réponse : {erreur}")
        return 1
    except httpx.HTTPStatusError as erreur:
        code = erreur.response.status_code
        print(f"Le fournisseur a répondu par une erreur HTTP {code}. {AIDES.get(code, '')}")
        print(erreur.response.text[:600])
        return 1
    except httpx.HTTPError as erreur:
        print(f"Le fournisseur est injoignable : {erreur!r}")
        print("Vérifiez MODELE_URL et votre connexion. Les tests, eux, passent sans réseau.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
