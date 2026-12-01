"""D4 · Prédire.

Lisez ce code et `faux_modele.py` sans rien lancer. Quatre lignes vont
s'afficher : écrivez-les dans votre journal.

Puis lancez :  uv run python sprints/d4_appel/predire.py
"""

import httpx

from faux_modele import URL_FACTICE, transport

client = httpx.Client(transport=transport())
adresse = f"{URL_FACTICE}/chat/completions"
corps = {
    "model": "faux-modele-1",
    "messages": [{"role": "user", "content": "Bonjour"}],
}

sans_cle = client.post(adresse, json=corps)
print(sans_cle.status_code)

avec_cle = client.post(adresse, json=corps, headers={"Authorization": "Bearer une-cle-de-test"})
print(avec_cle.status_code)

reponse = avec_cle.json()
print(reponse["choices"][0]["message"]["content"])
print(reponse["usage"]["total_tokens"])
