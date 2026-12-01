# Stimuli

The sounds are built from four YouTube videos with `ffmpeg` and `numpy`. The `.wav` files are not stored in the repository (about 180 MB), run the script to make them.

| Sound | Source video | Level (RMS) |
|---|---|---|
| Relaxing bird sounds | "Forest Birdsong Nature Sounds-Relaxing Bird Sounds for Sleeping-Calming Birds Chirping Ambience", johnnielawson | -30 dBFS |
| Pop | Ke$ha, "Die Young (Official Video)", Kesha | -18 dBFS |
| Rap | Eminem, "Rap God (Explicit)", EminemMusic | -16 dBFS |
| Screams | "Crowd panic sound effect", TheMSsoundeffects | -16 dBFS |

## Scripts

- `make_stimuli_60s.py` - first version, 60 s files
- `make_stimuli_120s.py` - 120 s files, one switch in the middle
- `make_stimuli_120s_cyclic.py` - **final version**. 120 s stereo, 44.1 kHz. The mixes repeat a 30 s cycle four times, so every 30 s recording contains the whole pattern.

## Final files

`01_silence`, `02_relaxing`, `03_pop`, `04_rap`, `05_screaming` and the mixes `06` to `09`.
The escalation mix (`09_cyclic_escalation_rap_then_scream`) repeats this cycle: 0 to 10 s bird sounds, rap from 10 s with the birds lowered, screams added from 20 s.

## Usage

```bash
uv run --with numpy --with scipy python make_stimuli_120s_cyclic.py <folder with relax/pop/rap/scream .wav> <output folder>
```
