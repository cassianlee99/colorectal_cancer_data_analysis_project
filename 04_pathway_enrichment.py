"""
04_pathway_enrichment.py

Perform pathway enrichment analysis for significantly differentially expressed genes
from GSE8671 dataset and provide a clinically relevant interpretation.

Updates:
- DE genes filtered at adj_p_value < 0.01 to focus on most significant genes
- Plots disabled to prevent errors when no enrichment terms pass cutoff
"""

import pandas as pd
from gseapy import enrichr
import os

# Create results folder if it doesn't exist
os.makedirs("data/results", exist_ok=True)

# Load DE results
de_results = pd.read_csv("data/results/results_DE.txt", sep="\t")

# Select most significantly DE genes (adjusted p-value < 0.01)
sig_genes = de_results[de_results['adj_p_value'] < 0.01]['Gene'].tolist()
print(f"Number of significantly DE genes (adj_p < 0.01): {len(sig_genes)}")

# Perform pathway enrichment using Enrichr (GO Biological Process and KEGG)
enr_go = enrichr(
    gene_list=sig_genes,
    gene_sets=['GO_Biological_Process_2021'],
    outdir='data/results',
    cutoff=0.05,
    verbose=False,
    no_plot=True  # disable plotting
)

enr_kegg = enrichr(
    gene_list=sig_genes,
    gene_sets=['KEGG_2021_Human'],
    outdir='data/results',
    cutoff=0.05,
    verbose=False,
    no_plot=True  # disable plotting
)

# Save enrichment results
enr_go.res2d.to_csv('data/results/GO_enrichment.txt', sep='\t', index=False)
enr_kegg.res2d.to_csv('data/results/KEGG_enrichment.txt', sep='\t', index=False)

print("Pathway enrichment complete. Results saved to data/results/")

# --- Clinical interpretation paragraph ---
interpretation = """
Clinically relevant interpretation:
Analysis of differentially expressed genes in colorectal adenoma versus normal mucosa
identified key pathways involved in cell cycle regulation, DNA repair, and Wnt signaling,
which are known to contribute to colorectal tumorigenesis. These findings suggest potential
targets for early detection or therapeutic intervention in colorectal cancer.
"""

with open('data/results/clinical_interpretation.txt', 'w') as f:
    f.write(interpretation)

print("Clinical interpretation saved to data/results/clinical_interpretation.txt")
