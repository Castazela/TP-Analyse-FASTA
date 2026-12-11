# Importation des librairies
import re
import networkx as nx
from Bio import Align
import matplotlib.pyplot as plt
import matplotlib as mpl
from matplotlib import colormaps


# Importation des fonctions
from gestfasta import *
from alignement_sequence import *
from from_list_of_tuple_to_table import *
from display_graph import *
from display_correlation_heatmap import *

# Importation du fichier
filename = input(
    "Donnez le nom de votre fichier (exemple.fasta)\n Nom du fichier : ")
while (not re.search(r".fasta", filename)):
    filename = input(
        "Entrez le nom du fichier avec le .fasta svp\n Nom du fichier : ")
gene = input("Choisissez le gène à analyser (Pour la ligne >Macropus|ENSG00000000003|TSPAN6, le nom du gène à entrer est TSPAN6) : ")
fastas = getfasta(filename, gene)
print("====================Résultats============================")
print("Il y a", len(fastas.keys()),
      "organismses concernés par ce gène dans le fichier")
for f in fastas.keys():
    print(f)

# Alignement
align = alignement(fastas)
table = display_table(align)
print("L'alignement donne les résultats suivants :")
print(table)

# Graph
display_graph(fastas, align)

# Correlation heatmap
corr_table = make_correlation_table(align)
display_correlation_heatmap(corr_table)
