# Step 5 - Statistical analysis

`final_table.csv` is the feature table with the real sound names added.

- `dataset_preparation.ipynb` - removes missing recordings and recordings with more than 30% masking (149 of 159 are kept), then averages the trials of each participant and sound
- `preliminary_data_analysis.ipynb` - tables and plots to explore the data
- `statistical_analysis.ipynb` - Friedman test (8 participants with all six sounds) with Holm correction, then pairwise Wilcoxon tests with Holm correction
