"""
Je trouvais que cette représentation graphique était plus parlante qu'un histogram. 
Nécessite l'installation de pandas et seaborn --> pip isntall pandas, seaborn
"""

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib as mpl
from matplotlib import colormaps


def make_correlation_table(alignment: list[tuple]):
    """
Converting a list of tuples into a correlation array: https://stackoverflow.com/questions/64083304/converting-a-list-of-tuples-into-a-correlation-matrix-using-pandas-or-otherwise

    Args:
        alignment (list[tuple]): a list of tuples obtained after aligning genomic sequences

    Returns:
        data_frame (DataFrame): a correlation table with organism names as column and row labels.
    """
    organisms = []
    for org1, org2, _ in alignment:
        organisms += [org1, org2]
        organisms = index = columns = sorted(list(set(organisms)))

    organisms = dict((t, i) for i, t in enumerate(organisms))

    correlation_table = np.identity(len(organisms))
    for org1, org2, score in alignment:
        correlation_table[organisms[org1]][organisms[org2]] = score
        correlation_table[organisms[org2]][organisms[org1]] = score

    data_frame = pd.DataFrame(
        correlation_table, index=index, columns=columns)  # type: ignore

    return data_frame


# Création de la heatmap : https://www.geeksforgeeks.org/python/how-to-create-a-seaborn-correlation-heatmap-in-python/
def display_correlation_heatmap(data_frame):
    """
Displays a correlation matrix of the scores obtained after aligning the sequences in a .fasta file\n
        In the Graph-heatmap-images folder:\n
        - Corr-heatmap_fasta-test corresponds to the heatmap generated using the “test.fasta” file.
        - Corr-heatmap_fasta-ommbis_gene-TSPAN6.png corresponds to the heatmap generated using the “ommbis.fasta” file for the TSPAN6 gene
        - Graph_fasta-ommbis_gene-SCYL3.png shows the heatmap generated using the “ommbis.fasta” file for the SCYL3 gene

        Args:
            fasta_dict (dict[str, str]): The Fasta sequences obtained after reading the file (see getfasta.py).
            alignment (list[tuple]): The result of the sequence alignment (see alignment_sequence.py).

        Returns:
            NA: Displays the graph directly
    """
    # co_mtx = data_frame.corr(numeric_only=True)

    sns.heatmap(data_frame, cmap="PRGn")
    plt.show()
