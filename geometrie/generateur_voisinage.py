def generer_voisinage(cases):
    aretes = {}

    # Réinitialisation du voisinage
    for case in cases:
        case.voisins = []

    for case in cases:
        points = [
            case.point_1.id,
            case.point_2.id,
            case.point_3.id
        ]

        aretes_case = [
            tuple(sorted((points[0], points[1]))),
            tuple(sorted((points[1], points[2]))),
            tuple(sorted((points[2], points[0])))
        ]

        for arete in aretes_case:

            if arete not in aretes:
                aretes[arete] = case

            else:
                voisine = aretes[arete]

                if voisine is case:
                    raise ValueError("Une case partage une arête avec elle-même.")

                if len(voisine.voisins) >= 3:
                    raise ValueError("Une case possède trop de voisines.")

                case.voisins.append(voisine)
                voisine.voisins.append(case)

                del aretes[arete]

    # Vérification du voisinage
    for case in cases:
        if len(case.voisins) != 3:
            raise ValueError(
                f"La case {case.id} possède {len(case.voisins)} voisines au lieu de 3."
            )