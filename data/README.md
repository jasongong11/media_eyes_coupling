# Data
 
## Datasets
 
Studies 1 and 3 reanalyse public datasets, which are not included here; download them from the links below. Study 2's data are in `s2/`.
 
| Study | Dataset | Link | Folder the code reads |
|---|---|---|---|
| 1 | Self-reported engagement for *Sherlock* (Song et al., 2021) | https://github.com/hyssong/NarrativeEngagement | `sherlock/NarrativeEngagement/data/` |
| 1 | Eye-tracking data for *Sherlock* (Nau et al., 2025) | https://osf.io/baw39/ | `sherlock/Sherlock-BIDS/dataset-2/` |
| 2 | Eye-tracking data and self-reported reception outcomes for movie trailers | This repository, `data/s2/` | `s2/data/` |
| 3 | fMRI data for *Sherlock* (Chen, 2016; Chen et al., 2017) | https://dataspace.princeton.edu/handle/88435/dsp01nz8062179 | `chen_preprocessed/movie_files/` |
| 3 | fMRI and eye-tracking data for *Back to the Future* (Levchenko et al., 2026) | https://openneuro.org/datasets/ds006642/versions/1.1.1 | `ds006642/` |
 
Folders are relative to `DATA_DIR`, which the first cell of every notebook sets (see [code/README.md](../code/README.md)). Study 3 also needs the *Back to the Future* film for its luminance and audio covariates, at `back_to_the_future/back_to_future_full.mp4`. The film is not distributed.
 
## Study 2 (`s2/`)
 
110 viewers each watched six of 30 movie trailers, one per genre, in shuffled order. A Tobii Pro Nano recorded binocular gaze at 60 Hz, and viewers rated each trailer after it ended. Only the files of the 110 analysed viewers are included. To run the code, copy `gaze/` and `media_eyes_demographics.csv` into `DATA_DIR/s2/data/`.
 
### `gaze/`
 
Two files per viewer, named `<viewer id>_media_eyes_<date>_<time>`:
 
- `.hdf5`: the eye-tracking recording from PsychoPy's ioHub. Gaze samples for both eyes are in the table `data_collection/events/eyetracker/BinocularEyeSampleEvent`, one row per sample.
- `.csv`: the PsychoPy log of the session, including the trailer shown in each trial and the ratings below.
 
| Column | Measure | Response |
|---|---|---|
| `trailer_selected` or `trailer_condition` | Trailer shown | Path to the trailer file |
| `key_resp_enjoyment.keys` | Enjoyment: "How much did you enjoy watching the movie trailer?" | 1 (did not enjoy at all) to 9 (enjoyed extremely) |
| `key_resp_interest.keys` | Interest: "After watching the movie trailer, how interested are you in watching the full movie?" | 1 (not interested at all) to 9 (extremely interested) |
| `key_resp_willingness.keys` | Motivation: "If you were to purchase a movie ticket in a movie theater for the movie you just watched, how much are you willing to pay for it?" | 1 to 9, meaning $1 to $9 |
| `key_resp_happy_sad.keys` | Emotional valence (Self-Assessment Manikin) | 1 (sad) to 5 (happy) |
| `key_resp_excited_boring.keys` | Arousal (Self-Assessment Manikin) | 1 (boring) to 5 (exciting) |
| `key_resp_watched_trailer.keys` | Had seen this trailer before | 1 = no, 2 = yes |
| `key_resp_watched_movie.keys` | Had seen this movie before | 1 = no, 2 = yes |
| `key_resp_genre.keys` | Genre the viewer judged the trailer to be (not analysed) | 1 to 6, as listed on the response screen |
 
`code/s2/step2_gaze_preprocessing` drops trials with more than 20% missing gaze, which leaves 649 of the 660 trials.
 
### `media_eyes_demographics.csv`
 
Age and gender of the 110 viewers. `id` matches the viewer id in the `gaze/` file names.
 
### `experiment/`
 
The PsychoPy experiment (`media_eye_experiment.psyexp`), the Self-Assessment Manikin images (`SAM/`) and the stimuli: a training clip, the calibration fixation point and the 30 trailers. All trailers are official trailers from IMDb.
 
| Genre | Film | File | IMDb trailer |
|---|---|---|---|
| Action | Gladiator II | `gladiator_2.mp4` | https://www.imdb.com/video/vi3814376985/ |
| Action | Homestead | `homestead.mp4` | https://www.imdb.com/video/vi2124073241/ |
| Action | Ballerina | `ballerina.mp4` | https://www.imdb.com/video/vi4066297369/ |
| Action | F1: The Movie | `f1_the_movie.mp4` | https://www.imdb.com/video/vi2863515673/ |
| Action | Superman | `superman.mp4` | https://www.imdb.com/video/vi2009516313/ |
| Animation | The Wild Robot | `the_wild_robot.mp4` | https://www.imdb.com/video/vi3181889049/ |
| Animation | Flow | `flow.mp4` | https://www.imdb.com/video/vi358598169/ |
| Animation | Mufasa: The Lion King | `mufasa_the_lion_king.mp4` | https://www.imdb.com/video/vi3373057561/ |
| Animation | Elio | `elio.mp4` | https://www.imdb.com/video/vi3414214681/ |
| Animation | Spider-Man: Into the Spider-Verse | `spideman.mp4` | https://www.imdb.com/video/vi3936401945/ |
| Comedy | A Real Pain | `a_real_pain.mp4` | https://www.imdb.com/video/vi2556282393/ |
| Comedy | The Best Christmas Pageant Ever | `the_best_christmas_pageant_ever.mp4` | https://www.imdb.com/video/vi2191444249/ |
| Comedy | Red One | `red_one.mp4` | https://www.imdb.com/video/vi1293993497/ |
| Comedy | The Phoenician Scheme | `the_phoenician_scheme.mp4` | https://www.imdb.com/video/vi4282763545/ |
| Comedy | Heads of State | `head_of_state.mp4` | https://www.imdb.com/video/vi143312921/ |
| Drama | Nickel Boys | `nickel_boys.mp4` | https://www.imdb.com/video/vi2011547929/ |
| Drama | A Complete Unknown | `a_complete_unknown.mp4` | https://www.imdb.com/video/vi2538325529/ |
| Drama | The Fire Inside | `the_fire_inside.mp4` | https://www.imdb.com/video/vi2090125593/ |
| Drama | Drop | `drop.mp4` | https://www.imdb.com/video/vi4163422489/ |
| Drama | Thunderbolts* | `thunderbolts.mp4` | https://www.imdb.com/video/vi637585689/ |
| Horror | Heretic | `heretic.mp4` | https://www.imdb.com/video/vi2504771097/ |
| Horror | Nosferatu | `nosferatu.mp4` | https://www.imdb.com/video/vi1732429337/ |
| Horror | The Damned | `the_damned.mp4` | https://www.imdb.com/video/vi3467168025/ |
| Horror | Sinners | `sinners.mp4` | https://www.imdb.com/video/vi2383464729/ |
| Horror | Final Destination: Bloodlines | `final_destination.mp4` | https://www.imdb.com/video/vi2488781081/ |
| Thriller | The Order | `the_order.mp4` | https://www.imdb.com/video/vi1498334745/ |
| Thriller | Babygirl | `babygirl.mp4` | https://www.imdb.com/video/vi2219034137/ |
| Thriller | Black Bag | `black_bag.mp4` | https://www.imdb.com/video/vi3167209753/ |
| Thriller | The Amateur | `the_amateur.mp4` | https://www.imdb.com/video/vi479381785/ |
| Thriller | The Surfer | `the_surfer.mp4` | https://www.imdb.com/video/vi980797721/ |
