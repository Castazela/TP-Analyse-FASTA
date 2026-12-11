import networkx as nx
import matplotlib.pyplot as plt
import matplotlib as mpl
from matplotlib import colormaps


def display_graph(fasta_dict: dict[str, str], alignment: list[tuple]):
    """
Displays a graph of the distances in a .fasta file\n
    In the Graph-heatmap-images folder:\n
    - Graph_fast-test.png corresponds to the graph generated from the “test.fasta” file.
    - Graph_fasta-ommbis_gene-TSPAN6.png corresponds to the graph generated from the “ommbis.fasta” file for the TSPAN6 gene
    - Graph_fasta-ommbis_gene-SCYL3.png corresponds to the graph generated from the “ommbis.fasta” file for the SCYL3 gene

    Args:
        fasta_dict (dict[str, str]): The FASTA sequences obtained after reading the file (see getfasta.py).
        alignment (list[tuple]): The result of aligning the sequences (see alignment_sequence.py).

    Returns:
        NA: Displays the graph directly
    """
    # Create graph
    graph = nx.Graph()
    graph.add_nodes_from(fasta_dict.keys())
    for aTuple in alignment:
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
        "Score d’alignment")

    # Afficher le graph
    plt.show()
