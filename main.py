# Importation des librairies
import re
import networkx as nx
from Bio import Align
import matplotlib.pyplot as plt
import matplotlib as mpl
from matplotlib import colormaps


# Importation des fonctions
from gestfasta import *
from seq_alignment import *
from from_list_of_tuple_to_table import *
from display_graph import *
from display_correlation_heatmap import *

# Importation du fichier
filename = input(
    "Enter your file name (example.fasta)\n File name: ")
while (not re.search(r".fasta", filename)):
    filename = input(
        "Please enter the file name with the .fasta extension\n File name: ")
gene = input("Select the gene to analyze (For the line >Macropus|ENSG00000000003|TSPAN6, the gene name to enter is TSPAN6): ")
fastas = getfasta(filename, gene)
print("====================Results============================")
print("There are", len(fastas.keys()),
      "organisms associated with this gene in the file")
for f in fastas.keys():
    print(f)

# alignment
align = alignment(fastas)
table = display_table(align)
print("The alignment yields the following results:")
print(table)

# Graph
display_graph(fastas, align)

# Correlation heatmap
corr_table = make_correlation_table(align)
display_correlation_heatmap(corr_table)
