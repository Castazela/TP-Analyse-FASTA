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
    Covertion de la liste de tuple en tableau de correlation : https://stackoverflow.com/questions/64083304/converting-a-list-of-tuples-into-a-correlation-matrix-using-pandas-or-otherwise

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


def display_correlation_heatmap(data_frame):
    """
    # Création de la heatmap : https://www.geeksforgeeks.org/python/how-to-create-a-seaborn-correlation-heatmap-in-python/
    """
    # co_mtx = data_frame.corr(numeric_only=True)

    sns.heatmap(data_frame, cmap="PRGn")
    plt.show()
