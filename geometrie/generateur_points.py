
import numpy as np

from configurations.constantes import NOMBRE_POINTS, RAYON_SPHERE


def generer_points_fibonacci(
    nombre_points=NOMBRE_POINTS,
    rayon=RAYON_SPHERE
):
    """
    Génère des points répartis uniformément sur une sphère
    selon la méthode de Fibonacci.

    Retourne un tableau NumPy contenant les coordonnées
    cartésiennes X, Y et Z de chaque point.
    """

    # Indices des points
    indices = np.arange(nombre_points)

    # Angle d'or
    angle_or = np.pi * (3.0 - np.sqrt(5.0))

    # Répartition verticale
    y = 1 - (indices / (nombre_points - 1)) * 2

    # Rayon de chaque cercle horizontal
    rayon_horizontal = np.sqrt(1 - y**2)

    # Rotation autour de l'axe vertical
    theta = angle_or * indices

    # Coordonnées cartésiennes
    x = np.cos(theta) * rayon_horizontal
    z = np.sin(theta) * rayon_horizontal

    # Assemblage et application du rayon
    points = np.column_stack((x, y, z)) * rayon

    return points
