# Skripsi Repository — Grand Research Summary

**Last consolidated:** 2026-12-11  
**Project:** WESAD-based wearable state-anxiety research, sensor-modality reduction, primary-data collection, and smartwatch implementation.

## Executive summary

This repository contains the research trail and implementation for adapting physiological-signal machine learning from WESAD to a primary wearable study. It includes the WESAD dataset and a forked/reference feature pipeline, successive preprocessing and modeling experiments, primary smartwatch signals plus PEBL questionnaire/task records, an Android Wear OS/Samsung Health Sensor SDK measurement app, trained model artifacts, and the Obsidian thesis knowledge base.

The central technical question is whether a small smartwatch-feasible wrist sensor set can transfer from WESAD to a new task. The final 6th-try work compares three wrist modalities (ACC, EDA, TEMP), an ACC-gap reconstruction variant, and the three possible two-modality combinations. The strongest observed primary-data result is the EDA+TEMP variant (C), particularly LDA: 0.603 window accuracy / 0.605 balanced accuracy for STAI-6 and 0.565 / 0.564 for STAI-20. These are exploratory results, not validated clinical performance.

The results support the possibility that wrist ACC is poorly matched to this seated, computerized SCWT protocol, where some participants scarcely move their hands. WESAD's stress protocol is different and can produce different movement patterns. This is a plausible domain-shift explanation, not a causal finding: the variants have different feature sets and are separately trained. More representative data and a controlled protocol comparison would be required to test the hypothesis.

The 6th-try primary evaluation deliberately retains every eligible phase-contained window, including rows marked not model-ready. ACC PCHIP (B) raises the ready flag count from 48 to 2,110 of 2,346 eligible windows, while all-window performance changes little. This supports the practical conclusion that artificial ACC-gap reconstruction did not materially improve the current scores; it does not prove interpolation can never help or establish performance on clean-only inputs. A ready-only accuracy calculation is not part of the final thesis analysis.

On C's participant-phase majority-vote evaluation, the best LDA results are 0.722 accuracy / 0.731 balanced accuracy for STAI-6 and 0.667 / 0.688 for STAI-20. Each target has 36 participant-phase units from 12 people (three phases per person), so these are repeated observations rather than 36 independent participants.

## Research aim and data

- **Source training data:** WESAD, with chest and wrist physiological signals and protocol labels. The sliced-smartwatch experiments retain wrist ACC, EDA, and TEMP; model training uses 15 available WESAD subjects.
- **Primary study:** wearable signals collected during the user's computerized Stroop Color-Word Test (SCWT), alongside PEBL questionnaire/task exports and STAI pre/post measurements. The analyzed evaluation cohort has 14 participants; 12 are included in accuracy metrics.
- **Questionnaires/labels:** the final 2-class target is based on participant STAI change. Phase 1 uses pre-STAI; phases 2 and 3 use post-versus-pre labels. STAI-6 and STAI-20 are evaluated separately. These participant-level labels are attached to many overlapping windows, so they are not independent per-window annotations.
- **Deployment:** `Deployment/test1` is an Android/Wear OS measurement application built around Samsung Health Sensor SDK. It logs wearable measurements and task/phase markers to CSV. The primary-data processing notebooks consume exported sensor data; this is a data-collection and deployment prototype, not proof of a clinically validated real-time model.

## Repository map

| Area | Role |
| --- | --- |
| `WESAD/` | Source WESAD dataset files used for model development. |
| `_forked/` | Reference/upstream fork code and feature definitions used for alignment and comparisons. |
| `Scripts/` | Historical experiments, data extraction, signal analysis, training and primary-data processing notebooks, plus shared helper code. |
| `Data/` | Raw and derived WESAD/primary data, PEBL exports, synchronized/reconstructed/filtered signals, window features, inference results, and evaluation tables. |
| `Models/` | Serialized model/scaler bundles and training/LOSO summaries. Variant-specific directories separate model versions. |
| `Deployment/test1/` | Wear OS/Samsung Health Sensor SDK Android application source and build configuration. |
| `PDF/` | Thesis proposal and supporting research documents. |
| `_Obsidian Notes/` | Research logs, methodology, data/model inventories, pipeline history, and this consolidated summary. |
| `Scripts/6th try/fb_code/` | Shared fork-derived signal and feature helper functions used by the research notebooks. |

The top-level README describes an earlier, generic WESAD preprocessing layout. For current primary-data and 6th-try execution, use the notebooks and artifact paths listed below rather than assuming that older README paths describe the latest pipeline.

## 6th-try scripts: what the folder does

`Scripts/6th try/` contains the developed WESAD-to-primary-data modeling workflow and supporting exploration:
- `wesad_data_preview.ipynb` and `primary_data_processing/0_primary_data_preview.ipynb` inspect source and primary signals.
- `analyze_sensor_modality_weight.ipynb` explores modality contribution/feature importance.
- `primary_data_processing/2_0_reconstruct_methods.ipynb` compare candidate reconstruction methods; these are method exploration, distinct from the chosen pipeline configuration.
- `primary_data_processing/1_fs_sync.ipynb` combines a participant's raw CSV exports, retains ACC/EDA/TEMP and phase/task markers, and reconstructs nominal 25 Hz timestamps within HAL-batched ACC callbacks. This is timestamp untangling for primary ACC; it is not the same operation as resampling every channel in WESAD training.
- `2class/` holds two-class WESAD training paths: full modality, sliced wrist modalities, and minimum-modality pairs. `3class/` holds the three-class STAI training experiment.
- `primary_data_processing/2a`–`2e` create signal variants, reconstruct selected gaps, apply filtering, save signals, and preview results. A is the three-modality baseline; B additionally reconstructs ACC; C/D/E represent EDA+TEMP, ACC+TEMP, and ACC+EDA.
- `3a`–`3e` extract 60-second window features with a 6-second hop, yielding highly overlapping windows, and preserve signal-quality/readiness metadata.
- `4a`–`4e` select pair/model feature schemas, impute non-finite numeric features as zero where required for model compatibility, and standardize with the scaler associated with the corresponding trained model.
- `5a`–`5e` apply saved model/scaler bundles to primary windows and save per-window predictions and summaries.
- `6a`–`6e` attach phase-appropriate STAI ground truth, enforce phase containment, honor participant exclusions, and create window-level, participant-phase, per-subject, Scheme-B-style macro-subject, confusion-matrix, and report outputs.
- `7_conclusions_n_findings.ipynb` reads the saved evaluation/training artifacts and reproduces cross-variant counts and summary tables without retraining or doing a ready-only evaluation.
- `watch_windowing.py` implements the reusable wrist time-window feature extraction used by the primary pipeline.

### WESAD resampling and feature/model training

The WESAD training notebooks distinguish original raw sensor frequencies from target device frequencies and use polyphase resampling (`resample_poly`) when rates differ. In the final sliced TEMP 1/30 Hz run, source and target rates are:

| Wrist signal | WESAD source rate | Training target rate | Resampling |
| --- | ---: | ---: | --- |
| ACC | 32 Hz | 32 Hz | None; already at target rate |
| EDA | 4 Hz | 1 Hz | Polyphase downsampling |
| TEMP | 4 Hz | exactly `Fraction(1, 30)` Hz | Polyphase downsampling |

Using `Fraction(1, 30)` retains an exact rational rate. WESAD EDA is low-pass filtered at 0.4 Hz, then standardized for tonic/phasic decomposition. ACC is FIR-filtered and used for time-domain and spectral features, including nested 5-second subwindows shifted by 0.25 seconds. TEMP contributes basic statistics, dynamic range, and slope; it is not given an additional physiological low-pass filter.

The 2-class training notebooks parse STAI values and protocol event times, attach baseline-relative labels to condition-contained windows, extract features, and run:

1. **Scheme A:** naive random window split. Because neighboring windows overlap heavily, this can put near-duplicate observations into both train and test partitions and produce optimistic scores.
2. **Scheme B:** leave-one-subject-out (LOSO) evaluation. Each fold holds out a subject, providing a more meaningful subject-independent WESAD validation.

Serialized artifacts pair estimators with their fitted scaler and ordered feature list. Primary-data standardization and inference must use the matching bundle; using a scaler trained for a different feature/modality/rate schema is invalid.

### Primary-data signal and feature pipeline

The primary-data notebooks apply this sequence to the smartwatch exports. These operations are distinct from WESAD training resampling: notably, TEMP is interpolated linearly in primary data, while WESAD TEMP is resampled with `resample_poly`.

1. **Combine and untangle timestamps:** `1_fs_sync.ipynb` merges each participant's CSVs and retains sensors and task/phase markers. HAL-batched ACC callbacks are detected when adjacent arrival timestamps differ by more than **500 ms**. Existing samples in each batch are assigned nominal **25 Hz** timestamps, spaced **40 ms** apart. This repairs timestamps; it does not generate new ACC measurements.
2. **Reconstruct EDA:** all variants put primary EDA on a **1 Hz** grid using SciPy `PchipInterpolator`. Duplicate timestamps are averaged first. The grid begins at the first valid EDA observation and ends at the last grid point within the observed interval, so there is no endpoint extrapolation. PCHIP is shape-preserving and reduces overshoot risk compared with unconstrained cubic interpolation, but the inserted values remain estimates, not measured physiology. `TDM_GAP_THRESHOLD_S = 2.5` marks long EDA intervals in the preview; it does **not** gate whether PCHIP is applied—the grid is constructed across the observed interval.
3. **Align TEMP:** when TEMP is part of the variant, each available temperature channel is linearly interpolated with `numpy.interp` onto a **1/30 Hz** grid (one sample every **30 seconds**). Since primary TEMP is roughly one observation per 60 seconds, this inserts a midpoint between typical observations. It can provide two grid samples in a 60-second window, but adds no independent physiological information. The grid is bounded by the observations and does not extrapolate.
4. **Handle ACC gaps by variant:** A retains the existing ACC samples and gaps. B interpolates each ACC axis with PCHIP onto a regular **25 Hz** grid. `ACC_GAP_THRESHOLD_S = 0.06` is used for gap auditing/readiness, not as the condition for selectively interpolating only certain gaps. C, D, and E use the A-style observed ACC path where ACC is included; C does not use ACC.

#### Exact primary-data filter settings

| Signal   | Filter and settings                                    | Sampling rate used | Order of operations                                                                                      |
| -------- | ------------------------------------------------------ | -----------------: | -------------------------------------------------------------------------------------------------------- |
| EDA      | Butterworth low-pass, **0.4 Hz cutoff**, **6th order** |               1 Hz | After EDA reconstruction; then standardized and decomposed into SCR (phasic) and SCL (tonic) by NeuroKit |
| ACC axes | FIR low-pass, **0.4 Hz cutoff**, **64 taps**           |              25 Hz | After reconstruction in B; otherwise applied to observed ACC samples while gaps remain                   |
| TEMP     | No additional low-pass filter                          |       1/30 Hz grid | Linear interpolation only                                                                                |

The shared FIR helper builds coefficients with SciPy `firwin` (which defaults to a Hamming window) and applies the filter with `lfilter`. The Butterworth helper also uses `lfilter`, not zero-phase `filtfilt`; therefore filtering is causal and can produce an initial startup transient. The WESAD ACC training call uses the helper's default **32 Hz** rate, while primary ACC explicitly uses **25 Hz**. They share the nominal cutoff and tap count, but the different sampling rates mean their discrete filter responses are not exactly identical. TEMP is not filtered in either path.

5. **Window and extract features:** `3a`–`3e` create **60-second windows every 6 seconds**, so adjacent windows overlap substantially. ACC features summarize the axes and net acceleration, absolute integrals and peak frequencies, plus 5-second subwindows advanced by **0.25 seconds**. A subwindow is counted as regularly covered when it has approximately the expected ACC sample count and no inter-sample gap above **0.06 seconds**. EDA features include EDA/SCR/SCL statistics, slope, and dynamic range; TEMP features include summary statistics, slope, and dynamic range.
6. **Standardize and preserve quality indicators:** `4a`–`4e` select each model's exact ordered feature schema, replace non-finite numeric features with zero where required for model compatibility, and apply the scaler paired with that trained model. The `model_ready` flag records feature completeness and ACC gap status; it does not prevent prediction.
7. **Predict and evaluate:** `5a`–`5e` apply the saved WESAD models to primary windows. `6a`–`6e` attach phase-appropriate PEBL STAI labels: Phase 1 uses pre-STAI; Phases 2 and 3 use post-versus-pre change. Windows crossing phase boundaries are removed. `EXCLUDED_PARTICIPANTS` keeps `dionisiuspa` and `risangd` in audit outputs but excludes them from performance metrics. Both STAI-6 and STAI-20 are evaluated.

The final evaluation includes every eligible window, including rows marked not model-ready. It is not a ready-only score. For the final A–E comparison, each variant has 3,033 candidates; 2,720 are phase-contained, 374 invalid-EDA windows are excluded, and 2,346 windows from 12 participants are scored.

For notebook-level implementation details, see `primary_data_processing/1_fs_sync.ipynb`, `2a_reconstruct_n_filter_acc_filt.ipynb`, `2b_reconstruct_n_filter_acc_pchip.ipynb`, `3a_windowing.ipynb`, `watch_windowing.py`, and `2class/Sliced_sensor_modals/stai_2class_fs_sync_sliced_sensor_temp_1_30.ipynb`.

## Final primary-data results

Each variant has 3,033 candidate windows. Strict phase filtering retains 2,720 windows; excluding 374 invalid-EDA windows leaves **2,346 scored windows from 12 participants**. `dionisiuspa` and `risangd` remain in the audit but not the metric cohort. The metric run scores every eligible window regardless of `model_ready`.

| Variant | Selected modalities / change | Ready among scored windows | Best STAI-6 window accuracy (balanced accuracy) | Best STAI-20 window accuracy (balanced accuracy) |
| --- | --- | ---: | --- | --- |
| A | ACC + EDA + TEMP; baseline | 48 / 2,346 | 0.532 KNN (0.500; constant class) | 0.529 RBF SVM (0.500; constant class) |
| B | ACC + EDA + TEMP; ACC gaps reconstructed with PCHIP | 2,110 / 2,346 | 0.532 KNN (0.500; constant class) | 0.529 RBF SVM (0.500; constant class) |
| C | EDA + TEMP | 2,110 / 2,346 | 0.603 LDA (0.605) | 0.565 LDA (0.564) |
| D | ACC + TEMP | 118 / 2,346 | 0.532 KNN (0.500; constant class); best balanced 0.503 XGBoost | 0.531 XGBoost (0.506) |
| E | ACC + EDA | 54 / 2,346 | 0.544 Random Forest (0.521) | 0.545 XGBoost (0.537) |

The B-vs-A score differences are negligible even though readiness rises sharply. Therefore, for this evaluation setup, adding artificial ACC gap samples did not materially improve all-window model scores. It is not a test of clean-window performance and does not establish that all signal reconstruction is useless.

C is the strongest pairwise result. Its relative improvement is consistent with a hypothesis that ACC is unhelpful or domain-mismatched for the seated SCWT setting. However, each pair has its own trained model, so this is not a perfectly controlled ACC ablation. More importantly, WESAD's TSST-based collection context differs from seated computerized SCWT; movement signatures, protocol intensity, labels, and population can all shift. The data support investigating this mismatch, not claiming it caused the result. Participants who report no STAI increase are also valid observations; task exposure does not guarantee a subjective increase.

Window-level sample sizes are not participant counts: 2,346 records come from 12 participants and overlap every 6 seconds. Participant-phase summaries provide only 36 units per target and still repeat observations within a person. Balanced accuracy and subject-level outputs should accompany raw accuracy, especially because some models predict only one class.

The study's final decision is **not** to compute a new accuracy metric restricted to ready windows. Record that explicitly when presenting the existing outputs: they are all-eligible-window results with readiness as a quality flag.

## Research conclusions

### Supported by repository evidence

- The final TEMP preprocessing target is 1/30 Hz and reconstructed primary TEMP timestamps follow 30,000 ms intervals.
- PCHIP reconstruction increases model-ready coverage in B relative to A; the all-window score tables change little.
- EDA+TEMP (C) has higher observed scores than the other variants in the saved primary-data tables.
- The evaluated primary-data cohort is small (12 included participants) and labels are participant-level STAI responses mapped to phases/windows.
- The deployment data path involves scheduled/TDM collection and ACC callback batching, both of which complicate temporal completeness and alignment.

### Plausible but unproven interpretations

- TSST-versus-SCWT differences, seated posture, and low hand motion could shift ACC features away from the WESAD distribution.
- A less stressful experience for some participants could help explain no positive STAI change, but this depends on individual subjective response.
- C's stronger result may mean ACC contributes noise in this context, but trained-model/feature-set changes and the small cohort prevent causal attribution.

### Study limitations

- Small number of primary participants, repeated overlapping windows, subjective self-report targets, and possible STAI-6/STAI-20 disagreement.
- Domain shift between WESAD and primary participants, tasks, posture, sensor placement/hardware, and acquisition schedule.
- Pooled metrics include windows marked not model-ready; zero-imputed features can influence predictions.
- Scheme A random-window validation may leak overlapping windows across train/test. LOSO is more appropriate for model generalization, but primary-data external validation remains limited.
- PCHIP and linear interpolation fill values mathematically; they cannot restore unobserved physiology or guarantee a genuine signal.

## Recommended next-study directions

1. Collect continuous signals from the selected sensor(s), or reduce simultaneous sensor count so TDM scheduling is unnecessary, if device SDK, battery, and study requirements allow.
2. Compare SCWT with a TSST-style protocol in a controlled, ethically approved design; standardize and record posture, hand movement, task events, and STAI timing.
3. Recruit more participants, keep participant-disjoint evaluation, and report uncertainty at the participant level.
4. Validate sensor placement/device sampling and signal coverage prospectively; treat readiness, missingness, and interpolation provenance as explicit data-quality metadata.
5. Avoid interpreting wearable predictions as a clinical anxiety diagnosis without a separately designed validation and safety/ethics framework.

## Key files and records

- 6th-try workflow: `Scripts/6th try/primary_data_processing/`
- WESAD two-class full-modality model: `Scripts/6th try/2class/stai_2class_fs_sync.ipynb`
- WESAD sliced sensor, TEMP 1/30 Hz model: `Scripts/6th try/2class/Sliced_sensor_modals/stai_2class_fs_sync_sliced_sensor_temp_1_30.ipynb`
- WESAD pairwise TEMP 1/30 Hz model variants: `Scripts/6th try/2class/Minimum_sensor_modals/stai_2class_fs_sync_minimum_sensor_{c,d,e}_*_1_30.ipynb`
- Reusable primary feature extraction: `Scripts/6th try/primary_data_processing/watch_windowing.py`
- Reproducible final A–E checks: `Scripts/6th try/primary_data_processing/7_conclusions_n_findings.ipynb`
- A–E evaluation output folders: `Data/Primary Data/Evaluation/{TEMP_1_30,ACC_PCHIP_TEMP_1_30,C_EDA_TEMP_1_30,D_ACC_TEMP_1_30,E_ACC_EDA_1_30}/`
- Final dated findings: `Research Notes/2026-12-11 Research Note.md`
- Repository/data/model maps: `MOC - Skripsi Repository.md`, `Scripts & Implementation/Data Artefacts Overview.md`, and `Scripts & Implementation/Machine Learning Models & Evaluation.md`

## Note on interpretation

This summary is a research synthesis of the current repository and notebook outputs, not an independent clinical assessment or causal analysis. Treat model results as exploratory academic evidence and preserve the distinction between measurements, interpolated values, model predictions, and subjective questionnaire labels.

## Follow-up: 50% window-overlap experiment

A parallel A–E pipeline was added under `Scripts/6th try/2class_window_shift_50/` and `Scripts/6th try/primary_data_processing_window_shift_50/`. It keeps 60-second windows but changes their hop from 6 seconds (90% overlap) to 30 seconds (50% overlap), retrains four model bundles (A/B share one three-modality bundle), then reruns primary feature extraction, standardization, inference, and phase-aware evaluation into isolated artifact folders.

Each variant generated 613 candidate primary windows; 540 were phase-contained, 74 were excluded for invalid EDA, and 466 windows from 12 participants were scored. This is approximately 80% fewer scored windows than the 2,346-window 6-second-hop evaluation. All eligible windows are still included, including those marked not-ready.

| Variant      | STAI-6 best accuracy / balanced accuracy | STAI-20 best accuracy / balanced accuracy |
| ------------ | ---------------------------------------- | ----------------------------------------- |
| A            | 0.543 / 0.520                            | 0.511 / 0.527                             |
| B            | 0.545 / 0.521                            | 0.504 / 0.521                             |
| C (EDA+TEMP) | 0.633 / 0.628                            | 0.601 / 0.605                             |
| D            | 0.537 / 0.500                            | 0.526 / 0.500                             |
| E            | 0.571 / 0.549                            | 0.509 / 0.526                             |

C remains the strongest pairwise result. Its best window-level scores rise relative to the 6-second-hop run for both STAI targets, while A/B remain near chance and B's ACC interpolation still does not materially improve on A. This is a retrained sensitivity experiment, not an isolated change to evaluation overlap: both WESAD training windows and primary windows were regenerated with the new hop. Sample counts and models differ, so score changes cannot establish that 50% overlap is inherently better. The detailed saved comparison and participant-phase metrics are in `Scripts/6th try/primary_data_processing_window_shift_50/7_conclusions_n_findings_shift_50.ipynb`; see the 2026-12-11 research note for full tables and interpretation.

## Follow-up: STAI-increase-only subgroup evaluation

The A–E evaluation notebooks now include a second, target-specific analysis that removes participants with no post-versus-pre increase from **all** phases. It retains 8 participants for STAI-6 and 7 for STAI-20; the post-delta label is used for both phases 2 and 3. These are exploratory responder-subgroup results, not a replacement for the all-participant evaluation.

The raw accuracy rise requires careful interpretation: class 1 accounts for 79.8% of the original-pipeline responder windows and 80.4% at 50% overlap. In A, B, D, and E, the best raw window accuracy is a constant class-1 prediction that matches this prevalence; balanced accuracy is usually 0.500. C (EDA+TEMP) is more promising in this subgroup: best window-level balanced accuracy is 0.703/0.680 for STAI-6/STAI-20 in the original pipeline and 0.758/0.742 at 50% overlap. C's participant-phase majority-vote balanced accuracy is 0.844/0.821 and 0.875/0.857, respectively.

This may indicate phase discrimination among responders, but it does not demonstrate improved full-population accuracy: the cohort is selected using its STAI outcome, contains only 8/7 people, and includes repeated windows and phases. Phase-specific metrics are also one-class by construction (phase 1 is class 0; phases 2 and 3 are class 1); per-phase balanced accuracy is therefore only recall for the sole class. Full details and all A–E values are in the 2026-12-11 research note. Filtered CSVs are kept separately in each evaluation variant's `stai_increase_only/` folder, preserving the original outputs.