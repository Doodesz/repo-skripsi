---
tags:
  - skripsi/research-log
  - primary-data
  - preprocessing
  - frequency-sync
  - wesad
  - eda
  - signal-processing
  - stai-2class
date: 2026-12-09
aliases:
  - 2026-12-09 Research Note
  - Primary Data Signal Preview & Frequency Syncing (WESAD vs Primary)
---

# Research Note — Primary Data Signal Preview, Preprocessing Sequence & Frequency Syncing

**Date:** 2026-12-09  
**Workspace:** [`_Obsidian Notes/Research Notes/`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/_Obsidian%20Notes/Research%20Notes/)  
**Notebooks & Scripts:**
- [`primary_data_preview.ipynb`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Scripts/6th%20try/primary_data_processing/primary_data_preview.ipynb)
- [`stai_2class_alkurdi_alignment.ipynb`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Scripts/6th%20try/2class/stai_2class_alkurdi_alignment.ipynb)
- [`stai_2class_fs_sync.ipynb`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Scripts/6th%20try/2class/stai_2class_fs_sync.ipynb)
- [`_forked/fb_code/feature_extraction.py`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/_forked/fb_code/feature_extraction.py)

**Connected Vault Artifacts & Specifications:**
- [[2026-11-23 Research Note]]
- [[2026-11-19 Research Note]]
- [[Pipeline STAI User (v2_stai)]]
- [[Wrangling & Sinkronisasi Multimodal]]

---

## 1. Primary Data Signal Preview
- Added a read-only preview cell in [`primary_data_preview.ipynb`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Scripts/6th%20try/primary_data_processing/primary_data_preview.ipynb) to inspect all subjects in [`Data/Primary Data/Signals/Raw`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Data/Primary%20Data/Signals/Raw) without modifying raw files.
- Handled subjects with multiple CSVs by concatenating all `*.csv` files per subject and sorting by `Timestamp` (epoch ms → `Asia/Jakarta`).
- Plotted each available signal (`HeartRateContinuous`, `EdaContinuous`, `SkinTemperatureContinuous`, `AccelerometerContinuous`, `PpgGreenLegacy`, `PpgIrLegacy`, `PpgRedLegacy`, `SpO2_BASE`, `SpO2_POST`) as **dots** (`"."`, `markersize=2`) so missing periods remain visible as gaps rather than interpolated lines.
- Extracted and overlaid phase start markers (`SessionStart`, `Phase1PageEntered`, `Phase2PageEntered`, `Phase_2_Started_1`, `Phase3PageEntered`, `Phase_3_Started_1`, `FinishPageEntered`).

## 2. Recommended Preprocessing Sequence
1. **Frequency Syncing (Resampling to a Uniform Grid) + Gap Reconstruction** — downsample the higher-frequency source to match the lower-frequency source, then reconstruct gaps on the uniform grid.
2. **Filtering** — apply digital filters after uniform-grid resampling and gap filling.
3. **Phase Segmentation / Windowing** — slice by phase start timestamps.
4. **Normalization / Standardization** — apply last (per-subject baseline normalization, and training-split-only scaling to avoid leakage).

## 3. Sampling Rate (`Fs`) Comparison: WESAD vs. Primary Data
| Modality | WESAD Wrist (`RAW_FS`) | Primary Data (`Raw` empirical) | Lower Fs |
| :--- | :--- | :--- | :--- |
| **EDA** (`EdaContinuous`) | 4 Hz | ~1 Hz (`mean_dt ≈ 1.00 s`) | Primary Data (1 Hz) |
| **TEMP** (`SkinTemperatureContinuous`) | 4 Hz | < 0.2 Hz (`dt > 5 s`, sparse) | Primary Data |
| **HR / BVP** (`HeartRateContinuous` vs `BVP`) | 64 Hz (BVP) | ~1 Hz (HR) | Primary Data (1 Hz) |
| **ACC** (`AccelerometerContinuous`) | 32 Hz | ~817–1000 Hz (`median_dt = 0.001 s`, likely batched) | WESAD (32 Hz) |

## 4. Frequency-Synced Model (`stai_2class_fs_sync.ipynb`)
- Duplicated [`stai_2class_alkurdi_alignment.ipynb`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Scripts/6th%20try/2class/stai_2class_alkurdi_alignment.ipynb) into [`stai_2class_fs_sync.ipynb`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Scripts/6th%20try/2class/stai_2class_fs_sync.ipynb) and updated `RAW_FS` to `{'ACC': 32, 'BVP': 64, 'EDA': 1, 'TEMP': (1/5), 'label': 700}`.
- **Nyquist error encountered:** `butter_lowpass_filter(eda_df['EDA'], 1.0, RAW_FS['EDA'], 6)` raised `ValueError: Digital filter critical frequencies must be 0 < Wn < 1` because `1.0 Hz` cutoff exceeds Nyquist (`0.5 Hz`) at `1 Hz` sampling rate.
- Confirmed in [`_forked/fb_code/feature_extraction.py`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/_forked/fb_code/feature_extraction.py#L103-L106) and [`_forked/data_wrangling.py`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/_forked/data_wrangling.py#L166-L170) that Alkurdi's original pipeline used the same 6th-order Butterworth low-pass filter at `1.0 Hz` (valid at WESAD's `4 Hz`).
- **Resolution:** Kept native `1 Hz` for EDA (avoiding artificial upsampling) and lowered the wrist EDA low-pass cutoff to `0.4 Hz` in [`stai_2class_fs_sync.ipynb`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Scripts/6th%20try/2class/stai_2class_fs_sync.ipynb).
- **Observation:** As expected, the lower-frequency [`stai_2class_fs_sync.ipynb`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Scripts/6th%20try/2class/stai_2class_fs_sync.ipynb) model loses accuracy compared to the original [`stai_2class_alkurdi_alignment.ipynb`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Scripts/6th%20try/2class/stai_2class_alkurdi_alignment.ipynb) model.

### ACC Sub-Window Aggregation (`aggregate_acc_subwindows`)
- Inside each **60-second** main window, `aggregate_acc_subwindows` splits wrist ACC (`ACC_x`, `ACC_y`, `ACC_z` at `32 Hz`) and chest ACC (`ACC_x_C`, `ACC_y_C`, `ACC_z_C` at `700 Hz`) into overlapping **5.0-second** sub-windows (`ACC_WINDOW_LENGTH_SECONDS = 5.0`) shifted by **0.25 seconds** (`ACC_WINDOW_SHIFT_SECONDS = 0.25`), yielding **221 sub-windows** per 60s window.
- For each of the 6 ACC axes in each sub-window, it computes 3 statistics (`std`, `abs_integral`, `peak_freq`) via `_safe_acc_feature_values`.
- It then aggregates those 221 values per statistic into **mean** (`ACC_sub_<col>_<stat>_mean`) and **standard deviation** (`ACC_sub_<col>_<stat>_std`), producing 36 summary features plus `ACC_subwindow_count`.
- **Comparison vs. Alkurdi (`_forked`):** Alkurdi's original [`_forked/fb_code/feature_extraction.py`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/_forked/fb_code/feature_extraction.py#L228-L241) computes `abs_integral` and `peak_freq` directly on the full 60s window without 5s sub-windowing. Our sub-window aggregation is more appropriate for ACC because it preserves short-term movement bursts/variability across the minute and aligns with the original WESAD 5s/0.25s ACC windowing (Schmidt et al., 2018), whereas Alkurdi's approach is only preferable for strict 1-to-1 baseline replication or lower dimensionality.
