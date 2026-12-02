from .outil import definition_outil


def test_la_forme_d_un_outil():
    outil = definition_outil()
    assert outil["type"] == "function"
    assert outil["function"]["name"] == "enregistrer_echeance"
    assert outil["function"]["description"]


def test_les_parametres_viennent_de_la_classe():
    parametres = definition_outil()["function"]["parameters"]
    assert parametres["type"] == "object"
    assert set(parametres["properties"]) == {"reference", "date_limite", "heure"}
    assert set(parametres["required"]) == {"reference", "date_limite"}
    assert parametres["properties"]["date_limite"]["format"] == "date"
