
from geometrie.point import Point
from geometrie.case import Case


def construire_maillage(positions, triangles):
    """
    Construit les objets Point et Case à partir
    des positions et des indices des triangles.

    Retourne :
        points : liste des objets Point
        cases : liste des objets Case
    """

    # Création des points
    points = []

    for i, position in enumerate(positions):
        point = Point(
            identifiant=i,
            x=position[0],
            y=position[1],
            z=position[2]
        )

        points.append(point)

    # Création des cases
    cases = []

    for i, triangle in enumerate(triangles):
        point_1 = points[triangle[0]]
        point_2 = points[triangle[1]]
        point_3 = points[triangle[2]]

        case = Case(
            identifiant=i,
            point_1=point_1,
            point_2=point_2,
            point_3=point_3
        )

        cases.append(case)

    return points, cases
