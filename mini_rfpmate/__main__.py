"""Fourni : le Mini RFP Mate en ligne de commande.

    uv run python -m mini_rfpmate --fictif
    uv run --env-file .env python -m mini_rfpmate
    uv run --env-file .env python -m mini_rfpmate donnees/onfe-extrait.txt

Lit le texte d'un avis, appelle votre fonction `relever`, puis affiche l'objet validé
et ce que l'appel a consommé. Sans chemin, il lit `donnees/onfe-extrait.txt`.
Avec --fictif, ou tant que MODELE_URL, MODELE_NOM ou MODELE_CLE est vide, c'est le
faux fournisseur qui répond. Cette commande ne marche que lorsque la mission S1 est écrite.
"""

import os
import sys
from datetime import date
from pathlib import Path

import httpx

from mini_rfpmate.avis import CONSIGNE, AvisReleve
from mini_rfpmate.faux_modele import NOM, URL_FACTICE, FauxModele
from mini_rfpmate.modele import Compteur, Demande, ReponseInvalide, relever

AVIS_PAR_DEFAUT = Path("donnees") / "onfe-extrait.txt"
JOURS = ("lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche")
A_ECRIRE = "Écrivez d'abord la mission S1 : cette commande appelle votre fonction `relever`."
AIDES = {
    400: "Le fournisseur refuse cette demande : son message, ci-dessous, dit ce qu'il n'accepte pas.",
    401: "La clé est absente ou refusée : vérifiez MODELE_CLE dans .env.",
    403: "Cette clé n'a pas le droit d'utiliser ce modèle.",
    404: "Adresse ou modèle inconnu : vérifiez MODELE_URL et MODELE_NOM.",
    429: "Trop de demandes, ou plafond de dépense atteint : attendez une minute, puis prévenez Oussama.",
}


def transport() -> httpx.MockTransport:
    """Le faux fournisseur du Mini RFP Mate."""
    return FauxModele().transport()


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


def prix() -> tuple[float, float] | None:
    """Les deux prix du fichier .env, par million de tokens. None s'ils manquent."""
    try:
        entree, sortie = (
            float(os.environ[nom].replace(",", ".")) for nom in ("MODELE_PRIX_ENTREE", "MODELE_PRIX_SORTIE")
        )
    except (KeyError, ValueError):
        return None
    return entree, sortie


def mission_ecrite() -> bool:
    """Vrai si les classes `Demande` et `Compteur` sont complétées."""
    try:
        Demande(consigne="", donnees="")
        return Compteur().appels == 0
    except (TypeError, AttributeError):
        return False


def montrer(avis: AvisReleve) -> None:
    """Une ligne par champ de l'objet validé."""
    print()
    for nom, valeur in avis.model_dump().items():
        if valeur is None:
            lisible = "null : le modèle n'a rien relevé"
        elif isinstance(valeur, date):
            # Seule une vraie date sait dire son jour de la semaine.
            lisible = f"{valeur.isoformat()}, un {JOURS[valeur.weekday()]}"
        else:
            lisible = str(valeur)
        print(f"  {nom:13} {lisible}")
    print()


def bilan(compteur: Compteur) -> None:
    """Ce que les appels ont consommé, et leur coût si le fichier .env donne les prix."""
    print(f"{compteur.appels} appel, {compteur.tokens_entree} tokens en entrée, {compteur.tokens_sortie} en sortie")
    tarifs = prix()
    if tarifs:
        print(f"coût : {compteur.cout(*tarifs):.6f}, aux prix du fichier .env")
    else:
        print("coût : non calculé. Pour le voir, ajoutez MODELE_PRIX_ENTREE et MODELE_PRIX_SORTIE dans .env.")


def main(arguments: list[str]) -> int:
    # Une console ancienne ne sait pas afficher tous les caractères : on remplace plutôt que planter.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    chemins = [mot for mot in arguments if mot != "--fictif"]
    chemin = Path(chemins[0]) if chemins else AVIS_PAR_DEFAUT
    if not chemin.is_file():
        print(f"Fichier introuvable : {chemin}. Lancez la commande depuis le dossier du dépôt.")
        return 1
    texte = chemin.read_text(encoding="utf-8").strip()
    client, url, modele, cle = brancher("--fictif" in arguments)
    print(f"Avis lu : {chemin.as_posix()}, {len(texte)} caractères")
    if not mission_ecrite():
        print(A_ECRIRE)
        return 1
    compteur = Compteur()
    try:
        avis = relever(
            Demande(consigne=CONSIGNE, donnees=texte), AvisReleve, client,
            url=url, modele=modele, cle=cle, compteur=compteur,
        )
    except NotImplementedError:
        print(A_ECRIRE)
        return 1
    except ReponseInvalide as erreur:
        print(f"Votre code a refusé la réponse du modèle : {erreur}")
        bilan(compteur)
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
    montrer(avis)
    bilan(compteur)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
