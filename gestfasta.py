def getfasta(filename: str, choosen_gene: str) -> dict[str, str]:
    """
    Lis un fichier fasta et créer un dictionnaire avec :
    - Pour clés : les noms des gènes
    - Pour valeur : la séquence liée

    En utilisant with open() le fichier lu est fermé automatiquement après le with.


    Args: 
        filename (str): Le nom du fichier à ouvrir incluant le .fasta
        choosen_gene (str) : Le gene que l'utilisateur veut analyser

    Returns:
        dna (dict): Le dictionnaire obtenu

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
