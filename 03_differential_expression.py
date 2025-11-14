"""
03_differential_expression.py

Perform differential expression (DE) analysis between Normal and Tumour
samples for GSE8671 dataset. Saves results to data/results/results_DE.txt
"""

import pandas as pd
from scipy.stats import ttest_ind
import os

# Create results folder if it doesn't exist
os.makedirs("data/results", exist_ok=True)

# Load expression matrix
expr = pd.read_csv("data/processed/expression_matrix.txt", sep="\t", index_col=0)

# Load phenotype mapping
pheno = pd.read_csv("data/processed/phenotype.txt", sep="\t", index_col=0)

# Separate samples by group
normal_samples = pheno[pheno['group'] == 'Normal'].index
tumour_samples = pheno[pheno['group'] == 'Tumour'].index

# Run t-test for each gene
results = []
for gene in expr.index:
    normal_vals = expr.loc[gene, normal_samples]
    tumour_vals = expr.loc[gene, tumour_samples]
    stat, pval = ttest_ind(tumour_vals, normal_vals)
    results.append([gene, stat, pval])

# Save results
results_df = pd.DataFrame(results, columns=['Gene', 't_stat', 'p_value'])
results_df['adj_p_value'] = results_df['p_value'] * len(results_df)  # simple Bonferroni correction
results_df.sort_values('adj_p_value', inplace=True)
results_df.to_csv("data/results/results_DE.txt", sep="\t", index=False)

print("Differential expression analysis complete!")
print("Results saved to data/results/results_DE.txt")
