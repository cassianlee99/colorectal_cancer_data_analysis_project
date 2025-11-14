Cancer Genomics Differential Expression Project (GSE8671)

Project Overview

* This project demonstrates a complete cancer genomics bioinformatics workflow using publicly available colorectal adenoma and normal mucosa transcriptomics data (GEO: GSE8671).

Note: The data/raw/ folder containing the original GEO dataset is excluded from GitHub due to file size. It can be downloaded directly from GSE8671

The pipeline includes:

* Data loading \& quality control
* Exploratory data analysis (PCA and plots)
* Differential expression analysis (Normal vs Tumour samples)
* Pathway enrichment analysis (GO and KEGG)
* Clinical interpretation of key pathways

This project highlights skills in Python programming, data analysis, genomics, and clinical bioinformatics.





Data Sources

* GEO accession: GSE8671
* Samples: 32 Normal mucosa, 32 colorectal adenoma/tumour
* For simplicity, samples GSM215051–GSM215082 were annotated as Normal and GSM215083–GSM215114 as Tumour, based on GEO metadata.





Workflow

1\. Data Loading \& QC

* Script: 01\_load\_and\_qc.py
* Downloads GEO dataset, extracts expression matrix, and performs basic quality checks.



2\. Exploratory Data Analysis

* Script: 02\_exploratory\_plots.py
* Performs PCA and generates exploratory plots for initial data exploration.



3\. Differential Expression Analysis

* Script: 03\_differential\_expression.py
* Performs t-tests for all genes between Normal and Tumour groups.
* Results saved to data/results/results\_DE.txt.



4\. Pathway Enrichment \& Clinical Interpretation

* Script: 04\_pathway\_enrichment.py
* Filters significantly DE genes (adj\_p\_value < 0.01)
* Performs GO Biological Process and KEGG enrichment using gseapy
* Results saved to data/results/GO\_enrichment.txt and data/results/KEGG\_enrichment.txt
* Short clinical interpretation saved to data/results/clinical\_interpretation.txt





Key Skills Demonstrated

* Python for genomics data analysis
* Handling large biological datasets (GEO)
* Differential gene expression analysis
* Pathway enrichment and interpretation (GO/KEGG)
* Clinical interpretation linking bioinformatics results to colorectal tumorigenesis
* Reproducible data science workflow with clear folder structure





Clinical Relevance

* Analysis identifies cell cycle, DNA repair, and Wnt signalling pathways, which are known drivers of colorectal adenoma progression.
* Highlights potential targets for early detection or therapeutic intervention in colorectal cancer.
