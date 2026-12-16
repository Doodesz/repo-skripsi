---
tags:
  - skripsi/research-log
  - primary-data
  - model-evaluation
  - stai
date: 2026-12-11
aliases:
  - 2026-12-11 Research Note
  - Primary STAI Evaluation Findings
---

# Research Note — Primary STAI Evaluation Findings

**Date:** 2026-12-11  
**Scope:** Phase-aware evaluation of the six WESAD-trained 2-class models against primary-data STAI-6 and STAI-20 labels.

## 1. Evaluation cohort and window selection

- The prediction table contains **3,033 windows from 14 participants**. Strict phase containment retained **2,720**; **280** windows crossing phase boundaries and **33** outside a phase were dropped.
- The configurable `EXCLUDED_PARTICIPANTS` setting removes `dionisiuspa` and `risangd` from performance metrics because their EDA is invalid. Their **182** and **192** phase-contained windows remain in the audit, marked `invalid_eda_signal`.
- The resulting metric set has **2,346 windows from 12 participants**: **502** Phase 1, **1,614** Phase 2, and **230** Phase 3.
- Although the requested evaluation includes every window, only **2/2,346 (0.09%)** are marked both model-ready and feature-complete; **2,344** are incomplete. The normalization step replaces non-finite raw feature values with zero before applying the saved scaler, and inference then predicts on every row. Thus almost all reported metrics describe predictions from incomplete, zero-filled feature vectors—not clean, fully observed model inputs.

**Interpretation:** The evaluation run completed, but these scores are **preliminary diagnostics, not a defensible estimate of model performance on valid primary-data features**. The first priority is to identify why feature completeness is so low and verify that the zero-filled values are appropriate for these windows. Simply filtering to the two ready rows would not produce a useful evaluation.

## 2. Ground-truth behavior

- Phase 1 is assigned class 0 for every participant (pre-test baseline). Phases 2 and 3 use the post-versus-pre score change; a strictly positive change is class 1.
- The two questionnaire forms mostly agree: among the 12 evaluated participants, **11 have the same post-change class**. `apadmai` is the only disagreement: STAI-6 changed by **+1** (class 1), while STAI-20 changed by **−5** (class 0). This accounts for the **144** phase-2/phase-3 windows whose STAI-6 and STAI-20 labels differ.

| Phase | Windows | STAI-6 class 0 / 1 | STAI-20 class 0 / 1 |
|---|---:|---:|---:|
| Phase 1 | 502 | 502 / 0 | 502 / 0 |
| Phase 2 | 1,614 | 516 / 1,098 | 651 / 963 |
| Phase 3 | 230 | 79 / 151 | 88 / 142 |
| **All phases** | **2,346** | **1,097 / 1,249** | **1,241 / 1,105** |

Phase 1 is intrinsically single-class, so its metrics do not measure two-class discrimination. It also adds a block of class-0 observations to pooled scores.

## 3. Pooled window-level results

| Model | STAI-6 accuracy | STAI-6 balanced accuracy | STAI-20 accuracy | STAI-20 balanced accuracy |
|---|---:|---:|---:|---:|
| KNN | 0.532 | 0.500 | 0.471 | 0.500 |
| LDA | 0.532 | 0.500 | 0.471 | 0.500 |
| Random Forest | 0.464 | 0.451 | **0.515** | **0.527** |
| SVM (RBF) | 0.468 | 0.500 | 0.529 | 0.500 |
| SVM (Linear) | 0.532 | 0.500 | 0.471 | 0.500 |
| XGBoost | 0.451 | **0.458** | 0.509 | 0.503 |

The highest raw accuracy is not evidence of useful discrimination here:

- KNN, LDA, and linear SVM predict **class 1 for every evaluated window**; RBF SVM predicts **class 0 for every window**. Their pooled accuracy follows the prevalence of the class they always choose, and balanced accuracy is exactly 0.500.
- Only Random Forest and XGBoost produce both classes. Their pooled balanced accuracies remain close to chance: Random Forest is the best on STAI-20 at **0.527**, while XGBoost reaches only **0.458** on STAI-6.
- The best STAI-6 accuracy (**0.532**) is exactly the class-1 prevalence achieved by the always-class-1 models. The best STAI-20 accuracy among constant predictors (**0.529**) is the class-0 prevalence achieved by RBF SVM.

## 4. Scheme B-style macro-subject window accuracy

The notebook now calculates each participant's window accuracy first, then takes the unweighted mean across the 12 participants. It also reports pooled window accuracy to make the weighting difference explicit.

| Model | STAI-6 pooled | STAI-6 macro-subject | STAI-20 pooled | STAI-20 macro-subject |
|---|---:|---:|---:|---:|
| KNN | 0.5324 | 0.5316 | 0.4710 | 0.4653 |
| LDA | 0.5324 | 0.5316 | 0.4710 | 0.4653 |
| Random Forest | 0.4638 | 0.4681 | 0.5149 | 0.5234 |
| SVM (RBF) | 0.4676 | 0.4684 | 0.5290 | 0.5347 |
| SVM (Linear) | 0.5324 | 0.5316 | 0.4710 | 0.4653 |
| XGBoost | 0.4506 | 0.4455 | 0.5094 | 0.5091 |

Equal subject weighting changes these pooled results only slightly; it does not change the main interpretation. In particular, a macro-subject **accuracy** is still not class-balanced: constant-class predictions can score well when that class is common.

This is **Scheme B-style aggregation, not identical Scheme B validation**. The training notebook's Scheme B refits models in Leave-One-Subject-Out folds on WESAD, holding out each participant in turn. Here, saved WESAD models are applied as-is to primary data; no primary-data LOSO folds or retraining occur. The previous pooled window-level primary-data metric is also not Scheme A: Scheme A randomly splits windows into train/test sets and trains models on those splits, whereas this notebook evaluates frozen models on all eligible primary windows.

## 5. Participant-phase majority-vote results

The complementary participant-phase view has **36 rows per target** (12 participants × 3 phases), rather than treating overlapping windows as independent observations.

| Target | Best balanced accuracy | Model | Accuracy |
|---|---:|---|---:|
| STAI-6 | 0.513 | XGBoost | 0.528 |
| STAI-20 | 0.565 | Random Forest | 0.500 |

For STAI-20, RBF SVM has the highest raw participant-phase accuracy (**0.611**) but still predicts class 0 for every participant-phase; its balanced accuracy is **0.500**. This is another example of why accuracy alone is misleading. These participant-phase results are also very small-sample, repeated measures—not 36 independent participants.

## 6. Main findings and limitations

1. **No convincing transfer performance is demonstrated.** The non-constant models are near chance overall, and four of six models collapse to a constant class on the eligible data.
2. **Input completeness is the main validity concern.** Since 99.91% of metric windows are flagged incomplete, the observed collapse and scores could reflect missing-feature handling rather than the models' ability on valid signals. Do not select a “best” model from these scores yet.
3. **Window-level sample counts overstate independent evidence.** The 2,346 overlapping windows come from only 12 people and share participant-level questionnaire labels. The 36 participant-phase summaries are closer to the labeling unit but still small and correlated within participant.
4. **STAI-6 versus STAI-20 is not an independent replication here.** Their labels differ for just one participant, `apadmai`; the other evaluated participants agree.
5. **Phase 1 warnings are expected from the target design.** Phase 1 contains only class 0, so predictions of class 1 trigger scikit-learn's “y_pred contains classes not in y_true” warning. Two-class balanced accuracy is not meaningfully estimable for this phase; report it as not applicable or keep Phase 1 separate from two-class discrimination claims.

## 7. Recommended next checks

1. Audit raw and derived feature missingness by feature, participant, and window; determine why only two windows are feature-complete/model-ready.
2. Verify that zero-filling before scaling is supported by the training pipeline and is scientifically appropriate for each missing-feature cause. Re-run the evaluation after fixing the upstream cause.
3. Once enough complete inputs exist, report performance on complete windows as the primary result and retain all-window/zero-filled metrics only as a clearly labeled sensitivity analysis.
4. Keep participant-aware reporting and use participant-level uncertainty estimates when drawing conclusions; avoid treating overlapping windows as independent test examples.
5. Treat Phase 1 as a baseline/control check, not as evidence of two-class detection; adjust the metric routine so single-class phases do not produce misleading balanced-accuracy values or avoidable warnings.

## References

- `[[2026-12-11 Primary Data STAI Evaluation Outputs]]` — complete tabular output record from `6a_evaluation.ipynb`.
- `Scripts/6th try/primary_data_processing/4a_normalize_n_standarize.ipynb`
- `Scripts/6th try/primary_data_processing/5a_model_prediction.ipynb`
- `Scripts/6th try/primary_data_processing/6a_evaluation.ipynb`
- `Data/Primary Data/Evaluation/all_model_evaluation_metrics.csv`
- `Data/Primary Data/Evaluation/all_model_confusion_matrices.csv`
- `Data/Primary Data/Evaluation/subject_macro_accuracy.csv`
- `Data/Primary Data/Evaluation/per_subject_window_accuracy.csv`
- `Data/Primary Data/Evaluation/all_subjects_predictions_with_stai_ground_truth.csv`
- `Data/Primary Data/Evaluation/all_subjects_window_phase_filter_audit.csv`
- `Data/Primary Data/Evaluation/phase_window_filter_summary.csv`

## 8. Current Git Working-Tree Changes

This inventory records the working tree **before this documentation update**. Git reported 9 modified tracked files, 263 untracked files, and no staged changes. The untracked set includes this note and three related research notes; the remaining files are data, notebooks/scripts, and generated model artifacts.

### Edited tracked files

- The full-sensor and sliced-sensor 6th-try 2-class notebooks now separate original and target sensor rates, provide polyphase resampling when rates differ, use a 0.4 Hz wrist EDA low-pass cutoff, and use target rates for alignment and ACC features. In the sliced-sensor notebook, the run is configured to rebuild/overwrite sliced pickles from the full-sensor cache; its STAI parser stops at the self-reported protocol conditions and omits the reading tasks.
- Notebook execution counters, output snapshots, and display metadata were also refreshed/reset; the large notebook diffs therefore include regenerated notebook state as well as source changes.
- `Scripts/6th try/fb_code/utils.py::filterSignalFIR` accepts optional `fs`; omitted rates retain the existing 32 Hz ACC default.
- `Scripts/Utils/preview_csv_data_duration.ipynb` now calculates total time from the `Duration` time values rather than summing the placeholder numeric `Duration (min)` column.
- Four pooled PEBL tables were extended: 16 STAI records, 17 pre-questionnaire records, and 8 rows each for Color Stroop and Victoria Stroop. The appended survey data contains repeated identical event rows; verify whether those repetitions are intentional before using the pooled table analytically.
- `[[Perbandingan Pipeline STAI vs Forked]]` gained the rate-aware filtering and primary-ACC gap caveats documented in [[2026-12-10 Research Note]].
- The supporting vault index and implementation notes now include the primary-data pipeline and output inventories: [[MOC - Skripsi Repository]], [[Data Artefacts Overview]], [[Machine Learning Models & Evaluation]], [[Script 6th Try Pipeline (Alkurdi Alignment)]], and [[Scripts Pipeline Evolution (1st to 6th Try)]].

### Newly added data and generated outputs

- `Data/Primary Data/PEBL/` contains participant-specific raw PEBL CSV, HTML-report, and text-summary exports. The pooled questionnaire/Stroop tables above were extended alongside these source records.
- `Data/Primary Data/Signals/` adds 14-participant reconstructed, filtered, and frequency-synchronized signal CSVs, plus three raw signal CSVs. The separate gap-reconstruction option notebooks are exploratory; their presence alone does not establish that gap filling was adopted in the final signal pipeline.
- `Data/Primary Data/Features/` adds 14 windowed and 14 standardized feature pickles. `Data/Primary Data/Inference/` adds per-participant predictions and two all-participant CSV summaries. `Data/Primary Data/Evaluation/` adds 11 evaluation/audit CSVs.
- `Data/6th try/2class_F_S/` adds 15 full-sensor and 15 sliced-sensor feature pickles. `Models/6th try/2class_F_S/` adds six full-sensor model files plus LOSO results, and six sliced-sensor model files plus evaluation summary and LOSO results.
- New processing code includes the eight primary-data processing notebooks (`0_primary_data_preview` through `6a_evaluation`) and `watch_windowing.py`; other additions include primary-data extraction, WESAD preview, signal-gap inspection/options, and `Scripts/Utils/validate_pd_signal.ipynb`.

### Interpretation and related notes

- The primary-data evaluation artifact is recorded in [[2026-12-11 Primary Data STAI Evaluation Outputs]]. Its headline limitation remains that 2,344 of 2,346 metric windows are incomplete and predictions were still produced after non-finite features were replaced with zero; treat the reported scores as preliminary diagnostics, not validated transfer performance.
- [[2026-12-10 Research Note]] records FIR-rate adaptation, ACC timestamp-gap measurements, and distinctions between the WESAD, primary-data, and watch-windowing paths.
- See [[Scripts Pipeline Evolution (1st to 6th Try)]] and [[Data Artefacts Overview]] for the updated source and output inventories.

## 9. Final A–E Comparison and Research Interpretation

This section supersedes earlier recommendations in this note to make complete/model-ready windows the primary result. The final research decision is **not** to run another ready-only accuracy analysis. All results below use the existing phase-aware protocol, which scores every eligible window and retains the `model_ready` flag for interpretation.

### Final modality comparisons

The TEMP target for the final A–E comparison is 1/30 Hz. A and B use the three-modality WESAD model; B differs by reconstructing ACC gaps with PCHIP. C–E are separately trained minimum-modality models:

| Variant | Modalities | Best STAI-6 window result | Best STAI-20 window result | Eligible windows marked model-ready |
| --- | --- | --- | --- | ---: |
| A | ACC + EDA + TEMP | 0.532 accuracy (KNN; balanced accuracy 0.500) | 0.529 accuracy (RBF SVM; balanced accuracy 0.500) | 48 / 2,346 |
| B | ACC + EDA + TEMP; ACC gaps reconstructed with PCHIP | 0.532 accuracy (KNN; balanced accuracy 0.500) | 0.529 accuracy (RBF SVM; balanced accuracy 0.500) | 2,110 / 2,346 |
| C | EDA + TEMP (no ACC) | 0.603 accuracy / 0.605 balanced accuracy (LDA) | 0.565 accuracy / 0.564 balanced accuracy (LDA) | 2,110 / 2,346 |
| D | ACC + TEMP (no EDA) | 0.532 accuracy (constant-class KNN; balanced accuracy 0.500); best balanced accuracy 0.503 (XGBoost) | 0.531 accuracy (XGBoost; balanced accuracy 0.506) | 118 / 2,346 |
| E | ACC + EDA (no TEMP) | 0.544 accuracy / 0.521 balanced accuracy (Random Forest) | 0.545 accuracy / 0.537 balanced accuracy (XGBoost) | 54 / 2,346 |

These are **window-level** estimates over 2,346 eligible windows from 12 participants; 374 phase-contained windows are excluded for invalid EDA in `dionisiuspa` and `risangd`. Each person contributes many overlapping windows, so the window count does not represent independent participants. On C's participant-phase majority-vote results, LDA achieves 0.722 accuracy / 0.731 balanced accuracy for STAI-6 and 0.667 / 0.688 for STAI-20. Each target has only 36 participant-phase units (12 people × 3 phases), so these remain repeated observations rather than 36 independent participants.

### Findings and limits

1. **C is the strongest observed primary-data variant.** EDA+TEMP performs better than A/B and the other pairs on these stored metrics. This is consistent with ACC adding little useful information, or adding domain-mismatched signal, for the current seated SCWT protocol. It does not isolate a causal effect: C uses a separately trained two-modality model, so both modality set and fitted model change.
2. **ACC PCHIP improves the completeness flag, not the measured all-window accuracy.** B raises model-ready eligible windows from 48 to 2,110 while A/B accuracy and balanced-accuracy results remain very similar. This suggests artificially filling ACC gaps did not materially improve the current all-window scores. Since the evaluator scores not-ready windows too, this is not proof that interpolation has zero value for fully observed inputs, and it is not a controlled ready-only test.
3. **The cross-protocol explanation is plausible, not proven.** WESAD's anxiety-related labels arise in a dataset collected around the Trier Social Stress Test (TSST); the primary study uses a computerized Stroop Color-Word Test (SCWT). In the user's protocol, participants remain seated and some keep the wrist/hand nearly still, unlike a presentation-style task that can involve standing and gestures. That difference could cause ACC feature distribution shift. It could also contribute to participants reporting no STAI increase, but the current results do not prove either mechanism. Avoid describing SCWT as universally non-stressful; its effect can differ by participant.
4. **STAI change is heterogeneous.** Several participants did not report an increase, and the post-versus-pre labels are participant-level self-report labels assigned to many windows. Sensor patterns need not align with every participant's perceived stress/anxiety response.
5. **The evaluation is exploratory transfer evidence, not clinical or deployment validation.** The 12 evaluated participants, repeated overlapping windows, two correlated STAI targets, phase-1 all-class-0 baseline labels, and possible WESAD-to-SCWT domain shift constrain interpretation. Pooled window accuracy alone can hide class collapse; balanced accuracy, per-subject tables, and participant-phase outputs should be read alongside it.
6. **No further ready-only score is planned for this thesis analysis.** The B result is considered sufficient evidence for the practical conclusion that reconstructing missing ACC intervals does not meaningfully improve the present all-window model scores.

### Signal-processing rationale (final pipeline)

- **Frequency/time alignment:** `1_fs_sync.ipynb` merges each participant's raw CSVs and reconstructs nominal 25 Hz ACC timestamps within HAL-delivered batches. The WESAD training pipeline separately resamples sensor signals to the chosen target rates. In the final TEMP model bundle, the raw WESAD TEMP samples are resampled to exactly `Fraction(1, 30)`, matching the primary-data 30-second grid.
- **TEMP:** Primary TEMP is approximately one reading per 60 seconds. Linear interpolation onto a 30-second grid inserts a midpoint so a nominal 60-second window can contain at least two TEMP samples. This is a grid-density choice; it does **not** add independent physiological information. Interpolation does not extrapolate beyond recorded endpoints.
- **EDA:** The primary pipeline uses PCHIP for internal gaps created by TDM sensor scheduling. It is chosen as a shape-preserving method to reduce the risk of cubic overshoot; reconstructed values remain estimates, not measured data. It does not extrapolate beyond the first/last recorded EDA sample.
- **ACC:** A leaves raw ACC gaps as observed; B applies PCHIP to the ACC axes to form a comparison variant. Other missing signal gaps remain observed/flagged rather than universally receiving artificial values.
- **Windowing and evaluation:** 60-second windows advance every 6 seconds. Windows that straddle phase boundaries are removed. Phase 1 uses pre-STAI, phases 2 and 3 use post-versus-pre STAI. `EXCLUDED_PARTICIPANTS` keeps `dionisiuspa` and `risangd` visible in audit output but excludes them from performance metrics.

### Recommendations for future studies

1. **Test continuous acquisition for the chosen sensors.** If the hardware and study design permit, acquire a single sensor (or a smaller simultaneous sensor set) continuously rather than cycling modalities with TDM. This may reduce scheduling gaps and simplify alignment; validate battery, SDK, and device constraints before choosing it.
2. **Compare elicitation protocols under a controlled design.** If scientifically and ethically appropriate, compare SCWT and a TSST-style protocol with matched participants, synchronized measurements, and pre/post STAI. Record seated/standing posture and task events so the ACC hypothesis can be tested rather than inferred.
3. **For future model transfer, collect data representative of intended deployment.** Include participant diversity, task intensity, sensor placement, and repeated sessions; use participant-disjoint validation and report uncertainty at the participant level.

### Reproducible result check

[`7_conclusions_n_findings.ipynb`](../../Scripts/6th%20try/primary_data_processing/7_conclusions_n_findings.ipynb) reads the saved A–E metrics, phase-window audits, WESAD LOSO summaries, and TEMP-grid outputs; it asserts shared evaluation counts, exclusions, participant totals, and 30-second TEMP spacing. It intentionally does not calculate accuracy restricted to model-ready rows.

See [[Research Summary]] for the full repository map, 6th-try workflow, final findings, and artifact paths.

## 10. 50% Window-Overlap Experiment

A separate A–E pipeline was run with the window length unchanged at 60 seconds and the hop increased from 6 to 30 seconds. This changes overlap from 90% to 50%. Four new WESAD model sets were trained: A/B share the three-modality model because B changes only primary ACC reconstruction; C, D, and E use their respective modality-pair models. The primary signals, filters, feature definitions, labels, exclusions, standardization approach, and all-eligible-window evaluation were otherwise kept aligned with the previous pipeline.

The primary evaluation produced **613 candidate windows**, **540 phase-contained windows**, and **466 scored windows from 12 participants** per variant. The prior 6-second-hop run scored 2,346 windows, so the new run has about 80% fewer scored windows. Seventy-four windows were excluded for invalid EDA; readiness counts were A 11, B 422, C 422, D 26, and E 12. As before, scores include not-ready windows; this is not a ready-only evaluation.

| Variant | STAI-6 best accuracy / best balanced accuracy | STAI-20 best accuracy / best balanced accuracy |
| --- | --- | --- |
| A | 0.543 RF / 0.520 RF | 0.511 RF / 0.527 RF |
| B | 0.545 RF / 0.521 RF | 0.504 RF / 0.521 RF |
| C | 0.633 XGBoost / 0.628 XGBoost | 0.601 XGBoost / 0.605 XGBoost |
| D | 0.537 KNN / 0.500 KNN | 0.526 RBF SVM / 0.500 KNN |
| E | 0.571 XGBoost / 0.549 XGBoost | 0.509 RF / 0.526 RF |

C (EDA+TEMP) remains the strongest pairwise result under 50% overlap. Relative to the 6-second-hop comparison, its best window-level accuracy and balanced accuracy both increase for STAI-6 and STAI-20. A/B remain near chance, and B's ACC PCHIP still does not materially change the all-window score compared with A. Readiness for B/C remains much higher than A because of ACC-gap reconstruction, not because the windows are independently more informative.

The C participant-phase majority-vote results are 0.722 accuracy / 0.738 balanced accuracy for STAI-6 and 0.667 / 0.701 for STAI-20, based on 36 participant-phase units from 12 people. These are repeated observations, not 36 independent participants.

Interpretation caveat: this is a retrained-windowing sensitivity experiment, not just a re-scoring of the previous models. Both the WESAD training windows and primary-data windows use a 30-second hop in the new run. Fewer overlapping windows reduce redundant examples, but primary-data performance can change due to the new training samples, changed evaluation sample set, and small-cohort variability; the score differences do not establish that 50% overlap is intrinsically superior.

The reproducible outputs and 6-second-hop comparison are saved in [`7_conclusions_n_findings_shift_50.ipynb`](../../Scripts/6th%20try/primary_data_processing_window_shift_50/7_conclusions_n_findings_shift_50.ipynb). The new training notebooks and all A–E primary pipeline notebooks are under `Scripts/6th try/2class_window_shift_50/` and `Scripts/6th try/primary_data_processing_window_shift_50/`.

## 11. STAI-increase-only participant evaluation

An additional evaluation cell was added and executed in all ten A–E evaluation notebooks: the original 6-second-hop pipeline and the 50%-overlap pipeline. For each target separately, participants with a zero post-versus-pre STAI delta were removed from **all** their phases. The post-delta label is used for both phases 2 and 3. This is an outcome-conditioned responder subgroup analysis, not a replacement for the all-participant results above.

The STAI-6 cohort retains 8 participants (1,566 windows in the original pipeline; 311 at 50% overlap). The STAI-20 cohort retains 7 participants (1,385 and 275 windows, respectively). The no-increase lists are `adwa`, `ajiw`, `astrid`, and `lisbet` for STAI-6; STAI-20 additionally excludes `apadmai`. `dionisiuspa` is also labeled no-increase but was already omitted from the metric cohort because of invalid EDA.

| Pipeline | Variant | STAI-6 best window accuracy (model) / best balanced accuracy (model) | STAI-20 best window accuracy (model) / best balanced accuracy (model) |
| --- | --- | --- | --- |
| Original | A | 0.798 KNN / 0.521 Random Forest | 0.798 KNN / 0.545 Random Forest |
| Original | B | 0.798 KNN / 0.522 Random Forest | 0.798 KNN / 0.542 Random Forest |
| Original | C (EDA+TEMP) | 0.750 RBF SVM / 0.703 LDA | 0.748 Linear SVM / 0.680 LDA |
| Original | D | 0.798 KNN / 0.528 XGBoost | 0.798 KNN / 0.529 XGBoost |
| Original | E | 0.798 KNN / 0.592 XGBoost | 0.798 KNN / 0.594 XGBoost |
| 50% overlap | A | 0.804 KNN / 0.582 Random Forest | 0.804 KNN / 0.590 Random Forest |
| 50% overlap | B | 0.804 KNN / 0.588 Random Forest | 0.804 KNN / 0.592 Random Forest |
| 50% overlap | C (EDA+TEMP) | 0.775 LDA / 0.758 XGBoost | 0.775 LDA / 0.742 XGBoost |
| 50% overlap | D | 0.804 KNN / 0.500 KNN | 0.804 KNN / 0.500 KNN |
| 50% overlap | E | 0.804 KNN / 0.629 XGBoost | 0.804 KNN / 0.627 XGBoost |

### Interpretation

The raw-accuracy increase is not, by itself, evidence that the models improved. In the filtered window cohorts, class 1 makes up 79.8% of original-pipeline windows and 80.4% of 50%-overlap windows. For A, B, D, and E, the highest raw accuracy is a constant class-1 KNN prediction and exactly matches that prevalence; its balanced accuracy is 0.500 in most of these cases. Report class balance and balanced accuracy alongside raw accuracy.

C (EDA+TEMP) is the noteworthy subgroup result: its best all-phase window balanced accuracy is 0.703/0.680 for STAI-6/STAI-20 in the original pipeline and 0.758/0.742 at 50% overlap. Its participant-phase majority-vote results are 0.833 accuracy / 0.844 balanced accuracy and 0.810 / 0.821 in the original pipeline; at 50% overlap they are 0.875 / 0.875 and 0.857 / 0.857. These results suggest possible phase discrimination among participants who reported an increase, but the filtered cohorts contain only 8 and 7 people, and their repeated windows/phases are not independent. This does not establish improved performance on the full participant population.

By construction, phase 1 in this responder cohort has only class 0, while phases 2 and 3 have only class 1. Per-phase balanced accuracy therefore reduces to recall for that phase's sole class; use all-phase balanced accuracy for two-class subgroup discrimination. The warnings about predictions from a class absent in a phase's ground truth are expected under this setup.

Each notebook saves six filtered evaluation CSVs in a new `stai_increase_only/` subfolder inside its existing variant output directory. The original evaluation CSVs were verified unchanged. The ten notebook cells and their rendered tables are under `Scripts/6th try/primary_data_processing/` and `Scripts/6th try/primary_data_processing_window_shift_50/`.
