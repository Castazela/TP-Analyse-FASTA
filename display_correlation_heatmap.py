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


def make_correlation_table(alignement: list[tuple]):
    """
    Coversion de la liste de tuple en tableau de correlation : https://stackoverflow.com/questions/64083304/converting-a-list-of-tuples-into-a-correlation-matrix-using-pandas-or-otherwise

    Args :
        alignement (list[tuple]) : liste de tuples obtenue après l'alignement de séquences génomiques

    Returns :
        data_frame (DataFrame) : un tableau de correlation avec les organismes nom des organismes en nom de colonnes et de lignes.
    """
    organisms = []
    for org1, org2, _ in alignement:
        organisms += [org1, org2]
        organisms = index = columns = sorted(list(set(organisms)))

    organisms = dict((t, i) for i, t in enumerate(organisms))

    correlation_table = np.identity(len(organisms))
    for org1, org2, score in alignement:
        correlation_table[organisms[org1]][organisms[org2]] = score
        correlation_table[organisms[org2]][organisms[org1]] = score

    data_frame = pd.DataFrame(
        correlation_table, index=index, columns=columns)  # type: ignore

    return data_frame


# Création de la heatmap : https://www.geeksforgeeks.org/python/how-to-create-a-seaborn-correlation-heatmap-in-python/
def display_correlation_heatmap(data_frame):
    """
    Permet d'afficher une matrice de correlation des scores obtenus après alignements de séquences présentent dans un fichier .fasta\n
        Dans le dosssier Graph-heatmap-images :\n
        - Corr-heatmap_fasta-test correspond à la heatmap obtenue avec le fichier "test.fasta".
        - Corr-heatmap_fasta-ommbis_gene-TSPAN6.png correspond à la heatmap obtenue avec le fichier "ommbis.fasta" pour le gène TSPAN6
        - Graph_fasta-ommbis_gene-SCYL3.png correspond à la heatmap obtenue avec le fichier "ommbis.fasta" pour le gène SCYL3

        Args:
            fasta_dict (dict[str, str]): Les séquences fasta obtenues après la lecture du fichier (cf getfasta.py).
            alignement (list[tuple]) : le résultat de l'alignement des séquences (cf alignement_sequence.py).

        Returns:
            NA : Affiche le graphique directement
    """
    # co_mtx = data_frame.corr(numeric_only=True)

    sns.heatmap(data_frame, cmap="PRGn")
    plt.show()
