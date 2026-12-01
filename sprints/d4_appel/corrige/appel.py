"""D4 · Le corrigé. À ouvrir après dix minutes seul et les trois indices."""

import httpx


def construire_requete(question: str, modele: str) -> dict:
    """Le corps de la demande : le nom du modèle, et un seul message de rôle « user »."""
    return {
        "model": modele,
        "messages": [{"role": "user", "content": question}],
    }


def lire_reponse(corps: dict) -> str:
    """Le texte de la réponse. Lève ValueError si le modèle n'a rien rendu."""
    choix = corps.get("choices") or []
    if not choix:
        raise ValueError("le modèle n'a rien rendu")
    return choix[0]["message"]["content"]


def demander(question: str, client: httpx.Client, *, url: str, modele: str, cle: str) -> str:
    """Envoie `question` au modèle et rend le texte de sa réponse.

    `url` est l'adresse de base du fournisseur, par exemple https://api.openai.com/v1.
    Une réponse en erreur (401, 429, 500...) lève httpx.HTTPStatusError.
    """
    reponse = client.post(
        f"{url.rstrip('/')}/chat/completions",
        headers={"Authorization": f"Bearer {cle}"},
        json=construire_requete(question, modele),
    )
    reponse.raise_for_status()  # un code 4xx ou 5xx devient une erreur Python
    return lire_reponse(reponse.json())
