
class Point:
    """
    Représente un point géométrique sur la sphère.
    """

    def __init__(self, identifiant, x, y, z):
        self.id = identifiant

        # Position cartésienne
        self.x = float(x)
        self.y = float(y)
        self.z = float(z)

        # Cases utilisant ce point
        self.cases = []
