# Heart rate and HRV during auditory stimulation

Biomedical Signal Processing project (Budapest, 2026), Topic 7: assessment of cardiac autonomic function through ECG-derived HRV during personalized auditory stimulation.

We check if different sounds change heart rate and heart rate variability (HRV) compared with silence.

## The experiment

We recorded the ECG of 9 healthy students (aged 22 to 25) with a Gima PM10 handheld monitor, while they listened to 6 conditions through noise-cancelling headphones: silence, relaxing bird sounds, pop, rap, screams and an escalation mix of bird sounds, rap and screams. Each condition has 3 trials of 30 seconds, sampled at 250 Hz. 159 of the 162 planned recordings exist.

## Main results

- Mean HR, SDNN, RMSSD and pNN50 all differ between the sounds (Friedman test, 8 participants with all six sounds, Holm corrected).
- Heart rate was highest for rap and screams, about 6 bpm above silence.
- The pairwise tests did not show which two sounds differ, because the group is too small.

## Folders

| Folder | Content |
|---|---|
| `stimuli/` | scripts that build the sounds, and their sources |
| `data/` | raw `.dat`, text and masked recordings |
| `01_data_loading/` | convert and plot the recordings |
| `02_preprocessing/` | noise analysis and masking |
| `03_event_detection/` | R peaks and RR intervals |
| `04_feature_extraction/` | HR and HRV features |
| `05_statistical_analysis/` | dataset preparation and tests |
| `report/` | figures for the report |
| `docs/` | project plan and device file reader |

## How to run

Run the steps in order from 01 to 05, each notebook from its own folder.

```bash
pip install -r requirements.txt
```

The stimuli scripts also need `ffmpeg`. The sound files are not stored in the repository, see `stimuli/README.md`.

## Team

Csenge, Bao Nguyen Tran, Eric López. Analysis pipeline by Csenge. Claude (Anthropic) was used to help with scripts and ideas.
