"""S1.5 · Fourni : un modèle « capricieux », pour l'étape « Prédire ».

Il donne toujours la bonne date, mais jamais deux fois de suite avec les mêmes mots :
il tourne sur trois formulations. Un vrai modèle varie lui aussi, sans prévenir et
sans ordre fixe. Ici l'ordre est fixe, pour que vous puissiez prédire.
"""

FORMULATIONS = (
    "La date limite est le 17 décembre 2026.",
    "Les offres sont à remettre le 17 décembre 2026, à 11 heures.",
    "Date limite : 17/12/2026.",
)


class ModeleCapricieux:
    def __init__(self):
        # Le nombre de demandes reçues. Chez un vrai fournisseur, chacune se paie.
        self.appels = 0

    def repondre(self, question: str) -> str:
        """La réponse à une question : à chaque appel, la formulation suivante."""
        formulation = FORMULATIONS[self.appels % len(FORMULATIONS)]
        self.appels += 1
        return formulation
