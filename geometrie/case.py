
class Case:
    """
    Représente une case triangulaire de la sphère.
    """

    def __init__(self, identifiant, point_1, point_2, point_3):
        self.id = identifiant

        # Les trois sommets de la case
        self.point_1 = point_1
        self.point_2 = point_2
        self.point_3 = point_3

        self.voisins = []

        # Enregistrement de cette case dans ses trois points
        point_1.cases.append(self)
        point_2.cases.append(self)
        point_3.cases.append(self)
