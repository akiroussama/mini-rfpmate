"""S1.1 · L'exercice : construire la liste de messages qu'on envoie à un modèle.

Les tests :   uv run pytest sprints/s1_1_messages
"""

ROLES = ("system", "user", "assistant")


def message(role: str, contenu: str) -> dict:
    """Un message : {"role": ..., "content": ...}.

    Lève ValueError si le rôle n'est pas un des trois de ROLES, ou si le contenu est vide.
    """
    raise NotImplementedError("À écrire")


def conversation(consigne: str, echanges: list[tuple[str, str]], question: str) -> list[dict]:
    """La liste à envoyer au modèle, dans l'ordre :

    la consigne (rôle system), puis chaque échange passé (une question en rôle user,
    sa réponse en rôle assistant), puis la question du jour (rôle user).
    """
    raise NotImplementedError("À écrire")


def ajouter_reponse(messages: list[dict], reponse: str) -> list[dict]:
    """Une nouvelle liste : les mêmes messages, suivis de la réponse du modèle (rôle assistant).

    La liste reçue n'est pas modifiée.
    """
    raise NotImplementedError("À écrire")
