"""D1 · Prédire.

Lisez ce code sans le lancer. Écrivez dans votre journal ce qu'il affiche
avec chacune des deux commandes du sprint, puis lancez-les.
"""

import sys
from importlib.metadata import PackageNotFoundError, version

print("Python", f"{sys.version_info.major}.{sys.version_info.minor}")
print("Dans l'environnement du projet :", sys.prefix != sys.base_prefix)

try:
    print("httpx", version("httpx"))
except PackageNotFoundError:
    print("httpx n'est pas installé pour ce Python")
