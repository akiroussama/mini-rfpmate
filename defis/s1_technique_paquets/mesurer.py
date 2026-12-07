"""Défi S1 technique · Fourni : un appel par paquet, et ce que chacun consomme.

    uv run python -m defis.s1_technique_paquets.mesurer --fictif
    uv run --env-file .env python -m defis.s1_technique_paquets.mesurer

Découpe le document d'essai avec votre fonction `decouper`, puis envoie chaque paquet
par votre fonction `relever` de la mission. Pour chaque appel : les pages, la taille,
votre estimation, le compte du fournisseur, et ce que le modèle a relevé.
Avec --fictif, ou tant que MODELE_URL, MODELE_NOM ou MODELE_CLE est vide, c'est le
faux fournisseur qui répond. Cette commande ne marche que lorsque la mission S1 et
`paquets.py` sont écrits.
"""

import os
import sys

import httpx

from mini_rfpmate.avis import CONSIGNE, AvisReleve
from mini_rfpmate.faux_modele import NOM, URL_FACTICE, FauxModele
from mini_rfpmate.modele import Compteur, Demande, ReponseInvalide, relever

from .document import pages
from .paquets import TAILLE_MAX, decouper, estimer, texte_du_paquet

# La vraie app s'arrête à douze demandes par étape, d'après son document d'explication.
DEMANDES_MAX = 12
A_ECRIRE = "Écrivez d'abord la mission S1 et `paquets.py` : cette commande appelle vos fonctions."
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
    """Vrai si les classes `Demande` et `Compteur` de la mission sont complétées."""
    try:
        Demande(consigne="", donnees="")
        return Compteur().appels == 0
    except (TypeError, AttributeError):
        return False


def etendue(paquet) -> str:
    """Les pages d'un paquet : « 1 à 10 », ou « 33 » s'il n'y en a qu'une."""
    premiere, derniere = paquet[0].page, paquet[-1].page
    return str(premiere) if premiere == derniere else f"{premiere} à {derniere}"


def main(arguments: list[str]) -> int:
    # Une console ancienne ne sait pas afficher tous les caractères : on remplace plutôt que planter.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    client, url, modele, cle = brancher("--fictif" in arguments)
    document = pages()
    if not mission_ecrite():
        print(A_ECRIRE)
        return 1
    try:
        paquets = decouper(document)
        print(f"Document : {len(document)} pages, {sum(map(len, document))} caractères.")
        print(f"Seuil : {TAILLE_MAX} caractères par paquet. Votre découpage : {len(paquets)} paquets.")
        if len(paquets) > DEMANDES_MAX:
            print(f"Plus de {DEMANDES_MAX} demandes : rien n'est envoyé. Vérifiez `decouper`.")
            return 1
        total = Compteur()
        avec_date = 0
        print("\npaquet  pages     caractères  estimation  entrée  sortie  ce que le modèle relève")
        for numero, paquet in enumerate(paquets, start=1):
            texte = texte_du_paquet(paquet)
            compteur = Compteur()
            try:
                avis = relever(
                    Demande(consigne=CONSIGNE, donnees=texte), AvisReleve, client,
                    url=url, modele=modele, cle=cle, compteur=compteur,
                )
                releve = f"référence {avis.reference or 'null'}, date limite {avis.date_limite or 'null'}"
                avec_date += avis.date_limite is not None
            except ReponseInvalide as erreur:
                releve = f"réponse refusée par votre code : {str(erreur)[:60]}"
            print(
                f"{numero:6}  {etendue(paquet):8}  {len(texte):10}  {estimer(paquet, CONSIGNE):10}"
                f"  {compteur.tokens_entree:6}  {compteur.tokens_sortie:6}  {releve}"
            )
            total.appels += compteur.appels
            total.tokens_entree += compteur.tokens_entree
            total.tokens_sortie += compteur.tokens_sortie
    except NotImplementedError:
        print(A_ECRIRE)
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
    print(f"\n{total.appels} appels, {total.tokens_entree} tokens en entrée, {total.tokens_sortie} en sortie")
    print(f"Une date limite a été relevée dans {avec_date} paquet(s) sur {len(paquets)}.")
    tarifs = prix()
    if tarifs:
        print(f"coût : {total.cout(*tarifs):.6f}, aux prix du fichier .env")
    else:
        print("coût : non calculé. Pour le voir, ajoutez MODELE_PRIX_ENTREE et MODELE_PRIX_SORTIE dans .env.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
