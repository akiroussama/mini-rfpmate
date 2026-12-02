# Exercice 3 · indices

1. Une route FastAPI est une fonction décorée : `@app.post("/echeance")`. Le type de son paramètre (`demande: Demande`) dit à FastAPI quoi lire dans le corps de la requête, et le type de retour (`-> Echeance`) ce qu'elle rend.
2. Le corps tient en trois lignes : `brut = relever(demande.texte)`, puis `Echeance.model_validate(brut)`, le tout dans un `try`.
3. `except ValidationError: raise HTTPException(status_code=422, detail="échéance introuvable")`. Importez `HTTPException` depuis `fastapi` et `ValidationError` depuis `pydantic`.
