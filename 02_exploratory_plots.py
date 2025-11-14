"""
02_exploratory_plots.py

Load the expression matrix, perform basic QC, and generate exploratory plots
(Boxplot and PCA) for colorectal cancer dataset.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.decomposition import PCA
import os

# Create figures folder if it doesn't exist
os.makedirs("data/figures", exist_ok=True)

# Load expression matrix
expr = pd.read_csv("data/processed/expression_matrix.txt", sep="\t", index_col=0)

print("Expression matrix loaded. Shape:", expr.shape)

# --- QC checks ---
print("\nQC summary:")
print("Missing values per sample:")
print(expr.isnull().sum())
print("\nBasic statistics:")
print(expr.describe())

# --- Boxplot of expression distributions ---
plt.figure(figsize=(12,6))
sns.boxplot(data=expr)
plt.xticks(rotation=90)
plt.title("Expression distribution per sample")
plt.tight_layout()
plt.savefig("data/figures/boxplot_expression.png")
plt.close()
print("Boxplot saved to data/figures/boxplot_expression.png")

# --- PCA plot ---
pca = PCA(n_components=2)
expr_transposed = expr.transpose()  # PCA expects samples as rows
pca_result = pca.fit_transform(expr_transposed)

plt.figure(figsize=(8,6))
plt.scatter(pca_result[:,0], pca_result[:,1])
for i, sample in enumerate(expr_transposed.index):
    plt.text(pca_result[i,0], pca_result[i,1], sample, fontsize=8)
plt.xlabel("PC1")
plt.ylabel("PC2")
plt.title("PCA of samples")
plt.tight_layout()
plt.savefig("data/figures/pca_plot.png")
plt.close()
print("PCA plot saved to data/figures/pca_plot.png")
