from Bio import Align


def alignement(dico: dict) -> list[tuple]:
    """
        Permet l'alignement des séquences contenues dans un dictionnaire

        Args: 
            dico (dict): Le dictionnaire avec les séquences génomiques

        Returns:
            list[tuple]: Une liste de tuple sous le format (organismse 1, organismse 2, Score)

        Example:
            >>> align = alignement(dico_fasta)
            >>> for aTuple in align:
                >>> print("organismse 1 :", aTuple[0], "organismse 2 :",
                          aTuple[1], "Score : ", aTuple[2])

            organismse 1 : Macropus|ENSG00000000003|TSPAN6 organismse 2 : Macaca|ENSG00000000003|TSPAN6 Score :  495.0
        """
    aligner = Align.PairwiseAligner()
    listgen = list(dico.keys())
    scores = []
    for e in dico.keys():
        listgen.remove(e)
        for f in listgen:
            score = e, f, aligner.score(dico[e], dico[f])
            scores.append(score)
    return scores
