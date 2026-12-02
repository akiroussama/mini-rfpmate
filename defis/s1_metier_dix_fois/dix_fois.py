"""Défi S1 métier · Fourni : la même demande, dix fois, de deux façons.

    uv run python -m defis.s1_metier_dix_fois.dix_fois --fictif
    uv run --env-file .env python -m defis.s1_metier_dix_fois.dix_fois
    uv run --env-file .env python -m defis.s1_metier_dix_fois.dix_fois --temperature 0

Réglage A : une question en texte libre, sans schéma. Réglage B : votre fonction
`relever`, avec le schéma strict de `AvisReleve`. Dix appels chacun, sur l'extrait de
l'avis ONFE. Avec `--temperature`, une troisième série refait le réglage A avec cette
température : certains modèles la refusent, et ce refus est un résultat.

La commande affiche les réponses, puis écrit une feuille à annoter dans ce dossier :
`feuille-fictif.md` avec le faux modèle, `feuille-vrai.md` avec le vrai. La feuille de
répétition est remplacée à chaque lancement. Une feuille du vrai modèle n'est jamais
remplacée. Cette commande ne marche que lorsque la mission S1 est écrite.
"""

import json
import os
import sys
import time
from datetime import date
from pathlib import Path

import httpx

from mini_rfpmate.avis import CONSIGNE, AvisReleve
from mini_rfpmate.faux_modele import NOM, URL_FACTICE, FauxModele, compter
from mini_rfpmate.modele import Compteur, Demande, ReponseInvalide, relever

FOIS = 10
DOSSIER = Path(__file__).resolve().parent
AVIS = Path("donnees") / "onfe-extrait.txt"
QUESTION = "Quelle est la date limite de remise des offres, et à quelle heure ? Réponds en une phrase."
A_ECRIRE = "Écrivez d'abord la mission S1 : cette commande appelle votre fonction `relever`."
AIDES = {
    400: "Le fournisseur refuse cette demande : son message, ci-dessous, dit ce qu'il n'accepte pas.",
    401: "La clé est absente ou refusée : vérifiez MODELE_CLE dans .env.",
    403: "Cette clé n'a pas le droit d'utiliser ce modèle.",
    404: "Adresse ou modèle inconnu : vérifiez MODELE_URL et MODELE_NOM.",
    429: "Trop de demandes, ou plafond de dépense atteint : attendez une minute, puis prévenez Oussama.",
}

# Les réponses libres du faux modèle : il les donne dans cet ordre, puis recommence.
REPONSES_DE_REPETITION = (
    "La date limite de remise des offres est le jeudi 17 décembre 2026 à 11 heures (heure de Tunis).",
    "Les offres doivent être remises au plus tard le 17 décembre 2026 à 11 h, heure de Tunis.",
    "Date limite : 17/12/2026, 11 h 00 (heure de Tunis).",
    "La date limite de remise des offres est le jeudi 17 décembre 2026 à 11 heures (heure de Tunis).",
    "Les offres sont à remettre avant le jeudi 17 décembre 2026 à midi, heure de Tunis.",
    "La date limite est fixée au jeudi 17 décembre 2026.",
    "Les offres doivent être remises au plus tard le 17 décembre 2026 à 11 h, heure de Tunis.",
    "Remise des offres : jeudi 17 décembre 2026, 11 heures, au siège de l'Office.",
    "Date limite : 17/12/2026, 11 h 00 (heure de Tunis).",
    "La date limite de remise des offres est le jeudi 17 décembre 2026 à 11 heures (heure de Tunis).",
)


class FauxBavard:
    """Le faux modèle de la répétition. Sans schéma, il change de phrase à chaque appel."""

    def __init__(self):
        self.structure = FauxModele()
        self.libres = 0

    def repondre(self, requete: httpx.Request) -> httpx.Response:
        corps = json.loads(requete.content) if requete.content else {}
        if "response_format" in corps or not requete.url.path.endswith("/chat/completions"):
            return self.structure.repondre(requete)
        # Avec une température, il se répète davantage : deux phrases au lieu de six.
        choix = REPONSES_DE_REPETITION[:2] if "temperature" in corps else REPONSES_DE_REPETITION
        texte = choix[self.libres % len(choix)]
        self.libres += 1
        entree = sum(compter(message["content"]) for message in corps.get("messages", []))
        return httpx.Response(
            200,
            json={
                "object": "chat.completion",
                "model": corps.get("model", NOM),
                "choices": [
                    {"index": 0, "message": {"role": "assistant", "content": texte}, "finish_reason": "stop"}
                ],
                "usage": {
                    "prompt_tokens": entree,
                    "completion_tokens": compter(texte),
                    "total_tokens": entree + compter(texte),
                },
            },
        )


def transport() -> httpx.MockTransport:
    """Le faux modèle de la répétition."""
    return httpx.MockTransport(FauxBavard().repondre)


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


def mission_ecrite() -> bool:
    """Vrai si les classes `Demande` et `Compteur` de la mission sont complétées."""
    try:
        Demande(consigne="", donnees="")
        return Compteur().appels == 0
    except (TypeError, AttributeError):
        return False


def serie_libre(extrait: str, branchement: tuple, temperature: float | None = None) -> dict:
    """Dix appels en texte libre. Rend les réponses, les tokens, la durée, et le refus s'il y en a un."""
    client, url, modele, cle = branchement
    corps = {
        "model": modele,
        "messages": [{"role": "user", "content": f"{extrait}\n\nQuestion : {QUESTION}"}],
    }
    if temperature is not None:
        corps["temperature"] = temperature
    serie = {"reponses": [], "entree": 0, "sortie": 0, "refus": None}
    debut = time.perf_counter()
    for _ in range(FOIS):
        reponse = client.post(f"{url}/chat/completions", headers={"Authorization": f"Bearer {cle}"}, json=corps)
        if reponse.status_code == 400 and temperature is not None:
            # Ce modèle n'accepte pas ce réglage : on le note, et la série s'arrête là.
            serie["refus"] = reponse.text[:300]
            break
        reponse.raise_for_status()
        recu = reponse.json()
        usage = recu.get("usage") or {}
        serie["entree"] += usage.get("prompt_tokens", 0)
        serie["sortie"] += usage.get("completion_tokens", 0)
        serie["reponses"].append((recu["choices"][0]["message"].get("content") or "").strip())
    serie["duree"] = time.perf_counter() - debut
    return serie


def serie_structuree(extrait: str, branchement: tuple) -> dict:
    """Dix appels par votre fonction `relever`. Une réponse refusée par votre code est notée comme telle."""
    client, url, modele, cle = branchement
    serie = {"reponses": [], "entree": 0, "sortie": 0, "refus": None}
    debut = time.perf_counter()
    for _ in range(FOIS):
        compteur = Compteur()
        try:
            avis = relever(
                Demande(consigne=CONSIGNE, donnees=extrait), AvisReleve, client,
                url=url, modele=modele, cle=cle, compteur=compteur,
            )
            serie["reponses"].append(avis.model_dump_json())
        except ReponseInvalide as erreur:
            serie["reponses"].append(f"réponse refusée par votre code : {erreur}")
        serie["entree"] += compteur.tokens_entree
        serie["sortie"] += compteur.tokens_sortie
    serie["duree"] = time.perf_counter() - debut
    return serie


FORMULATIONS = ("formulation différente", "formulations différentes")
OBJETS = ("objet différent", "objets différents")


def compte(serie: dict, noms: tuple[str, str]) -> str:
    """La ligne de comptes d'une série : ce qui a varié, les tokens, la durée."""
    differentes = len(set(serie["reponses"]))
    return (
        f"{differentes} {noms[differentes > 1]} sur {len(serie['reponses'])}, "
        f"{serie['entree']} tokens en entrée, {serie['sortie']} en sortie, {serie['duree']:.1f} s"
    )


def montrer(titre: str, serie: dict, noms: tuple[str, str]) -> None:
    print(f"\n{titre}")
    for numero, reponse in enumerate(serie["reponses"], start=1):
        print(f"  {numero:2}. {reponse}")
    if serie["refus"]:
        print(f"  Ce modèle refuse ce réglage : {serie['refus']}")
    else:
        print(f"  {compte(serie, noms)}")


def case(texte: str) -> str:
    """Un texte prêt pour une case de tableau Markdown."""
    return " ".join(texte.split()).replace("|", "/")


def feuille(modele: str, libre: dict, structuree: dict, chaude: dict | None, temperature: float | None) -> str:
    """La feuille de résultats, à annoter."""
    lignes = [
        "# Défi S1 métier · Feuille de résultats",
        "",
        "- **Prénom :**",
        f"- **Modèle :** {modele}",
        f"- **Date de la mesure :** {date.today().isoformat()}",
        f"- **Texte envoyé :** `{AVIS.as_posix()}`",
        "",
        "## Réglage A · texte libre, sans schéma",
        "",
        f"La question posée : « {QUESTION} »",
        "",
        "Annotez chaque réponse en la comparant à l'extrait : oui, non, ou « pas dit ».",
        "",
        "| N° | Réponse du modèle | Date juste ? | Heure juste ? | Rien d'ajouté à l'extrait ? |",
        "| --- | --- | --- | --- | --- |",
        *(f"| {numero} | {case(reponse)} |  |  |  |" for numero, reponse in enumerate(libre["reponses"], start=1)),
        "",
        f"Compté par la commande : {compte(libre, FORMULATIONS)}.",
        "",
        "## Réglage B · sortie structurée, par votre fonction `relever`",
        "",
        "| N° | Objet rendu | Identique au n° 1 ? |",
        "| --- | --- | --- |",
        *(
            f"| {numero} | `{case(reponse)}` | {'oui' if reponse == structuree['reponses'][0] else 'non'} |"
            for numero, reponse in enumerate(structuree["reponses"], start=1)
        ),
        "",
        f"Compté par la commande : {compte(structuree, OBJETS)}.",
        "",
    ]
    if chaude is not None:
        lignes += [f"## Réglage A, avec une température de {temperature:g}", ""]
        if chaude["refus"]:
            lignes += [f"Ce modèle refuse ce réglage. Sa réponse : `{case(chaude['refus'])}`", ""]
        else:
            lignes += [
                "| N° | Réponse du modèle | Date juste ? | Heure juste ? | Rien d'ajouté à l'extrait ? |",
                "| --- | --- | --- | --- | --- |",
                *(
                    f"| {numero} | {case(reponse)} |  |  |  |"
                    for numero, reponse in enumerate(chaude["reponses"], start=1)
                ),
                "",
                f"Compté par la commande : {compte(chaude, FORMULATIONS)}.",
                "",
            ]
    lignes += [
        "## Mes comptes",
        "",
        "| Sur dix réponses | Réglage A | Réglage B |",
        "| --- | --- | --- |",
        "| La date est juste |  |  |",
        "| L'heure est juste |  | l'objet n'a pas de champ pour l'heure |",
        "| Quelque chose est ajouté, que l'extrait ne dit pas |  |  |",
        "| Un code peut lire la date sans rien deviner |  |  |",
        "",
        "## Ma conclusion, en cinq lignes",
        "",
        "1. Ce qui change d'une réponse à l'autre :",
        "2. Ce qui ne change pas :",
        "3. Ce que le schéma règle :",
        "4. Ce que le schéma ne règle pas :",
        "5. Ce que je montrerais à l'utilisateur, et ce que je ne lui montrerais jamais sans vérification :",
        "",
        "## Ce que j'enseigne vendredi",
        "",
        "- Mon constat, en une phrase :",
        "- Mon nombre :",
        "- La réponse la plus trompeuse que j'ai trouvée, et pourquoi :",
        "",
        "## Temps réel",
        "",
        "- En minutes :",
        "",
    ]
    return "\n".join(lignes)


def lire_temperature(arguments: list[str]) -> float | None:
    """La valeur qui suit `--temperature`, ou None."""
    if "--temperature" not in arguments:
        return None
    suivants = arguments[arguments.index("--temperature") + 1 :]
    try:
        return float(suivants[0].replace(",", "."))
    except (IndexError, ValueError):
        raise SystemExit("Après --temperature, donnez un nombre. Par exemple : --temperature 0") from None


def main(arguments: list[str]) -> int:
    # Une console ancienne ne sait pas afficher tous les caractères : on remplace plutôt que planter.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    temperature = lire_temperature(arguments)
    if not AVIS.is_file():
        print(f"Fichier introuvable : {AVIS}. Lancez la commande depuis le dossier du dépôt.")
        return 1
    extrait = AVIS.read_text(encoding="utf-8").strip()
    branchement = brancher("--fictif" in arguments)
    vrai = branchement[1] != URL_FACTICE
    sortie = DOSSIER / ("feuille-vrai.md" if vrai else "feuille-fictif.md")
    if vrai and sortie.exists():
        print(f"La feuille {sortie.name} existe déjà, et cette commande ne la remplace jamais.")
        print("Renommez-la pour la garder, puis relancez.")
        return 1
    if not mission_ecrite():
        print(A_ECRIRE)
        return 1
    try:
        libre = serie_libre(extrait, branchement)
        montrer("Réglage A · texte libre, sans schéma", libre, FORMULATIONS)
        structuree = serie_structuree(extrait, branchement)
        montrer("Réglage B · sortie structurée, par votre fonction `relever`", structuree, OBJETS)
        chaude = None
        if temperature is not None:
            chaude = serie_libre(extrait, branchement, temperature)
            montrer(f"Réglage A, avec une température de {temperature:g}", chaude, FORMULATIONS)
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
    sortie.write_text(feuille(branchement[2], libre, structuree, chaude, temperature), encoding="utf-8")
    print(f"\nFeuille écrite : defis/s1_metier_dix_fois/{sortie.name}. Annotez-la, puis remplissez ses dernières sections.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
