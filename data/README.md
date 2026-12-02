# Data

Recordings of the Gima PM10, 9 participants (p1 to p9), 6 conditions (s1 to s6), 3 trials (a, b, c). Each recording is 30 s at 250 Hz (7500 samples). File names look like `p3_s2_b`.

- `raw_dat/` - original `.dat` files from the device (int16)
- `txt/` - the same recordings as text files (made in step 1)
- `txt_masked/` - text files with the noisy parts replaced by NaN (made in step 2)

159 of the 162 planned recordings exist. The 3 missing ones are the silence trials of participant 2.
