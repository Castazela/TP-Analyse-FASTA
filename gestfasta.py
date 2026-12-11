def getfasta(filename: str, choosen_gene: str) -> dict[str, str]:
    """
    Read a FASTA file and create a dictionary with:
    - Keys: the gene names
    - Values: the corresponding sequences

    When using `with open()`, the file being read is automatically closed after the `with` statement.


    Args: 
        filename (str): The name of the file to open, including the .fasta extension
        choosen_gene (str): The gene the user wants to analyze

    Returns:
        dna (dict): The resulting dictionary

    Example:
        >>> fasta_dict = "exemple.fasta"
        >>> print(getfasta(fasta_dict))
        {"gene_1" : "ATGAAATAA", "gene_2" : "ATGCCCTAG"}
    """
    dna = {}
    gene_name = None
    with open(filename, "r") as file:
        for line in file:
            if line.startswith(">"):
                # Permet de découper la ligne en tuple (>Macropus|ENSG00000000003|TSPAN6 devient ("Macropus","ENSG00000000003", "TSPAN6"))
                line_piece = line.split("|")
                # Si la valeur à l'indice 2 correspond au gène choisit par l'utilisateur
                if choosen_gene == line_piece[2].strip():
                    gene_name = line[1:].split('|')[0]
            elif line and gene_name is not None:
                dna[gene_name] = line
    return dna
