# Exercice 4 · indices

1. La fonction rend un simple dictionnaire. Écrivez-le à la main, avec les clés de la docstring.
2. Lancez `uv run python -c "from sprints.p0_python.modeles import Echeance; import json; print(json.dumps(Echeance.model_json_schema(), indent=2))"` pour voir le schéma que Pydantic produit.
3. `"parameters": Echeance.model_json_schema()`. Le modèle lit ce schéma pour savoir quels arguments donner à l'outil : c'est ce que vous ferez en semaine 6.
