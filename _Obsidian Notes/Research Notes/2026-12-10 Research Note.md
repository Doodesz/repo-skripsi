---
tags:
  - skripsi/research-log
  - primary-data
  - preprocessing
  - signal-processing
  - accelerometer
  - wesad
date: 2026-12-10
aliases:
  - 2026-12-10 Research Note
  - FIR Sample-Rate Adaptation & ACC Gap Assessment
---

# Research Note — FIR Sample-Rate Adaptation & Primary ACC Gaps

**Date:** 2026-12-10  
**Scope:** WESAD/primary-data FIR design, EDA filter-rate check, and timestamp-gap assessment for `AccelerometerContinuous`.

## 1. Rate-Aware FIR Design

- `Scripts/6th try/fb_code/utils.py::filterSignalFIR` now accepts `fs` (Hz). If omitted, it uses `fs_dict["ACC"]` (32 Hz), preserving the existing WESAD behavior.
- `Scripts/6th try/primary_data_processing/2_reconstruct_n_filter.ipynb` sets `ACC_FS_HZ = 25.0`, estimates each input's median ACC rate from positive timestamp intervals, rejects rates outside a 5% tolerance, and passes `fs=ACC_FS_HZ` to the FIR helper.
- WESAD training declares wrist ACC at 32 Hz and can continue using the default. The rate parameter changes the FIR's normalized cutoff for the input rate; it does not resample the signal.
- EDA is not using the fixed ACC rate. `butter_lowpass_filter(data, cutoff, fs, order)` takes `fs` explicitly, and the primary-data notebook passes its reconstructed EDA rate of 1 Hz. That matches the current frequency-synced training pipeline's EDA rate.

## 2. Primary ACC Timestamp-Gap Audit

Measured the 14 CSV files in `Data/Primary Data/Signals/Freq_synced` using a nominal 25 Hz interval (40 ms):

- 471,900 observed ACC rows; median interval was 40 ms in every subject.
- 575 intervals exceeded 60 ms; 199 exceeded 200 ms; 8 exceeded 1 second.
- The largest interval was 6.67 seconds.
- Estimating missing rows as `round(interval_seconds * 25) - 1` for intervals above 60 ms gives 3,323 absent samples, roughly 0.7% of expected observations. This is an interval-based estimate, not a reconstruction of what motion occurred.
- As a temporal-overlap diagnostic using the model's 5-second ACC subwindows (0.25-second stride) inside 60-second windows (6-second stride), 109,695/666,160 subwindows overlapped at least one >60 ms gap (16.5%); 2,672/3,028 60-second windows overlapped one (88.2%). With the stricter >200 ms gap threshold, the figures were 6.0% and 61.0%.
- These are generic full-session window overlaps, not counts of labeled model examples or measured inference failures. A window touching a single short gap is counted the same as one touching a long dropout.

## 3. Interpretation and Next Validation

- ACC is a motion signal, unlike the slow tonic EDA trend. PCHIP across long ACC gaps would invent a smooth trajectory and can erase unobserved movement bursts; do not blanket-reconstruct ACC using the EDA strategy.
- Gaps can still bias the current causal filtering and ACC features. `lfilter` sees successive rows as successive 25 Hz samples even across timestamp discontinuities; affected 5-second statistics may have distorted standard deviation, absolute integral, or peak frequency.
- The aggregate missing-sample estimate is low, but several subjects have long gaps and many sliding windows touch at least one gap. These counts establish a preprocessing concern, not that inference is significantly affected.
- Recommended next step: compare features and predictions under timestamp-aware segmentation/quality exclusion versus the current processing, ideally with synthetic gaps masked in continuous ACC segments. Avoid interpolating long dropouts unless a validation demonstrates that it improves the intended features.
- Matching the FIR design to 25 Hz does not by itself make 25 Hz primary data equivalent to the WESAD model's 32 Hz ACC input. If applying a WESAD-trained model, downstream window sizing and peak-frequency calculations must also use a consistent rate or the primary signal must be resampled to 32 Hz, followed by validation.
- The new `Scripts/Utils/validate_pd_signal.ipynb` audit confirms that the 25 Hz primary ACC stream still has timestamp gaps. It only flags intervals and counts overlapping windows; it does not pass those windows through feature extraction or insert missing-value rows.
- The regenerated 2-class WESAD pickles contain 4,095 feature rows across 15 subjects and have no missing or infinite values in their 83 ACC-derived feature columns. This is a feature-table integrity check, **not** evidence that primary ACC is gap-free; the pickles do not contain the raw primary ACC samples.
- In `stai_2class_fs_sync.ipynb`, the outer join creates expected ACC NaNs at timestamps belonging to other sensor clocks. `aggregate_acc_subwindows` drops rows without all three ACC axes, then forms subwindows by sample count. This handles sparse outer-join rows, not genuine timestamp gaps. A real missing interval is not automatically represented by a NaN row; if the same sample-count logic were applied to a gapped stream, samples on either side could be treated as adjacent, potentially distorting features. No gap-aware exclusion, timestamp-aware segmentation, or ACC reconstruction currently occurs in that path.

## 4. Interpreting Gap-Overlap Denominators

- The new validation notebook counts unique nominal 5-second windows across each full primary-data recording at a 0.25-second step: 12,119/75,542 (16.04%) overlap a >60 ms timestamp gap.
- The earlier 16.5% figure (109,695/666,160) counted 5-second subwindows nested inside every overlapping 60-second model window, so the same physical time segments can be counted repeatedly. Its separate 2,672/3,028 (88.2%) figure counts 60-second windows that touch a gap. These are different denominators, not conflicting gap measurements.

## 5. Classification Results After Source/Target Rate Synchronization

- The `stai_2class_fs_sync.ipynb` fix separates the raw sensor sampling rates from target feature rates and resamples before timestamp alignment, addressing the anomalous candidate-window count caused by mismatched ACC/EDA timestamps.
- The saved Validation Scheme B (15-fold LOSO) summaries show higher pooled accuracy for all eight compared classifiers than the original `stai_2class_alkurdi_alignment.ipynb` outputs:

| Classifier | Original pooled accuracy | Rate-synchronized pooled accuracy | Change |
|---|---:|---:|---:|
| Random Forest (max_depth=4) | 0.7346 | 0.7495 | +1.49 pp |
| Random Forest (max_depth=25) | 0.7319 | 0.7394 | +0.75 pp |
| XGBoost | 0.7414 | 0.7492 | +0.78 pp |
| SVM (RBF) | 0.7204 | 0.7231 | +0.27 pp |
| KNN (k=5) | 0.6764 | 0.7106 | +3.42 pp |
| SVM Linear (C=1.0) | 0.6496 | 0.6523 | +0.27 pp |
| SVM Linear (C=0.9) | 0.6501 | 0.6532 | +0.31 pp |
| LDA | 0.6266 | 0.6437 | +1.71 pp |

- These are saved notebook results under the same LOSO evaluation setup, not evidence that timestamp synchronization alone caused the improvement. The synchronized version changes sampling-rate handling and resulting feature values; treat this as a promising observed comparison, not a causal or statistical-significance claim.

## 6. Primary Watch Windowing Specification Cross-Check

Compared `Scripts/6th try/primary_data_processing/3a_windowing.ipynb` and its `watch_windowing.py` implementation with `Scripts/6th try/2class/stai_2class_fs_sync.ipynb`:

- The configured main windows match: **60 seconds** long, advancing by **6 seconds**.
- The configured ACC subwindows also match: **5 seconds** long, advancing by **0.25 seconds**.
- The ACC sampling rates differ by design: primary watch windowing uses **25 Hz**, while the WESAD reference uses **32 Hz**. EDA is configured at **1 Hz** in both.
- The window-selection semantics are not identical. Primary watch windowing anchors elapsed time at `SessionStart` (or the earliest timestamp if that marker is absent) and generates windows over the full recording. The STAI pipeline keeps only windows strictly contained in exactly one protocol condition; windows outside conditions or overlapping multiple conditions are discarded.
- Endpoint handling differs: `watch_windowing.py` selects samples in a half-open `[start, end)` interval, while the STAI pipeline slices with `df.loc[ts_start:ts_end]`, which includes both endpoints.
- The primary pipeline is wrist-only and retains windows with ACC gaps while recording gap-quality flags; the STAI reference extracts wrist and chest features and its ACC subwindows are formed by sample count after dropping missing rows.

**Conclusion:** the numeric window durations and shifts are aligned, but the two pipelines should not be treated as behaviorally identical windowing implementations. The condition filter, endpoint convention, sampling rates, sensor scope, and ACC-gap handling differ.

## References

- `Scripts/6th try/fb_code/utils.py`
- `Scripts/6th try/primary_data_processing/2_reconstruct_n_filter.ipynb`
- `Scripts/6th try/primary_data_processing/3a_windowing.ipynb`
- `Scripts/6th try/primary_data_processing/watch_windowing.py`
- `Scripts/6th try/2class/stai_2class_alkurdi_alignment.ipynb`
- `Scripts/6th try/2class/stai_2class_fs_sync.ipynb`
- `Scripts/Utils/validate_pd_signal.ipynb`
- `Data/Primary Data/Signals/Freq_synced/*.csv`