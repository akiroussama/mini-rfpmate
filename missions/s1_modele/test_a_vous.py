"""Mission S1 · Votre test.

Un critère d'acceptation de plus, écrit par vous : un cas que `test_mission.py` ne
couvre pas, et que votre code doit tenir. Dites dans votre PR pourquoi ce cas compte.

Les imports et l'appel sont prêts. Remplacez le corps de `test_a_vous`, et donnez-lui
un nom qui dit ce qu'il vérifie.
"""

import httpx
import pytest

from mini_rfpmate.avis import CONSIGNE, AvisReleve
from mini_rfpmate.faux_modele import URL_FACTICE, FauxModele
from mini_rfpmate.modele import Demande, relever


def appeler(faux: FauxModele, donnees: str):
    """Un appel à `relever` contre le faux fournisseur."""
    with httpx.Client(transport=faux.transport()) as client:
        return relever(
            Demande(consigne=CONSIGNE, donnees=donnees),
            AvisReleve,
            client,
            url=URL_FACTICE,
            modele="modele-de-test",
            cle="cle-de-test",
        )


def test_a_vous():
    pytest.fail("À écrire : un cas que test_mission.py ne couvre pas.")
