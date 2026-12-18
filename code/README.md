# Gaze coupling and narrative engagement: analysis code

Code for the three studies in the manuscript. Studies 1 and 3 share preprocessing and live in `s1_s3/`; Study 2 lives in `s2/`. Run the notebooks in each folder in step order, from inside that folder.

## Data location

Each notebook sets `DATA_DIR = Path("/mnt/data/media_eye")` in its first cell. Change that one line if the data live elsewhere. Every input is read from, and every output written to, this folder:

```
DATA_DIR/
├── chen_preprocessed/movie_files/       Sherlock preprocessed fMRI, sherlock_movie_s*.nii* (Chen et al., 2017)
├── sherlock/NarrativeEngagement/data/   behavior-engagement-sherlock.mat, behavior-sensory-sherlock.mat (Song et al., 2021)
├── sherlock/Sherlock-BIDS/dataset-2/    Sherlock eye tracking (Nau et al., 2025)
├── ds006642/                            Back to the Future fMRI and eye tracking (Levchenko et al., 2026; OpenNeuro ds006642)
├── back_to_the_future/back_to_future_full.mp4   film file used for luminance and audio (not distributed)
├── s2/data/gaze/                        Study 2 eye tracking (*.hdf5) and task logs (*.csv)
├── s2/data/media_demographics.csv
├── atlas/                               written by s1_s3/step1
├── output/                              written by s1_s3
└── s2/output/                           written by s2
```

## Studies 1 and 3 (`s1_s3/`)

| Notebook | What it produces |
|---|---|
| `step1_sherlock_parcellation` | Sherlock parcel time series (Schaefer-200, 17 networks) |
| `step2_bold_preprocessing_and_covariates` | BTTF nuisance regression and censoring (SI Section 14), analysed TR extents for both datasets, audio envelope and luminance covariates |
| `step3_bold_isc` | Dynamic leave-one-out BOLD-ISC, 30-TR tapered windows |
| `step4_gaze_preprocessing` | Gaze on a 500 Hz TR grid, oculomotor covariates |
| `step5_gaze_isc` | Per-TR leave-one-out Gaze-ISC (500 Hz; 20 Hz for the Sherlock sampling-rate check) |
| `step6_study1_h1` | H1 group and individual tests, Study 1 descriptives, Figure 3, sensitivity grid (Table S2), partial correlation with control variables (SI Section 5) |
| `step7_study3_h3_rq1` | H3 ROI tests and whole-brain maps, Figure 5, ROI parcels (Table S6), Study 3 descriptives (Table S7), RQ1 activation maps and spin tests, Figure 6, Figure S2 |

`song_replication.py` holds the HRF, window taper and phase-randomization functions shared by these notebooks (after Song et al., 2021).

## Study 2 (`s2/`)

| Notebook | What it produces |
|---|---|
| `step0_power_analysis` | A priori power analysis (SI Section 6) |
| `step1_responses_and_demographics` | Trial-level ratings and demographics of included viewers |
| `step2_gaze_preprocessing` | Trial segmentation, gaze preprocessing and trial exclusions (SI Section 10) |
| `step3_isc_and_h2_models` | Trial-level Gaze-ISC, H2 mixed models, cumulative link mixed models (Table S4), models with control variables (Table S5), outcome descriptives and Figure S1, sample demographics, data for Figure 4 |
| `step4_figure4` | Figure 4 |

## Requirements

Python 3 with numpy, pandas, scipy, matplotlib, nibabel, nilearn, statsmodels, h5py, polars, pymer4 and rpy2; R with lme4, lmerTest and ordinal; ffmpeg and ffprobe; curl. Figure notebooks download the Nimbus Sans fonts into `fonts/` on first run.
