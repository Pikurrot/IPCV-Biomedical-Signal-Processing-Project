# Step 2 - Preprocessing and noise filtering

The main problem was short bursts and spikes of noise. We tested a Butterworth filter and a median filter, but they did not help much. Instead we mask the noisy parts, so they are not used later. The masks are found automatically and then corrected by eye.

- `tested_filters_not_implemented/` - the filters we tried and dropped
- `fourier_analysis.ipynb` - looks at the frequencies in the signal (no 50 Hz peak, little baseline wander)
- `artifact_masking.ipynb` - masks the noisy parts and saves `data/txt_masked`
- `ecg_noise_classification.csv` and `noise_classification_legend.txt` - the noise type given to each recording
