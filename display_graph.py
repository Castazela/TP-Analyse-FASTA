import networkx as nx
import matplotlib.pyplot as plt
import matplotlib as mpl
from matplotlib import colormaps


def display_graph(fasta_dict: dict[str, str], alignement: list[tuple]):
    """
    Permet d'afficher le graphique des distances d'un fichiers .fasta\n
    Dans le dosssier Graph-heatmap-images :\n
    - Graph_fast-test.png correspond au graphique obtenu avec le fichier "test.fasta".
    - Graph_fasta-ommbis_gene-TSPAN6.png correspond au graphique obtenu avec le fichier "ommbis.fasta" pour le gène TSPAN6
    - Graph_fasta-ommbis_gene-SCYL3.png correspond au graphique obtenu avec le fichier "ommbis.fasta" pour le gène SCYL3

    Args:
        fasta_dict (dict[str, str]): Les séquences fasta obtenues après la lecture du fichier (cf getfasta.py).
        alignement (list[tuple]) : le résultat de l'alignement des séquences (cf alignement_sequence.py).

    Returns:
        NA : Affiche le graphique directement
    """
    # Create graph
    graph = nx.Graph()
    graph.add_nodes_from(fasta_dict.keys())
    for aTuple in alignement:
        if aTuple[2] > 400:
            graph.add_edge(aTuple[0], aTuple[1], score=aTuple[2])

    # Changing graph colors :  https://networkx.org/documentation/stable/auto_examples/drawing/plot_directed.html
    edge_colors = []
    # org1 : organismse 1 / org2 : organismse 2 / sc : score
    for org1, org2, sc in graph.edges(data=True):
        edge_colors.append(sc["score"])
    pos = nx.spring_layout(graph)
    # colormaps scales :  https://matplotlib.org/stable/users/explain/colors/colormaps.html
    cmap = plt.cm.PRGn

    # Draw graph
    # Lignes entre les noeuds
    edges = nx.draw_networkx_edges(graph,
                                   pos,
                                   edge_color=edge_colors,
                                   edge_cmap=cmap)
    # Noeuds
    nodes = nx.draw_networkx_nodes(graph,
                                   pos,
                                   node_color="black",
                                   node_size=40)

    # Nom des noeuds
    labels = nx.draw_networkx_labels(graph,
                                     pos,
                                     # position des nom)
                                     verticalalignment="bottom",
                                     font_weight="bold")

    # Légende
    ax = plt.gca()
    plt.colorbar(edges, ax=ax).ax.set_title(  # type: ignore --> ignore le type de edges
        "Score d’alignement")

    # Afficher le graph
    plt.show()
