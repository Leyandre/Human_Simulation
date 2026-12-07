
def verifier_maillage(points, cases):
    """
    Vérifie les propriétés fondamentales du maillage.
    """

    erreurs = []

    # Vérification des sommets de chaque case
    for case in cases:
        sommets = [
            case.point_1,
            case.point_2,
            case.point_3
        ]

        if len(set(sommets)) != 3:
            erreurs.append(
                f"La case {case.id} ne possède pas 3 points distincts."
            )

        for point in sommets:
            if case not in point.cases:
                erreurs.append(
                    f"La case {case.id} est absente du point {point.id}."
                )

    # Vérification des relations inverses
    for point in points:
        for case in point.cases:
            sommets = [
                case.point_1,
                case.point_2,
                case.point_3
            ]

            if point not in sommets:
                erreurs.append(
                    f"Le point {point.id} référence incorrectement "
                    f"la case {case.id}."
                )

    # Vérification des arêtes
    aretes = {}

    for case in cases:
        sommets = [
            case.point_1.id,
            case.point_2.id,
            case.point_3.id
        ]

        paires = [
            (sommets[0], sommets[1]),
            (sommets[1], sommets[2]),
            (sommets[2], sommets[0])
        ]

        for a, b in paires:
            arete = tuple(sorted((a, b)))
            aretes[arete] = aretes.get(arete, 0) + 1

    for arete, nombre in aretes.items():
        if nombre != 2:
            erreurs.append(
                f"L'arête {arete} appartient à {nombre} triangles."
            )

    # Résultat
    if erreurs:
        print("Maillage incorrect :")
        for erreur in erreurs:
            print("-", erreur)

        return False

    print("Maillage correctement construit !")
    print("Points :", len(points))
    print("Cases :", len(cases))
    print("Arêtes :", len(aretes))
    print("Relations point-case :", sum(len(p.cases) for p in points))

    return True
