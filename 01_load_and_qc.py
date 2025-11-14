"""
01_load_and_qc.py

Download GSE8671 colorectal cancer dataset, extract expression matrix,
and save it to data/processed/expression_matrix.txt.
"""

import GEOparse
import pandas as pd
import os

# Create folders if they don't exist
os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)

print("Downloading GSE8671 dataset...")
gse = GEOparse.get_GEO("GSE8671", destdir="data/raw", annotate_gpl=True)

print("Extracting expression matrix...")

# Combine all sample tables into a DataFrame
samples = {}
for gsm_name, gsm in gse.gsms.items():
    tbl = gsm.table[['ID_REF', 'VALUE']].set_index('ID_REF')
    samples[gsm_name] = tbl['VALUE']

expr = pd.DataFrame(samples)
print("Expression matrix shape:", expr.shape)

# Save processed data
expr.to_csv("data/processed/expression_matrix.txt", sep="\t")
print("Saved processed expression matrix to data/processed/expression_matrix.txt")
