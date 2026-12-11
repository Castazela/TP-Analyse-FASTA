def display_table(list_of_tuples: list[tuple]) -> str:
    """
    Permet de transformer une liste de tuples en tableau

    Args : 
        list_of_tuples (list[tuple]) : une liste de plusieurs tuples contenant (organismse 1, organismse 2, Score d'allignement)

    Returns :
        table (str) : une chaine de caractère sous forme de tableau

    Examples :
        >>> list_of_tuples = [(Macropus, Macaca, 495.0), (Macropus, Erinaceus, 433.0)]
        >>> display_table = (list_of_tuples)

        ---------------------------------
        organismse 1 | Organime 2 | Score
        ------------+-------------+------
        Macropus    | Macaca      | 495.0
        Macropus    | Erinaceus   | 433.0
    """

    entete = "organismse 1 | Organime 2 | Score"
    table = ["---------------------------------",
             entete, "------------+-------------+------"]

    for org1, org2, score in list_of_tuples:
        table_ligne = " | ".join([org1.ljust(11), org2.ljust(11), str(score)])
        table.append(table_ligne)

    table = "\n".join(table)

    return table
