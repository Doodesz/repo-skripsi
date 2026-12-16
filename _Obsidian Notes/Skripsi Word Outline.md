# Skripsi Word Outline: Chapter 4 (Research Methods) & Chapter 5 (Results and Discussion)

> [!info] Purpose & Alignment Note
> This document is a writing blueprint for **Chapter 4 (Research Methods & System Implementation)** and **Chapter 5 (Results & Discussion)** of the skripsi, synthesized directly from `_Obsidian Notes/Research Summary.md`, `_Obsidian Notes/Research Summary (Bahasa Indonesia).md`, the approved proposal (`PDF/Proposal Skripsi Rizqy J Rev0 - ...pdf`), the Wear OS acquisition source (`Deployment/test1/`), the 6th-try WESAD modeling notebooks, and the final primary-data notebooks (`0_` through `7_`).
>
> **Important Proposal-to-Implementation Mapping Note:**
> Your Bahasa Indonesia proposal originally mapped methodology in `BAB 3 METODOLOGI` (Planned Scenarios 1–5, ECG/BVP + skin temp sensors, 1 Hz / moving-average filtering, 0.25s shift, 4 models with 5-Fold CV, `.tfl` watch deployment). Because hardware/SDK constraints and empirical discoveries during execution reshaped the final **6th-try pipeline**, Chapter 4 must document the **actual implemented methodology** while transparently explaining each justified engineering adaptation from the proposal (and you should ensure Bab 3 in Word stays consistent with Chapter 4).

---

## Quick Source Map (What Each Chapter Section Draws From)

| Thesis Section | Primary Code, Notebooks & Notes to Cite/Inspect |
| :--- | :--- |
| **Ch. 4 — WESAD Pipeline** | `Scripts/6th try/fb_code/utils.py`, `analyze_sensor_modality_weight.ipynb`, `3class/stai_3class_alkurdi_alignment.ipynb`, `stai_2class_fs_sync.ipynb`, `stai_2class_fs_sync_sliced_sensor_temp_1_30.ipynb`, `stai_2class_fs_sync_minimum_sensor_{c,d,e}_*_1_30.ipynb`, `stai_2class_sliced_sensor_temp_1_30_window_shift_50.ipynb` |
| **Ch. 4 — Wear OS App & SDK** | `Deployment/test1/app/build.gradle.kts`, `TrackingManager.kt`, `CsvLogger.kt`, `MainActivity.kt`, `MainViewModel.kt`, `_Obsidian Notes/Research Notes/2026-10-29 Research Note.md` |
| **Ch. 4 — Primary Pipeline** | `Scripts/6th try/primary_data_processing/watch_windowing.py`, `0_primary_data_preview.ipynb`, `1_fs_sync.ipynb`, `2_0_reconstruct_methods.ipynb`, `2a_reconstruct_n_filter_acc_filt.ipynb`, `2b_reconstruct_n_filter_acc_pchip.ipynb`, `3a_windowing.ipynb`, `3c_eda_temp_windowing.ipynb`, `4a_normalize_n_standarize.ipynb`–`4e`, `5a_model_prediction.ipynb`, `6a_evaluation.ipynb`, `6c_eda_temp_evaluation.ipynb`, `7_conclusions_n_findings.ipynb`, `7_conclusions_n_findings_shift_50.ipynb` |
| **Ch. 5 — WESAD & Primary Results** | `_Obsidian Notes/Research Summary.md`, `Models/6th try/...`, `_Obsidian Notes/Research Notes/2026-12-11 Primary Data STAI Evaluation Outputs.md`, `Data/Primary Data/*` (`pre-qy-study`, PEBL Stroop reports) |

---

# CHAPTER 4: RESEARCH METHODS AND IMPLEMENTATION
*(Indonesian equivalent: **BAB 4 METODE PENELITIAN DAN IMPLEMENTASI SISTEM**)*

---

## 4.1 Research Architecture & Overall Experimental Design

### What to Write
- **Two-Stage Cross-Domain Framework:** Frame the study around a two-stage translational workflow:
  1. **Stage 1 (Lab Benchmark — WESAD):** Train, audit, and progressively slice anxiety-detection models on the public WESAD dataset (`S2–S11`, `S13–S17`, $N=15$) to identify dominant wearable modalities and uncover validation leakage gaps.
  2. **Stage 2 (Field Transfer — Primary Wear OS Study):** Deploy a custom Wear OS acquisition app, collect multimodal wrist sensor data alongside induced cognitive stress (PEBL Stroop tasks) and pre/post psychometric labels (Indonesian STAI Form Y-1), reconstruct TDM/sampling gaps, and evaluate trained WESAD models across **five controlled primary-processing variants (A–E)** without fine-tuning on primary subjects.
- **Mapping Proposal Scenarios to Realized 6th-Try Experiments:** Briefly bridge the 5 scenarios proposed in the proposal (`BAB 3`) to the realized experimental suite:
  - Validation leakage audit (**Scheme A** 80/20 random split vs. **Scheme B** 15-fold Leave-One-Subject-Out / LOSO CV).
  - Modality contribution weighting & progressive sensor reduction (**Full 154 features -> Wrist-Sliced A/B 61 features -> Pairwise C/D/E 20/47/55 features**).
  - Real-world Wear OS TDM/PCHIP reconstruction experiments (**Variants A–E**).
  - Sensitivity analyses (**50% window overlap / 30s hop** vs. **90% overlap / 6s hop**, plus **`stai_increase_only` responder subgroup**).
- **Proposal vs. Implementation Deviations Summary:** Introduce a crisp summary table noting the key justified shifts between the initial proposal and the final 6th-try pipeline (sensor selection due to Samsung SDK `PERMISSION_ERROR`, cutoff frequencies, window hops, expanded model suite, and offline `.joblib` evaluation).

### Suggested Tables & Figures
- **Figure 4.1:** End-to-End Two-Stage Research Pipeline Diagram (Stage 1 WESAD Training/Ablation -> `.joblib` Model Bundles -> Stage 2 Wear OS Acquisition, Primary Signal Reconstruction Variants A–E, and Multi-Granularity Evaluation).
- **Table 4.1:** Reconciliation of Initial Thesis Proposal vs. Final Implemented 6th-Try Methodology (Sensors, Resampling/Filtering, Windowing, Classifiers, Validation, Deployment Mode).

---

## 4.2 Stage 1: WESAD Dataset Preparation, Preprocessing, and Feature Engineering

### 4.2.1 WESAD Cohort, Protocol & Binary/3-Class Ground-Truth Labeling
#### What to Write
- **Participants & Modalities:** Describe the **15 valid WESAD subjects** (`S2–S11`, `S13–S17`). Distinguish the **Full-Sensor benchmark** (wrist `EDA`, `TEMP`, `ACC` + chest `ECG` = **154 features**) from the **Wrist-Sliced / Minimum-Sensor models** aligned with the available smartwatch modalities (wrist `ACC`, `EDA`, `TEMP` = **61**, **20**, **47**, or **55 features**).
- **Ground-Truth Operationalization:** Explain how raw WESAD post-phase STAI changes relative to baseline ($\Delta\text{STAI}$) were mapped to binary classes:
  - **Class 0 ($\Delta \le 0$):** Non-increase / baseline state.
  - **Class 1 ($\Delta > 0$):** State anxiety increase.
  - State the empirical fact that **15/15 subjects** exhibit $\Delta > 0$ during the Trier Social Stress Test (TSST).
- **Exact Window Counts & Class Balance:**
  - **Main 6s hop (90% overlap, 60s window):** **4,095 windows** total — Class 0: **1,785 (43.59%)**, Class 1: **2,310 (56.41%)**.
  - **Sensitivity 30s hop (50% overlap, 60s window):** **826 windows** total — Class 0: **362 (43.83%)**, Class 1: **464 (56.17%)**.
- **Exploratory 3-Class Benchmark Note:** Mention `3class/stai_3class_alkurdi_alignment.ipynb` ($\pm 1/24$ normalized threshold across **154 features** and **4,095 windows**), explaining it was evaluated as a WESAD benchmark before scoping cross-domain primary transfer to binary detection.

### 4.2.2 Frequency Synchronization (`fs_sync`), Causal Filtering & Bug-Fix Integrity
#### What to Write
- **Polyphase Downsampling (`scipy.signal.resample_poly`):** Explain how WESAD native rates were downsampled to match primary Wear OS effective rates so feature distributions remain comparable:
  - `EDA`: downsampled from **4 Hz -> 1 Hz**.
  - `TEMP`: downsampled from **4 Hz -> 1/30 Hz** (`Fraction(1, 30)`).
  - `ACC`: kept at **32 Hz** in WESAD (vs. **25 Hz** on primary watch).
- **Methodological Detail — Causal Signal Conditioning:** Carefully document the **exact** filters actually implemented (do *not* cite zero-phase `filtfilt` or a 1 Hz EDA cutoff from the early proposal):
  - **EDA:** Filtered using a **6th-order causal Butterworth low-pass filter at 0.4 Hz** (`lfilter`), standardized and decomposed into tonic/phasic components via NeuroKit2 (`nk.eda_phasic(nk.standardize(...))`).
  - **ACC:** Filtered using a **64-tap Hamming-window causal FIR low-pass filter at 0.4 Hz** (`firwin` + `lfilter`), parameterized by sampling frequency (`fs=32` in WESAD vs. `fs=25` in primary data).
  - **TEMP:** Explicitly note that **no low-pass filter is applied to TEMP**; only temporal synchronization (`1/30 Hz` downsampling on WESAD; bounded `np.interp` onto a `30,000 ms` grid on primary data) and linear slope/statistical features are computed.
- **Critical Engineering Note (`TEMP` `1/60` Hz vs. `1/30` Hz Fix):** Document the discovered `TARGET_RAW_FS['TEMP'] = Fraction(1/60)` bug in `stai_2class_fs_sync.ipynb` (Full-sensor post-sync), which generated **260 `TEMP_slope` NaNs** in subject `S10`, and how all final deployable sliced/minimum models (`Data/6th try/2class_F_S/Sliced_sensor_modals_TEMP_1_30/` and `TEMP_1_30` bundles) corrected this to **`Fraction(1, 30)` Hz**, yielding **0 `TEMP_slope` NaNs**.

### 4.2.3 Multi-Scale Windowing & Exact Feature Inventories
#### What to Write
- **Two-Level Window Architecture:**
  - **Main feature window:** **60 seconds** (`6s` stride = **90% overlap** in primary pipeline; `30s` stride = **50% overlap** in sensitivity analysis). Clarify that the **0.25s** stride mentioned in early designs actually lives here as the **nested 5-second ACC sub-window stride**, producing **221 ACC sub-windows per 60s window**.
- **Feature Selection Across Model Variants:** State exact feature counts stored in final `.joblib` `features` lists (noting that `watch_windowing.py` generates **62** columns for full sliced wrist data including metadata column `ACC_subwindow_count`, which notebooks `4a–4e` exclude to match each trained bundle's exact `MODEL_FEATURES`):
  - **Full-Sensor Benchmark:** **154 features** (`EDA`, `TEMP`, `ACC`, `ECG`).
  - **Wrist-Sliced (Variants A & B):** **61 features** (**41 ACC**, **14 EDA**, **6 TEMP**).
  - **Pair C (`EDA + TEMP`):** **20 features**.
  - **Pair D (`ACC + TEMP`):** **47 features**.
  - **Pair E (`ACC + EDA`):** **55 features**.

### Suggested Tables & Figures
- **Table 4.2:** Signal Conditioning & Resampling Parameters Across Modalities (`EDA`, `ACC`, `TEMP`, plus `ECG` in Full WESAD Benchmark).
- **Table 4.3:** Exact Window & Sub-Window Counts and Feature Dimensionality Across WESAD Experimental Variants (154, 61, 20, 47, 55 features).

---

## 4.3 Stage 1: Model Suite, Validation Schemes, and Modality Slicing

### 4.3.1 Classifier Suite & Inference Bundles
#### What to Write
- **Evaluated WESAD Training Configurations (6 Classifier Families / 8 Configs):**
  - Linear Discriminant Analysis (`LDA`)
  - Random Forest shallow (`RF`, `max_depth=4`) and deep (`RF`, `max_depth=25`)
  - Support Vector Machine Linear (`SVM Linear`, `C=1.0` and `C=0.9`)
  - Support Vector Machine Radial Basis Function (`SVM RBF`)
  - Extreme Gradient Boosting (`XGBoost`, `n_estimators=100`)
  - K-Nearest Neighbors (`KNN`, `k=5`)
- **Saved Primary Inference Bundles (6 Models per Variant A–E):** Explain that offline primary evaluation loads **6 saved Scheme A `.joblib` dictionaries** per variant (`KNN`, `LDA`, `RF max_depth=25`, `SVM RBF`, `SVM Linear C=1.0`, `XGBoost`), each encapsulating `{'model', 'scaler', 'features'}` — applied directly offline in Python (`5a_model_prediction.ipynb`) rather than on-watch `.tfl` inference.

### 4.3.2 Validation Protocols: Scheme A vs. Scheme B (Leakage Control)
#### What to Write
- Contrast the two validation schemes explicitly:
  - **Scheme A (80/20 Naive Random Split):** Randomly shuffles overlapping 60s windows across all 15 subjects into 80% train / 20% test. Because adjacent 6s-hop windows share 54s (90% overlap) and the same subject appears in both splits, Scheme A leaks temporal identity and individual physiological baselines.
  - **Scheme B (15-Fold Leave-One-Subject-Out / LOSO CV):** Holds out 1 complete participant per fold across all 15 subjects, fitting `StandardScaler` **strictly inside each training fold** before transforming the held-out test subject. Represents realistic cross-subject generalization.
- **Transparency on Primary Inference Weights:** Explicitly note as a methodological limitation/design condition that the `.joblib` bundles applied to primary data were exported from **Scheme A** fits (and trained using WESAD `StandardScaler` statistics without primary-domain recalibration), which Chapter 5 revisits when interpreting primary transfer performance.

### 4.3.3 Modality Contribution Analysis & Sensor-Reduction Design
#### What to Write
- Describe how `analyze_sensor_modality_weight.ipynb` quantifies each modality's decision weight in the 154-feature 6th-try models vs. 5th-try models, motivating both **hardware-aligned slicing** (Full -> Wrist-Sliced 61 features) and **pairwise ablation (`C: EDA+TEMP`, `D: ACC+TEMP`, `E: ACC+EDA`)** to isolate whether `EDA` drives generalization and whether wearable `ACC` helps or hurts in seated field conditions.

### Suggested Tables & Figures
- **Table 4.4:** Summary of Classifier Hyperparameters, Role in WESAD Evaluation (8 Configs) vs. Primary Inference (6 Saved `.joblib` Bundles).
- **Figure 4.2:** Schematic Contrast of Scheme A (Window-Level Random Split Leakage) vs. Scheme B (In-Fold Scaled 15-Fold LOSO CV).

---

## 4.4 Stage 2: Primary Data Acquisition System, Stressor Protocol & Ethics/Screening

### 4.4.1 Wear OS Application Architecture & Samsung Health Sensor SDK Constraints
#### What to Write
- **Software Stack:** Detail the custom Android/Wear OS logger (`Deployment/test1/`) built on **`samsung-health-sensor-api-1.4.1.aar`** (`minSdk=30`, `targetSdk=36`), structured across `MainActivity.kt`, `MainViewModel.kt`, `TrackingManager.kt`, and `CsvLogger.kt`.
- **Hardware & SDK Blockers (`2026-10-29 Research Note.md`):** Explain precisely why the proposal's planned Galaxy Watch ECG and continuous PPG could not be used: `ECG_ON_DEMAND` and `PPG_GREEN` failed at runtime with **`PERMISSION_ERROR`** after tracker creation / listener attachment, forcing `TrackingManager.kt` flags **`ENABLE_ECG_ON_DEMAND = false`** and **`ENABLE_PPG_CONTINUOUS = false`**.
- **Active Watch Sensors & Hardware Time-Division Multiplexing (TDM):**
  - **Active signals logged to CSV:** Wrist **ACC** (~25 Hz), wrist **EDA** (~1 Hz active windows), wrist **TEMP** (~1/60s raw updates), plus **SpO2 / BIA** one-shots during Baseline and Recovery phases.
  - **TDM Cycling Artifact:** During Phase 2 (Condition), the watch hardware alternates **EDA <-> PPG in ~13s TDM cycles** (after $\le 5\text{s}$ warmup), introducing periodic multi-second EDA gaps (> 2.5s) requiring reconstruction.

### 4.4.2 Experimental Protocol, PEBL Stressor Tasks & Indonesian STAI-Y1 Ground Truth
#### What to Write
- **Three-Phase Session Structure:**
  1. **Phase 1 — Baseline:** Resting state (+ SpO2/BIA one-shot checks); followed by Pre-STAI questionnaire.
  2. **Phase 2 — Stressor Condition (PEBL Battery):** Two standardized computer-based Stroop tasks designed to induce cognitive/affective stress while seated:
     - **PEBL Victoria Stroop (`vstroop`):** **24 trials × 3 parts**.
     - **PEBL Color Stroop Keyboard (`colstroop`):** **56 × 3 = 168 trials**.
     - Watch runs EDA <-> PPG ~13s TDM cycling during this phase.
  3. **Phase 3 — Post-Condition Recovery:** Post-task rest (+ SpO2/BIA one-shots), followed by Post-STAI questionnaire.
- **Psychometric Ground Truth (Dual Scoring):**
  - Instrument: **Indonesian 20-item State-Trait Anxiety Inventory Form Y-1 (STAI-Y1)** administered pre- and post-condition.
  - Scored separately on two scales to avoid single-instrument bias:
    - **STAI-6** (`q7, q5, q8, q17, q19, q22` short form)
    - **STAI-20** (full 20-item state scale)
  - **Window Target Assignment Rule:** Phase 1 windows are assigned **Class 0 (`pre`)**; Phases 2 and 3 windows are assigned binary **`delta > 0` (`post vs pre`)** computed separately for STAI-6 and STAI-20 (meaning $\Delta = 0$ maps to Class 0, e.g., `adwa` on STAI-6).

### 4.4.3 Participant Recruitment, Screening & Exclusion Criteria
#### What to Write
- **Collected Sample:** **14 participants** (`FP_c360cbc2`, `adwa`, `adwama`, `ajiw`, `apadmai`, `astrid`, `denindra2`, `dionisiuspa`, `harun`, `herdy`, `lisbet`, `peteraw`, `rakhar`, `risangd`).
- **Pre-Study Survey (`pre-qy-study`):** Document collected screening variables — **age (18–22)**, **`q9` (sex code `1` or `2`)**, **`q1` (colorblindness screen)**, **`q2` (arrhythmia history)**, **`q3` (caffeine/nicotine intake within 3 hours)**.
- **Quality Exclusion Rule:** Define `invalid_eda_signal` participant exclusion (`dionisiuspa`, `risangd`), yielding **12 valid participants** for evaluation.

### Suggested Tables & Figures
- **Figure 4.3:** Three-Phase Primary Experimental Protocol Timeline Showing PEBL Stroop Tasks, Pre/Post STAI-Y1 Administration, One-Shot Sensors, and Wear OS EDA/PPG TDM Cycling.
- **Figure 4.4:** Wear OS Logger Architecture Diagram (`MainActivity` -> `MainViewModel` -> `TrackingManager` -> `CsvLogger`) Highlighting Disabled `ECG_ON_DEMAND` / `PPG_CONTINUOUS` Trackers.

---

## 4.5 Stage 2: Primary Signal Processing, TDM Reconstruction & Evaluation Pipeline

### 4.5.1 Ingestion, Resampling (`1_fs_sync.ipynb`) & Reconstruction Benchmark (`2_0_reconstruct_methods.ipynb`)
#### What to Write
- Walk step-by-step through notebooks `0_primary_data_preview.ipynb` -> `1_fs_sync.ipynb` -> `2_0_reconstruct_methods.ipynb`.
- **Justification of EDA Gap Reconstruction (`2_0_reconstruct_methods.ipynb`):** Describe the masked cross-validation benchmark built directly from **14 participants**, using **525 TDM gaps > 2.5s** and **3,514 masked 6s CV samples** to compare five candidate interpolators: **`ffill`**, **`linear`**, **`pchip`**, **`akima`**, and **`cubic`**. Explain that overshoot/negativity robustness alongside MAE/RMSE determined why **PCHIP** was selected for final EDA gap filling.
- **TEMP Synchronization:** Bounded `np.interp` onto a uniform **`30,000 ms` (1/30 Hz) grid** with no low-pass filtering.
- **ACC Conditioning Paths:** Compare **`2a_reconstruct_n_filter_acc_filt.ipynb`** (64-tap Hamming causal FIR at 0.4 Hz on raw 25 Hz stream) vs. **`2b_reconstruct_n_filter_acc_pchip.ipynb`** (PCHIP gap reconstruction on ACC followed by 64-tap FIR filtering).

### 4.5.2 Definition of Experimental Primary Variants (A–E)
#### What to Write
- Define the exact 5-variant matrix tested on primary data (`A`, `B`, `C`, `D`, `E`):
  - **Variant A (`TEMP_1_30`, 61 features):** WESAD Wrist-Sliced model; primary ACC filtered directly (`2a`), EDA PCHIP, TEMP `1/30 Hz`.
  - **Variant B (`ACC_PCHIP_TEMP_1_30`, 61 features):** Identical WESAD Wrist-Sliced model; primary ACC additionally interpolated via PCHIP before FIR (`2b`).
  - **Variant C (`C_EDA_TEMP_1_30`, 20 features):** Minimum-sensor `EDA + TEMP` model (excludes `ACC`).
  - **Variant D (`D_ACC_TEMP_1_30`, 47 features):** Minimum-sensor `ACC + TEMP` model (excludes `EDA`; uses ACC PCHIP pipeline).
  - **Variant E (`E_ACC_EDA_1_30`, 55 features):** Minimum-sensor `ACC + EDA` model (excludes `TEMP`).

### 4.5.3 Phase-Contained Windowing, Eligibility vs. `model_ready` & Standardization
#### What to Write
- **Phase-Contained Windowing (`3a_windowing.ipynb`, `3c_eda_temp_windowing.ipynb`):** Explain strict phase boundary enforcement — candidate 60s windows crossing between Baseline/Condition/Recovery or falling outside active phases are dropped (e.g., at 6s hop: 280 cross-boundary + 33 out-of-phase dropped from 3,033 candidates).
- **Critical Evaluation Rule — Eligible Scored Windows vs. `model_ready`:** Clearly distinguish **eligible scored windows** (all non-`invalid_eda_signal` phase-contained windows: **2,346** at 6s hop; **466** at 30s hop) from windows satisfying strict completeness (`model_ready`). State explicitly that per study design, **models are evaluated across ALL eligible scored windows regardless of `model_ready`**, rather than cherry-picking ready-only subsets, while `model_ready` counts are audited to measure wearable data completeness.
- **Standardization (`4a–4e`):** Notebooks select each trained bundle's exact `MODEL_FEATURES` subset (e.g., dropping `ACC_subwindow_count`) and apply the bundled WESAD `StandardScaler`.

### 4.5.4 Multi-Granularity Evaluation Metrics & Sensitivity Analyses (`5a`, `6a/6c`, `7`)
#### What to Write
- **Prediction & Evaluation (`5a`, `6a`, `6c`):**
  - Evaluated against **both** **STAI-6** and **STAI-20** ground truth.
  - Reported at multiple granularities: **Window-level** (2,346 windows @ 6s; 466 windows @ 30s), **Scheme-B-style Macro-Subject**, and **Participant-Phase Majority Vote** (**36 participant-phase units** = 12 subjects × 3 phases).
  - **Primary Metrics:** **Accuracy**, **Balanced Accuracy**, and **Macro F1** — emphasize why Balanced Accuracy (0.5000 = chance/collapse) and Macro F1 are mandatory to expose single-class collapse (constant Class 0 or Class 1 predictions).
- **Follow-Up Sensitivity Designs (`7_conclusions_n_findings*.ipynb`):**
  1. **Window Overlap Sensitivity (30s hop / 50% overlap):** Re-runs both WESAD model training (`TEMP_1_30_WINDOW_SHIFT_50`) and primary processing (466 windows) at 50% overlap — note explicitly that **different trained WESAD models and different primary window counts** differentiate the 30s pipeline from the 6s pipeline.
  2. **Post-Hoc Responder Subgroup (`stai_increase_only`):** Filters to subjects exhibiting positive post-task anxiety change (STAI-6: **8 subjects**, 1,566w @ 6s / 311w @ 30s / 24 units; STAI-20: **7 subjects**, 1,385w @ 6s / 275w @ 30s / 21 units) to test whether physiological discrimination holds when stress induction succeeds — paired with a strict methodological warning on outcome-selection bias and Phase-1 = Class 0 vs. Phases-2/3 = Class 1 coupling.

### Suggested Tables & Figures
- **Table 4.5:** Specification Matrix of Primary Pipeline Variants A–E (`Pipeline Path`, `Modalities Included`, `ACC Interpolation`, `TEMP Grid`, `Feature Count`).
- **Figure 4.5:** Primary Window Attrition & Eligibility Filtering Funnel (Candidate Windows -> Phase-Contained -> Minus `invalid_eda_signal` -> Scored Windows vs. `model_ready`).

---

# CHAPTER 5: RESULTS AND DISCUSSION
*(Indonesian equivalent: **BAB 5 HASIL DAN PEMBAHASAN**)*

---

## 5.1 Stage 1 Results: WESAD Modeling, Leakage Audit & Sensor Slicing

### 5.1.1 Scheme A vs. Scheme B Leakage Audit (Full-Sensor & 3-Class Benchmarks)
#### What to Write
- Present exact **Full-Sensor (`Models/6th try/2class/Full_sensor_modals/`, 154 features, 4,095 windows)** results contrasting **Scheme A** vs. **Scheme B (15-fold LOSO)**:
  - **Scheme A (Leaky Random Split):** `RF` = **1.0000**, `XGB` = **1.0000**, `SVM RBF` = **0.9988**, `KNN` = **0.9927**, `SVM Lin` = **0.9585**, `LDA` = **0.9231**.
  - **Scheme B (15-Fold LOSO Pooled — Acc / Bal Acc / Macro F1):**
    - `XGBoost`: **0.7414 / 0.7424 / 0.7394**
    - `RF (max_depth=4)`: **0.7346 / 0.7400 / 0.7338**
    - `RF (max_depth=25)`: **0.7319 / 0.7336 / 0.7301**
    - `SVM RBF`: **0.7204 / 0.7159 / 0.7158**
    - `KNN`: **0.6764 / 0.6853 / 0.6763**
    - `SVM Lin (C=0.9)`: **0.6501 / 0.6472 / 0.6462**
    - `SVM Lin (C=1.0)`: **0.6496 / 0.6464 / 0.6455**
    - `LDA`: **0.6266 / 0.6270 / 0.6244**
  - *(Precision Footnote on `2class_F_S/Full_sensor_modals` `per_subject_loso_results.json`)*: Briefly distinguish the post-fs-sync full-sensor run (weighted accuracies ~`XGB` **0.7597**, `RF4` **0.7458**, `RF25` **0.7377**, `SVM RBF` **0.7253**, `KNN` **0.7131**, `LDA` **0.6498**) which ran at `TEMP = 1/60 Hz` with 260 `TEMP_slope` NaNs in `S10`, so the clean baseline reference above remains the cleaner benchmark.
- **Discussion Point:** Quantify the large gap (~26–31 percentage points across classifiers) between Scheme A (92.31%–100.00%) and Scheme B (62.66%–74.14%), demonstrating why naive random splits over overlapping 60s windows overestimate cross-subject deployability.
- **3-Class WESAD Result (`Models/6th try/3class/`, 154 features, 4,095 windows):** Contrast Scheme A (**0.9402–1.0000**) against Scheme B LOSO Pooled (`SVM RBF` **0.5724 / 0.5030 / 0.4980**, `SVM Lin C=1.0` **0.5639 / 0.5101 / 0.5024**, `XGB` **0.5558 / 0.4931 / 0.4942**, `LDA` **0.5556 / 0.5128 / 0.5130**, `RF d=4` **0.5429 / 0.4684 / 0.4630**), showing Balanced Accuracy hovers near random 3-class chance (~0.47–0.51) and justifying binary cross-domain evaluation.

### 5.1.2 Modality Decision Contribution (`analyze_sensor_modality_weight.ipynb`)
#### What to Write
- Report the 154-feature 6th-try modality contribution shares across classifiers:
  - **XGBoost:** `EDA` **74.66%**, `ACC` **17.38%**, `ECG` **6.15%**, `TEMP` **1.50%**
  - **RF:** `EDA` **62.33%**, `ACC` **20.85%**, `ECG` **7.25%**, `TEMP` **5.06%**
  - **SVM RBF:** `EDA` **39.13%**, `ACC` **28.10%**, `ECG` **11.63%**, `TEMP` **8.47%**
  - **LDA:** `EDA` **38.97%** | **SVM Linear:** `EDA` **38.96%**
  - **KNN (Outlier):** `ACC` **62.33%**, `EDA` **28.25%**
- **Discussion Point:** Show that **`EDA`** dominates learned tree and margin boundaries, while **`KNN`** is heavily pulled by **`ACC`** features in Euclidean feature-space distance.

### 5.1.3 WESAD Sensor-Sliced & Pairwise Ablation (`TEMP_1_30`, 6s vs. 30s Hop)
#### What to Write
- Present exact **Scheme B (15-Fold LOSO Pooled)** metrics for the final **`TEMP_1_30`** (6s hop, 4,095w) and **`TEMP_1_30_WINDOW_SHIFT_50`** (30s hop, 826w) runs:
  - **6s Hop (4,095 windows) — Acc / Bal Acc / Macro F1:**
    - **Wrist-Sliced (A/B, 61f):** Scheme A reaches `RF/XGB` **1.0000**, `KNN` **0.9731**, `SVM RBF` **0.9512**, `LDA` **0.8266**, `SVM Lin` **0.8254**. Scheme B drops to: `RF(d=4)` **0.6896 / 0.6876 / 0.6862**, `LDA` **0.6838 / 0.6870 / 0.6825**, `RF(d=25)` **0.6811 / 0.6773 / 0.6767**, `XGB` **0.6525 / 0.6463 / 0.6464**, `SVM RBF` **0.6488 / 0.6408 / 0.6413**, `SVM Lin(C=1.0)` **0.6383 / 0.6366 / 0.6350**, `KNN` **0.6007 / 0.5913 / 0.5916**.
    - **Pair C (`EDA+TEMP`, 20f):** `LDA` **0.6955 / 0.7072 / 0.6955**, `SVM RBF` **0.6899 / 0.6920 / 0.6882**, `KNN` **0.6779 / 0.6734 / 0.6731**, `RF(d=4)` **0.6667 / 0.6667 / 0.6642** (pooled acc: `RF d=25` **0.6628**, `XGB` **0.6606**; `SVM Lin C=0.9/1.0`: **0.6869 / 0.6864** — verify exact metric columns in the WESAD evaluation JSON).
    - **Pair D (`ACC+TEMP`, 47f):** `RF(d=25)` **0.6266 / 0.6185 / 0.6189**; pooled acc: `XGB` **0.6134**, `RF(d=4)` **0.6027**, `LDA` **0.5910**, `SVM RBF` **0.5802**, `KNN` **0.5683**, `SVM Lin(C=1.0)` **0.5556**.
    - **Pair E (`ACC+EDA`, 55f):** `RF(d=4)` **0.7241 / 0.7250 / 0.7220**, `RF(d=25)` **0.7106 / 0.7084 / 0.7072**, `LDA` **0.7079 / 0.7136 / 0.7073**; pooled acc: `XGB` **0.6733**, `SVM RBF` **0.6686**, `SVM Lin(C=1.0)` **0.6527**, `KNN` **0.6396**.
  - **30s Hop / 50% Overlap (826 windows) — Scheme B Acc / Bal Acc:**
    - **Wrist-Sliced (61f):** `RF(d=4)` **0.7034 / 0.7071**, `RF(d=25)` **0.6961 / 0.6961**, `LDA` **0.6864 / 0.6899** (acc: `XGB` **0.6719**, `SVM RBF` **0.6598**, `SVM Lin` **0.6525**, `KNN` **0.6235**).
    - **Pair C (`EDA+TEMP`, 20f):** `RF(d=4)` **0.7107 / 0.7173**, `LDA` **0.7082 / 0.7218**, `SVM Lin` **0.6889 / 0.6985** (acc: `RF d=25` **0.6852**, `SVM RBF` **0.6598**, `KNN` **0.6598**, `XGB` **0.6525**).
    - **Pair D (`ACC+TEMP`, 47f):** `SVM RBF` **0.6525 / 0.6452** (acc: `RF d=25` **0.6332**, `RF d=4` **0.6138**, `LDA` **0.5835**, `SVM Lin` **0.5811**, `KNN` **0.5787**, `XGB` **0.5666**).
    - **Pair E (`ACC+EDA`, 55f):** `RF(d=25)` **0.7203 / 0.7207**, `LDA` **0.7034 / 0.7090** (pooled acc: `RF d=4` **0.7058**, `SVM RBF` **0.6961**, `XGB` **0.6550**, `KNN` **0.6356**; `SVM Lin C=0.9/1.0`: **0.6634 / 0.6598** — verify exact columns in the 50%-overlap JSON).
- **Discussion Point:** Note two key takeaways from WESAD: (1) Removing **`EDA`** (Pair D) causes the steepest performance drop; (2) **Within WESAD alone**, `ACC + EDA` (Pair E) achieves the strongest reduced-sensor LOSO accuracy (~72.4%) and slightly edges out `EDA + TEMP` (Pair C ~69.6% acc / 70.7% bal), setting up an essential contrast with the primary field study where `ACC` no longer helps.

### Suggested Tables & Figures
- **Table 5.1:** WESAD 2-Class Full-Sensor Scheme A vs. Scheme B (15-Fold LOSO) Performance Across All 8 Model Configurations (plus 3-Class Summary).
- **Figure 5.1:** Grouped Bar Chart of Modality Contribution Weights Across 6th-Try Classifiers (`analyze_sensor_modality_weight.ipynb`).
- **Table 5.2:** WESAD `TEMP_1_30` Scheme B LOSO Comparison Across Sliced (61f) and Pairwise C/D/E (20f/47f/55f) Models at 6s Hop and 30s Hop.

---

## 5.2 Stage 2 Results: Primary Cohort Profile, Reconstruction Benchmark & Data Audit

### 5.2.1 Participant Demographics, Pre-Survey Screening & STAI Response Distribution
#### What to Write
- **Cohort Demographics (`N=14` collected):** Ages 18–22 (`18`: 1, `19`: 1, `20`: 3, `21`: 5, `22`: 4); `q9` sex codes: 11 code `1`, 3 code `2`; `q1` colorblindness: 0/14 (`2` for all 14); `q2` arrhythmia history: 13 no (`2`), 1 yes (`1`, `apadmai`); `q3` recent caffeine/nicotine (3h): 13 no (`2`), 1 yes (`1`, `risangd`).
- **Psychometric Ground Truth Distribution:**
  - Across all **14 collected subjects:** **STAI-6** yields **5 Class 0 / 9 Class 1**; **STAI-20** yields **6 Class 0 / 8 Class 1**.
  - Across the **12 evaluated subjects** (excluding `dionisiuspa`, `risangd` for `invalid_eda_signal`): 11/12 subjects have identical binary labels under STAI-6 and STAI-20; only **`apadmai`** diverges (`STAI-6: +1 -> Class 1`, `STAI-20: -5 -> Class 0`), flipping **144 Phase-2/3 windows** between targets. Also note **`adwa`** has `STAI-6 delta = 0 -> Class 0`.
  - **Discussion Point:** Emphasize that **4/12 evaluated participants (STAI-6)** and **5/12 (STAI-20)** did *not* show increased STAI after PEBL Stroop (unlike WESAD TSST where 15/15 subjects showed $\Delta > 0$), reflecting milder computerized Stroop reactivity compared with social-evaluative stress.

### 5.2.2 TDM EDA Reconstruction Benchmark (`2_0_reconstruct_methods.ipynb`)
#### What to Write
- Present exact cross-validation error and physical plausibility metrics across **14 subjects, 525 TDM gaps > 2.5s, and 3,514 masked 6s samples**:
  - `linear`: **MAE 0.0038**, **RMSE 0.0070**, **0 overshoots**
  - `pchip`: **MAE 0.0039**, **RMSE 0.0073**, **0 overshoots**, **0 negative values**
  - `ffill`: **MAE 0.0054**, **RMSE 0.0111**, **0 overshoots**
  - `akima`: **MAE 0.0039**, **RMSE 0.0072**, **137 overshoots** (max **140.91 µS**), **50 negative values**
  - `cubic`: **MAE 0.0067**, **RMSE 0.0167**, **344 overshoots** (max **3,483.58 µS**), **32 negative values**
- **Discussion Point:** Even though `linear` has a marginally lower MAE (0.0038 vs 0.0039) and `akima` matches MAE, `cubic` and `akima` produce severe overshoots (up to **3,483.58 µS**) and negative conductance values that would corrupt causal LPF and NeuroKit2 tonic/phasic decomposition, whereas **`pchip`** guarantees shape-preserving monotonicity and non-negativity with zero overshoots.

### 5.2.3 Primary Window Filtering Funnel & `model_ready` Audit
#### What to Write
- Present the exact window attrition funnel at both overlaps:
  - **6s Hop (90% Overlap):** **3,033** candidate windows -> **2,720** phase-contained (dropped 280 cross-boundary + 33 out-of-phase) -> minus **374** `invalid_eda_signal` (`dionisiuspa` 182 + `risangd` 192) = **2,346 eligible scored windows** from **12 subjects** (**Phase 1: 502**, **Phase 2: 1,614**, **Phase 3: 230**; STAI-6: **1,097 C0 / 1,249 C1**; STAI-20: **1,241 C0 / 1,105 C1**).
  - **30s Hop (50% Overlap):** **613** candidate windows -> **540** phase-contained (dropped 56 cross-boundary + 17 out-of-phase) -> minus **74** `invalid_eda_signal` = **466 eligible scored windows** from **12 subjects** (**Phase 1: 97**, **Phase 2: 323**, **Phase 3: 46**).
- **`model_ready` Readiness Comparison (Without Cherry-Picking Evaluation):**
  - **6s Hop (of 2,346):** `A`: **48**, `B`: **2,110**, `C`: **2,110**, `D`: **118**, `E`: **54**.
  - **30s Hop (of 466):** `A`: **11**, `B`: **422**, `C`: **422**, `D`: **26**, `E`: **12**.
- **Discussion Point:** ACC PCHIP interpolation (**A -> B**) dramatically rescues engineering completeness (**48 -> 2,110** ready windows at 6s; **11 -> 422** at 30s), matching `EDA+TEMP` (**C**), whereas **A/D/E** suffer severe completeness deficits. Yet scoring all 2,346 / 466 eligible windows exposes how readiness alone does *not* rescue classification accuracy.

### Suggested Tables & Figures
- **Table 5.3:** Primary Participant Summary (`N=14` Demographics, Screening Items, STAI-6 / STAI-20 Deltas, Exclusion Status).
- **Table 5.4:** TDM Gap Reconstruction Benchmark (`ffill`, `linear`, `pchip`, `akima`, `cubic` Across 525 Gaps / 3,514 CV Samples).
- **Table 5.5:** Primary Window Attrition & `model_ready` Summary Across Variants A–E (6s vs. 30s Hop).

---

## 5.3 Stage 2 Results: Primary Cross-Domain Transfer Evaluation (A–E), Sensitivity & Subgroups

### 5.3.1 Primary A–E Evaluation at 6s Hop (2,346 Windows / 36 Units, 12 Subjects)
#### What to Write
- Present side-by-side **Window-level** and **Participant-Phase Majority Vote (36 units)** metrics across Variants **A–E** for **STAI-6** and **STAI-20**, calling out single-class collapse explicitly:
  - **Variant A (`TEMP_1_30`, 48 ready):**
    - Window STAI-6 best Acc **0.5324** (`KNN`/`LDA`/`SVM Lin` constant Class 1 -> **Bal Acc 0.5000**); STAI-20 best Acc **0.5290** (`SVM RBF` constant Class 0 -> **Bal Acc 0.5000**), best Bal Acc **0.5305** (`RF`, Acc 0.5188).
    - Majority Vote: STAI-6 best Bal Acc **0.5000** (`SVM RBF` Acc 0.5556); STAI-20 `RF` Bal Acc **0.5422** (Acc 0.4722).
  - **Variant B (`ACC_PCHIP_TEMP_1_30`, 2,110 ready):**
    - Window STAI-6 best Acc **0.5324** (`KNN`/`LDA`/`SVM Lin`, **Bal Acc 0.5000**); `RF` Acc 0.4714 / Bal 0.4581. STAI-20 `SVM RBF` Acc **0.5290** (**Bal 0.5000**); `RF` Acc 0.5175 / **Bal 0.5294**.
    - Majority Vote: identical to A (**0.5422** `RF` Bal Acc on STAI-20). *Key finding:* Fixing ACC readiness (48 -> 2,110) fails to rescue transfer performance.
  - **Variant C (`C_EDA_TEMP_1_30`, 2,110 ready — Clear Top Performer):**
    - **LDA** Window: **STAI-6** **0.6027 Acc / 0.6052 Bal Acc / 0.6027 Macro F1**; **STAI-20** **0.5652 Acc / 0.5636 Bal Acc / 0.5636 Macro F1**.
    - **LDA** Majority Vote (36 units): **STAI-6** **0.7222 Acc / 0.7312 Bal Acc / 0.7222 Macro F1**; **STAI-20** **0.6667 Acc / 0.6883 Bal Acc / 0.6656 Macro F1**.
  - **Variant D (`D_ACC_TEMP_1_30`, 118 ready):**
    - Window STAI-6 `KNN` **0.5324 Acc** (**Bal 0.5000**), `XGB` best **Bal 0.5035**; STAI-20 `XGB` **0.5311 Acc / 0.5055 Bal**.
    - Majority Vote: **Bal Acc = 0.5000** across all models on both targets (complete non-discrimination).
  - **Variant E (`E_ACC_EDA_1_30`, 54 ready):**
    - Window STAI-6 `RF` **0.5439 Acc / 0.5207 Bal**; STAI-20 `XGB` **0.5452 Acc / 0.5373 Bal**.
    - Majority Vote: STAI-6 `RF` **0.4722 Acc / 0.5250 Bal**; STAI-20 `XGB` 0.5278 Acc / 0.4708 Bal (`RF` **Bal 0.5227**).

### 5.3.2 50%-Overlap Sensitivity Analysis (`30s` Hop, 466 Windows / 36 Units, 12 Subjects)
#### What to Write
- Present exact A–E results at 30s hop and analyze classifier shifts carefully:
  - **Variants A & B (11 / 422 ready):** Window `RF` Bal Acc remains near chance (**0.5199–0.5272**); Majority Vote `RF` reaches **0.5278 Acc / 0.5750 Bal** (A/B STAI-6) and **0.4722 Acc / 0.5682 Bal** (A/B STAI-20).
  - **Variant D (26 ready):** Window and Majority Vote best **Bal Acc = 0.5000** (`KNN`/`SVM RBF` constant predictions).
  - **Variant E (12 ready):** Window STAI-6 `XGB` **0.5708 Acc / 0.5490 Bal**; STAI-20 `RF` 0.5086 Acc / 0.5262 Bal. Majority Vote `RF` STAI-6 **0.5556 / 0.6000**; STAI-20 **0.5000 / 0.5909**.
  - **Variant C (`EDA+TEMP`, 422 ready):**
    - **XGBoost** rises as the strongest model in 30s-hop primary transfer: Window STAI-6 **0.6330 Acc / 0.6281 Bal Acc / 0.6282 Macro F1**; STAI-20 **0.6009 Acc / 0.6051 Bal Acc / 0.5998 Macro F1**.
    - **XGBoost** Majority Vote (36 units): **STAI-6 0.7222 Acc / 0.7375 Bal Acc**; **STAI-20 0.6667 Acc / 0.7013 Bal Acc**.
    - Contrast **`LDA`** behavior: in 30s-hop primary data, `LDA` drops to **0.5644 Acc / 0.5383 Bal** (STAI-6) and **0.5193 Acc / 0.5380 Bal** (STAI-20).
- **Discussion Point (Methodological Caution):** Do *not* attribute the LDA -> XGBoost swap solely to window overlap spacing, because the 30s-hop pipeline uses **retrained 30s-hop WESAD `.joblib` models (826 training windows)** alongside changed primary boundary/phase window weighting (466 test windows).

### 5.3.3 Responder Subgroup Analysis (`stai_increase_only`) & Analytical Caveats
#### What to Write
- **Subgroup Definition & Sample Size:** Retains only participants with positive STAI delta — **STAI-6: `N=8` subjects** (**1,566w @ 6s**, **311w @ 30s**, **24 participant-phase units**; excludes `adwa, ajiw, astrid, lisbet` plus excluded `dionisiuspa`); **STAI-20: `N=7` subjects** (**1,385w @ 6s**, **275w @ 30s**, **21 units**; additionally excludes `apadmai`). Class 1 prevalence is **79.8% (6s)** and **80.4% (30s)**.
- **Prevalence Illusion vs. True Discrimination:**
  - In **A, B, D, E**, best raw window accuracy (**0.7976–0.8039**) comes purely from constant Class 1 `KNN` matching sample prevalence (**Bal Acc = 0.5000**); actual non-collapsed Bal Acc is weak (`A/B/D` ~**0.52–0.59**, `E` ~**0.59–0.63**).
  - **Variant C (`EDA+TEMP`)** shows substantial genuine separation when anxiety was actually induced:
    - **6s Hop (`LDA`):** Window best Bal Acc **0.7030** (Acc 0.6220) on STAI-6 and **0.6804** (Acc 0.5942) on STAI-20 (highest raw Acc `SVM RBF` 0.7503 / `SVM Lin` 0.7480). Majority Vote **0.8333 Acc / 0.8438 Bal** (STAI-6) and **0.8095 Acc / 0.8214 Bal** (STAI-20).
    - **30s Hop (`XGBoost`):** Window best Bal Acc **0.7578** (Acc 0.7203) on STAI-6 and **0.7420** (Acc 0.7091) on STAI-20 (highest raw Acc `LDA` 0.7749 / 0.7745). Majority Vote **0.8750 Acc / 0.8750 Bal** (STAI-6) and **0.8571 Acc / 0.8571 Bal** (STAI-20).
- **Mandatory Statistical Caveats:** State clearly that (1) outcome-based post-hoc filtering prevents generalization to unscreened populations, and (2) within `stai_increase_only`, **Phase 1 is exclusively Class 0** while **Phases 2 & 3 are exclusively Class 1**, meaning per-phase Balanced Accuracy collapses to single-class recall — only **All-phase metrics** evaluate two-class discrimination.

### Suggested Tables & Figures
- **Table 5.6:** Full Primary Transfer Evaluation Summary (Variants A–E × STAI-6 & STAI-20 × Window vs. 36-Unit Majority Vote, 6s Hop & 30s Hop).
- **Figure 5.2:** Primary Variant Comparison Bar Chart (Balanced Accuracy & Macro F1 Across A–E Highlighting Constant-Class Collapse vs. Pair C Majority Vote).
- **Table 5.7:** Responder Subgroup (`stai_increase_only`) Performance Summary Across A–E (Contrasting Constant Class-1 Prevalence Illusion vs. Pair C Balanced Accuracy).

---

## 5.4 Synthesis, Critical Discussion, Limitations & Future Recommendations

### 5.4.1 Why Pair C (`EDA + TEMP`) Beats ACC-Inclusive Variants in Field Transfer (Despite WESAD Results)
#### What to Write
- **Contrast Stage 1 vs. Stage 2 Behavior:** In WESAD Stage 1 (`TEMP_1_30` LOSO), `ACC + EDA` (Pair E: **0.7241 / 0.7250**) outperformed `EDA + TEMP` (Pair C: **0.6955 / 0.7072**). Yet in Stage 2 Primary field data, **Pair C cleanly dominated A, B, D, and E**, while restoring ACC readiness via PCHIP (**A -> B: 48 -> 2,110 ready windows**) failed to elevate Balanced Accuracy.
- **Careful Scientific Framing (Avoid Overclaiming Causation):** Explicitly note that because A/B, C, D, and E use **separately trained WESAD models** rather than a single intervened feature vector, the data **do not prove a purely causal degradation from ACC alone**; rather, they establish a consistent cross-domain discrepancy supported by strong **hardware and protocol hypotheses**:
  1. **Cross-device & sampling domain shift:** WESAD recorded wrist ACC at **32 Hz** during expressive speech/movement protocols (TSST), whereas primary data recorded Wear OS ACC (Samsung Health Sensor SDK) at **25 Hz** during seated PEBL Stroop tasks.
  2. **Posture/Task Signature Mismatch:** ACC models trained on WESAD may encode movement/postural patterns specific to WESAD's TSST script that fail to generalize to quiet seated computer tasks — whereas **autonomic electrodermal + thermal signals (Pair C: `EDA + TEMP`)** retain more transferable physiological correlates of anxiety change.

### 5.4.2 Methodological Insights on Evaluation Rigor, Psychometrics & Window Aggregation
#### What to Write
- **Why Window-Level Raw Accuracy Misleads:** Illustrate via constant-class KNN/SVM collapse (`Acc = 0.5324` in full primary; `Acc = 0.7976–0.8039` in responder subgroup; `Bal Acc = 0.5000` in both) why Balanced Accuracy and Macro F1 are essential in physiological ML.
- **Power of Phase-Level Majority Voting:** Show how aggregating noisy 60s predictions into 36 participant-phase units raised Pair C Balanced Accuracy from **0.6052 -> 0.7312** (6s LDA, STAI-6) and **0.6281 -> 0.7375** (30s XGB, STAI-6), proving temporally pooled session inference smooths short-window transient noise.
- **Hardware/SDK Translation Reality:** Highlight how Samsung Health Sensor SDK runtime permissions (`PERMISSION_ERROR` on ECG/PPG) and TDM 13s cycling shape real-world feasibility more decisively than offline benchmark accuracy on chest ECG.

### 5.4.3 Study Limitations & Directions for Future Work
#### What to Write
- **Key Verified Limitations:**
  1. **Small Sample & Non-Responder Rate:** Only 14 collected / 12 valid subjects (`dionisiuspa`, `risangd` excluded for `invalid_eda_signal`), and computerized PEBL Stroop induced positive STAI shifts in only 8/12 (STAI-6) and 7/12 (STAI-20) evaluated participants.
  2. **Missing Cardiovascular Modalities & TDM Duty-Cycling:** Runtime `PERMISSION_ERROR` blocked ECG/PPG, while EDA <-> PPG TDM switching created multi-second EDA gaps requiring PCHIP reconstruction.
  3. **Slow Thermal Dynamics (`TEMP` at `1/30 Hz`):** `TEMP` had no LPF and sparse `1/30 Hz` (`30,000 ms` grid) updates within 60s windows, leaving `EDA` to carry most of the short-window discriminative signal inside Pair C.
  4. **Scheme A Model Calibration & Unmatched Scaler Statistics:** Primary inference used Scheme A `.joblib` bundles scaled with WESAD population statistics rather than Scheme B LOSO ensembles or per-participant baseline calibration (e.g., Phase-1 z-scoring).
  5. **Post-Hoc Responder Subgroup Generalizability:** High accuracies in `stai_increase_only` (`0.84–0.88` Bal Acc) reflect responders only and cannot claim screening accuracy across non-responders.
- **Concrete Future Work:**
  - Replace TDM cycling with dedicated single-modality continuous EDA capture once watch SDK access allows, and investigate elevated-permission / clinical SDK tracks for wrist PPG/IBI.
  - Evaluate **within-subject baseline normalization** (normalizing Phases 2 & 3 relative to each user's Phase 1 resting state) and deploy **Scheme B / LOSO-calibrated ensembles** instead of Scheme A fits.
  - Pair smartwatch sensing with stronger ecological or social-evaluative stress protocols (beyond mild Stroop tasks) and larger heterogeneous cohorts.

---

## Writing Checklist Before Submitting Your Word Draft
- [ ] Every sensor parameter in Chapter 4 matches the realized 6th-try code (`EDA` 0.4 Hz 6th-order causal Butterworth `lfilter` + NeuroKit2 `nk.eda_phasic`; `ACC` 0.4 Hz 64-tap Hamming causal FIR `lfilter`; `TEMP` linear/interpolated at `1/30 Hz` with **no LPF**; `221` 5s ACC sub-windows @ `0.25s` stride inside `60s` main windows @ `6s` / `30s` hops).
- [ ] Proposal divergences (`ECG/PPG PERMISSION_ERROR`, filter cutoffs, window shifts, Scheme A `.joblib` inference bundles instead of `.tfl`) are reconciled clearly between Chapter 3 and Chapter 4.
- [ ] All primary results emphasize **Balanced Accuracy** and **Macro F1** alongside Accuracy, explicitly flagging constant-prediction (`Bal Acc = 0.5000`) collapses.
- [ ] Any figure/table generated from `7_conclusions_n_findings*.ipynb` distinguishes **STAI-6** (`N=12` / responder `N=8`) vs. **STAI-20** (`N=12` / responder `N=7`), and separates **All 2,346 / 466 Eligible Windows** from `model_ready` counts (`A: 48`, `B/C: 2,110`, `D: 118`, `E: 54` @ 6s).
