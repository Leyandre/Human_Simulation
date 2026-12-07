
from geometrie.generateur_points import generer_points_fibonacci
from geometrie.generateur_cases import generer_triangles
from geometrie.constructeur_maillage import construire_maillage
from geometrie.verificateur_maillage import verifier_maillage
from geometrie.generateur_voisinage import generer_voisinage


positions = generer_points_fibonacci()
triangles = generer_triangles(positions)

points, cases = construire_maillage(positions, triangles)

generer_voisinage(cases)

verifier_maillage(points, cases)

print("\nVoisinage de la première case :")

for voisine in cases[0].voisins:
    print("Case voisine :", voisine.id)
