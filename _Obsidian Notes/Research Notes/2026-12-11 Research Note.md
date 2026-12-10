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
