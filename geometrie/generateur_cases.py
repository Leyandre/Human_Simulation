
import numpy as np
from scipy.spatial import ConvexHull


def generer_triangles(points):
    """
    Construit les triangles de la sphère à partir
    des points grâce à l'enveloppe convexe.

    Paramètre :
        points : tableau NumPy de coordonnées X, Y, Z.

    Retour :
        Tableau NumPy contenant les indices des
        trois points de chaque triangle.
    """

    # Calcul de l'enveloppe convexe
    enveloppe = ConvexHull(points)

    # Récupération des triangles
    triangles = enveloppe.simplices

    return triangles
