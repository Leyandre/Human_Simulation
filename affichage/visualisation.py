
import numpy as np
import pyvista as pv


def afficher_points(points, rayon=1.0):
    """
    Affiche les points générés sur une sphère.

    Paramètres :
        points : tableau NumPy contenant les coordonnées X, Y, Z.
        rayon : rayon de la sphère de référence.
    """

    # Création de la fenêtre
    plotter = pv.Plotter()

    # Création de la sphère de référence
    sphere = pv.Sphere(
        radius=rayon,
        theta_resolution=80,
        phi_resolution=80
    )

    # Affichage de la sphère
    plotter.add_mesh(
        sphere,
        color="lightblue",
        opacity=0.15,
        show_edges=False
    )

    # Création du nuage de points
    nuage = pv.PolyData(np.asarray(points))

    # Affichage des points
    plotter.add_mesh(
        nuage,
        color="red",
        point_size=8,
        render_points_as_spheres=True
    )

    # Configuration de la fenêtre
    plotter.add_axes()
    plotter.show_grid()
    plotter.add_title(f"Distribution de {len(points)} points")

    # Affichage interactif
    plotter.show()


def afficher_maillage(points, triangles):
    """
    Affiche le maillage triangulaire de la sphère.
    """

    # Création de la fenêtre
    plotter = pv.Plotter()

    # Création du maillage PyVista
    faces = np.column_stack((
        np.full(len(triangles), 3),
        triangles
    )).ravel()

    maillage = pv.PolyData(points, faces)

    # Affichage des triangles
    plotter.add_mesh(
        maillage,
        color="lightblue",
        show_edges=True,
        edge_color="black",
        line_width=1,
        opacity=0.8
    )

    # Affichage des sommets
    nuage = pv.PolyData(points)

    plotter.add_mesh(
        nuage,
        color="red",
        point_size=5,
        render_points_as_spheres=True
    )

    plotter.add_axes()
    plotter.add_title(f"Maillage : {len(triangles)} triangles")

    plotter.show()
