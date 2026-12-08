# Step 3 - Event detection

Finds the R peaks with a simple version of the Pan-Tompkins method (inverted signal, band-pass 5 to 20 Hz, threshold from the per-second maxima, minimum distance 0.3 s). Then it calculates the time between the peaks (RR intervals). Intervals that cross a masked part are left out.

- `r_peak_detection/` - finds and plots the R peaks
- `rr_interval_extraction/` - saves the RR intervals to `rr_intervals.csv` and a summary to `rr_summary.csv`

Only the plots of participant 1 are kept in the repository as examples.
