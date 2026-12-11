from Bio import Align


def alignment(dico: dict) -> list[tuple]:
    """
        Allows the alignment of sequences contained in a dictionary

        Args: 
            dico (dict): The dictionary containing genomic sequences

        Returns:
            list[tuple]: A list of tuples in the format (organism 1, organism 2, Score)

        Example:
            >>> align = alignment(dico_fasta)
            >>> for aTuple in align:
                >>> print(“Organism 1:”, aTuple[0], “Organism 2:”,
                          aTuple[1], "Score : ", aTuple[2])

            organism 1 : Macropus|ENSG00000000003|TSPAN6 organism 2 : Macaca|ENSG00000000003|TSPAN6 Score :  495.0
        """
    aline = Align.PairwiseAligner()
    gene_list = list(dico.keys())
    scores = []
    for e in dico.keys():
        gene_list.remove(e)
        for f in gene_list:
            score = e, f, aline.score(dico[e], dico[f])
            scores.append(score)
    return scores
