# Step 4 - Feature extraction

Calculates these features for every recording:

- mean HR - average heart rate
- mean RR - average time between beats
- SDNN - how much the RR intervals vary
- RMSSD - how much they change from one beat to the next
- pNN50 - percentage of neighbouring intervals that differ by more than 50 ms

Files: `feature_extraction.ipynb` (features, `feature_summary.csv`, `quality_summary.csv`, `feature_plots/`) and `high_rmssd_validation.ipynb`, which checks some very high RMSSD values by looking at the signal.
