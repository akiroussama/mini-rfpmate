"""S1.1 · Le corrigé. À ouvrir après dix minutes seul et les trois indices."""

ROLES = ("system", "user", "assistant")


def message(role: str, contenu: str) -> dict:
    """Un message : {"role": ..., "content": ...}.

    Lève ValueError si le rôle n'est pas un des trois de ROLES, ou si le contenu est vide.
    """
    if role not in ROLES:
        raise ValueError(f"rôle inconnu : {role!r}")
    if not contenu.strip():
        raise ValueError("un message ne peut pas être vide")
    return {"role": role, "content": contenu}


def conversation(consigne: str, echanges: list[tuple[str, str]], question: str) -> list[dict]:
    """La liste à envoyer au modèle, dans l'ordre :

    la consigne (rôle system), puis chaque échange passé (une question en rôle user,
    sa réponse en rôle assistant), puis la question du jour (rôle user).
    """
    messages = [message("system", consigne)]
    for demande, reponse in echanges:
        messages.append(message("user", demande))
        messages.append(message("assistant", reponse))
    messages.append(message("user", question))
    return messages


def ajouter_reponse(messages: list[dict], reponse: str) -> list[dict]:
    """Une nouvelle liste : les mêmes messages, suivis de la réponse du modèle (rôle assistant).

    La liste reçue n'est pas modifiée.
    """
    # `messages + [...]` construit une nouvelle liste ; `messages.append(...)` modifierait celle de l'appelant.
    return messages + [message("assistant", reponse)]
