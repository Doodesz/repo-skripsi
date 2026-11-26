---
tags:
  - skripsi/research-log
  - experimental-protocol
  - stroop-test
  - scwt
  - pebl
  - victoria-stroop
  - cognitive-stressor
  - data-gathering
  - wearable-sensing
date: 2026-11-23
aliases:
  - 2026-11-23 Research Note
  - SCWT Experimental Protocol & PEBL Computerized Framework Analysis
  - Stroop Paradigm & Victoria Variant for Physiological Data Gathering
---

# Research Note — SCWT Experimental Protocol Analysis: From Stroop (1935) to PEBL Computerized Battery & Victoria Stroop Variant

**Date:** 2026-11-23  
**Workspace:** [`_Obsidian Notes/Research Notes/`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/_Obsidian%20Notes/Research%20Notes/)  
**Primary References & Literature:**
- Original Stroop Paper: Stroop, J. R. (1935). *"Studies of interference in serial verbal reactions."* *Journal of Experimental Psychology*, 18(6), 643–662. ([PDF Archive](https://psych.hanover.edu/classes/Cognition/Archive/2009/Papers/stroop%201933.pdf))
- PEBL Overview: Mueller, S. T., & Piper, B. J. (2014). *"The Psychology Experiment Building Language (PEBL) and PEBL Test Battery."* *Journal of Neuroscience Methods* / *Frontiers in Human Neuroscience*, ([PMC3897935](https://pmc.ncbi.nlm.nih.gov/articles/PMC3897935/?hl=id-ID#S10))
- PEBL Stroop Test: [PEBL Hub — Stroop Color](https://peblhub.online/public/tests/view.php?test_id=stroop-color) | [IRB Summary](https://peblhub.online/public/tests/irb_summary.php?test_id=stroop-color)
- Victoria Stroop Test (VST): [PEBL Hub — Victoria Stroop](https://peblhub.online/public/tests/view.php?test_id=stroop-vic)
**Connected Vault Artifacts & Specifications:**
- Wear OS 3-Phase Acquisition Protocol: [[2026-11-19 Research Note]]
- Pipeline STAI & Experimental Ground Truth: [[Pipeline STAI User (v2_stai)]]
- Physiological Feature Catalog: [[Katalog Fitur Fisiologis]]
- Multimodal Wrangling & Temporal Alignment: [[Wrangling & Sinkronisasi Multimodal]]

---

## 1. Executive Summary

In preparation for empirical primary data collection for the undergraduate thesis (*skripsi*)—specifically inducing cognitive stress to evaluate autonomous anxiety detection via wearable sensors (Samsung Galaxy Watch 9 BioActive TDM pipeline)—this research note reviews the methodological foundation of the **Stroop Color and Word Test (SCWT)**. 

A critical review of J. Ridley Stroop's landmark 1935 paper reveals that the original experiment was conducted entirely with analog cards, manual stopwatch timing, and serial verbal recitation. Crucially, the 1935 paper omits standard modern laboratory environmental controls (acoustics, luminance, visual angle), which explains why translating the raw 1935 methodology directly into a modern thesis experiment produces ambiguity.

To address these limitations, we evaluate **PEBL (Psychology Experiment Building Language)** as an open-source, computerized experimental engine. PEBL transitions the Stroop task into a controlled, discrete-trial computerized test with millisecond-accurate reaction time (RT) logging, synchronized event markers, and keyboard-driven responses (which avoid speech-related motion and physiological artifacts). Furthermore, we examine the **Victoria Stroop Task (VST / `stroop-vic`)** as an efficient derivative that disaggregates lexical vs. semantic interference. Finally, this note establishes concrete next steps and architectural recommendations for executing the data-gathering experiment.

---

## 2. Critical Analysis of J. R. Stroop's Original 1935 Methodology

### 2.1 The Original Apparatus and Execution Procedure

In his 1935 doctoral dissertation publication, *"Studies of interference in serial verbal reactions"*, J. Ridley Stroop investigated the interference between automated reading habits and color-naming across three experiments.

```
       [ Stroop (1935) Physical Card Setup ]
 ┌───────────────────────────────────────────────┐
 │ 10x10 Grid (100 items), 5 Colors:             │
 │ Red, Blue, Green, Brown, Purple               │
 │                                               │
 │ Card placed FACE DOWN on participant's table. │
 └───────────────────────┬───────────────────────┘
                         │
                 "Ready? Go!" (Verbal command)
                         │
                         ▼
 ┌───────────────────────────────────────────────┐
 │ Participant flips card manually.              │
 │ Reads / names items aloud sequentially.       │
 │ Experimenter tracks errors with pencil.       │
 │ Experimenter times trial via manual stopwatch.│
 └───────────────────────────────────────────────┘
```

1. **Stimulus Cards:**
   - 100 stimuli per card arranged in a $10 \times 10$ matrix on white cardboard.
   - Five primary colors used: **Red, Blue, Green, Brown, and Purple**.
   - **Card 1 (RCNW - Reading Color Names in Words):** Color words printed in black ink.
   - **Card 2 (RCNCol - Reading Color Names in Colors):** Color words printed in conflicting colored ink (incongruent).
   - **Card 3 (NCW - Naming Color of Words):** Color words printed in conflicting ink, where the task is to name the *ink color* (ignoring the word).
   - **Card 4 (NCS - Naming Color of Squares):** $7\ \text{mm}$ colored solid squares (control baseline for naming speed).
2. **Administration Procedure:**
   - The card was placed upside down on the desk in front of the subject.
   - On the signal *"Ready? Go!"*, the subject turned the card over and read or named the items aloud as rapidly as possible from left to right, line by line.
   - When an error was made, the experimenter called out the mistake, and the subject had to correct it before proceeding.
   - Total elapsed time was recorded using a **manual 1/5-second stop-watch**.

### 2.2 Why Stroop's 1935 Text Causes Confusion for Modern Experimental Design

Modern experimental psychology and biomedical engineering mandate strict reporting standards for replicability. Stroop's 1935 paper omits several parameters critical for modern laboratory protocols:

| Experimental Dimension | Stroop (1935) Original Specification | Impact & Ambiguity for Modern Skripsi |
| :--- | :--- | :--- |
| **Acoustic Environment** | *Not mentioned.* No reference to soundproof booths, quiet rooms, or decibel thresholds. | Ambient noise variations can induce uncontrolled autonomic nervous system (ANS) fluctuations (EDA spikes, HR elevation). |
| **Illumination & Lighting** | *Not mentioned.* Natural room light assumed. | Ambient light intensity directly alters color perception, contrast ratio, and optical photoplethysmogram (PPG) ambient light rejection. |
| **Viewing Distance & Angle** | Hand-held or flat on desk; no headrest or measured distance. | Varying visual angle alters foveal vs. parafoveal word preview, changing reading automaticity. |
| **Response Modality** | Serial vocalization (saying words aloud). | Vocal articulation activates jaw muscles, facial EMG, and respiration shifts, which corrupt wrist/finger PPG and ECG waveforms. |
| **Timing Precision** | Manual stop-watch ($0.2\ \text{s}$ tick). | Vulnerable to human reaction latency ($200\text{--}300\ \text{ms}$) and only gives **one total aggregate time** for 100 words, rather than individual trial-by-trial RT distributions. |
| **Error Handling** | Experimenter vocal interruption to correct errors. | Interruption causes social-evaluative stress spikes and breaks cognitive flow unpredictably across participants. |

> [!important] The Replicability Gap
> Replicating Stroop's 1935 paper literally (with printed paper sheets and a stopwatch) is **unsuitable** for contemporary physiological machine learning studies. Continuous physiological recording (ECG, EDA, PPG) requires **sub-second event synchronization**, strictly controlled trial durations, and the minimization of muscular motion artifacts caused by speech.

---

## 3. Modern Computerized Solution: PEBL (Psychology Experiment Building Language)

To overcome the limitations of manual card testing, cognitive neuroscience relies on computerized experimental environments. A premier open-source solution is **PEBL** (Mueller & Piper, 2014, *Frontiers in Human Neuroscience*, [PMC3897935](https://pmc.ncbi.nlm.nih.gov/articles/PMC3897935/?hl=id-ID#S10)).

### 3.1 What is PEBL?
- PEBL is a specialized, open-source programming language and test battery designed for creating and administering neuropsychological and cognitive experiments.
- It operates natively across Windows, Linux, and macOS without requiring expensive proprietary licenses (e.g., E-Prime or Inquisit).
- It provides built-in timing engines capable of sub-millisecond stimulus presentation scheduling and response collection via keyboard, mouse, touchscreen, or external USB response boxes.

### 3.2 The PEBL Stroop Implementation (`stroop-color`)
- **Repository URL:** [PEBL Hub — `stroop-color`](https://peblhub.online/public/tests/view.php?test_id=stroop-color)
- **IRB Ethics Summary:** [PEBL Hub — IRB Summary](https://peblhub.online/public/tests/irb_summary.php?test_id=stroop-color)

```
       [ PEBL Discrete Trial Architecture ]
 ┌───────────────────────────────────────────────┐
 │ Fixation Cross (+) : 500 ms                   │
 └───────────────────────┬───────────────────────┘
                         │
                         ▼
 ┌───────────────────────────────────────────────┐
 │ Stimulus Display (e.g., "RED" in Blue Font)   │
 │ Target: Press Key corresponding to INK COLOR  │
 │ Logging: Stimulus onset timestamp (epoch ms), │
 │          Key code, Accuracy (1/0), RT (ms)    │
 └───────────────────────┬───────────────────────┘
                         │
                         ▼
 ┌───────────────────────────────────────────────┐
 │ Inter-Stimulus Interval (ISI) : 250-500 ms    │
 └───────────────────────────────────────────────┘
```

#### Key Advantages of PEBL `stroop-color` for the Skripsi Pipeline:
1. **Discrete Trial Presentation:** Stimuli appear one by one at the center of the display, eliminating visual scanning variability across rows and columns.
2. **Keyboard Response Mapping:** Participants press designated keys (e.g., `R` for Red, `G` for Green, `B` for Blue, `Y` for Yellow) using their dominant hand, leaving the watch-wearing non-dominant wrist completely motionless.
3. **Millisecond-Accurate RT per Item:** Reaction time ($RT_i$) is computed from monitor refresh onset to keypress down-event, providing granular cognitive interference metrics:
   $$\text{Stroop Interference Score} = \overline{RT}_{\text{Incongruent}} - \overline{RT}_{\text{Congruent}}$$
4. **Structured CSV Output:** Outputs tabular logs with participant ID, trial number, condition (Congruent, Incongruent, Neutral), stimulus text, ink color, response key, accuracy, and response latency.

---

## 4. Derivative Variant: The Victoria Stroop Task (VST / `stroop-vic`)

The **Victoria Stroop Task** (Regard, 1981; Spreen & Strauss, 1998) is one of the most widely validated clinical derivatives of the Stroop test. PEBL provides a dedicated implementation: [PEBL Hub — `stroop-vic`](https://peblhub.online/public/tests/view.php?test_id=stroop-vic).

### 4.1 Structural Comparison: Classic SCWT vs. Victoria Stroop

| Parameter | Classic SCWT (Stroop 1935 / Golden 1978) | Victoria Stroop Task (VST / `stroop-vic`) |
| :--- | :--- | :--- |
| **Number of Conditions** | 2 to 3 conditions (Words, Colors, Color-Word) | **3 strictly structured conditions** (Dots, Neutral Words, Color Words) |
| **Condition 1 (Baseline)** | Read color words in black ink OR solid color squares | **Condition D (Dots):** Colored circles/dots ($24$ trials). Measures pure motor-naming speed. |
| **Condition 2 (Neutral)** | Often omitted in brief variants | **Condition W (Words):** Common non-color words (e.g., *WHEN*, *HARD*, *OVER*) in colored fonts ($24$ trials). Measures lexical processing interference. |
| **Condition 3 (Interference)** | Incongruent color words (100 items or 40+ items) | **Condition C (Colors):** Incongruent color words (e.g., *BLUE* in green ink) ($24$ trials). Measures true executive inhibition. |
| **Total Test Items** | 100 to 300 trials (fatiguing, 10–20 min) | **72 trials total** (24 per condition; takes ~3–5 minutes) |
| **Interference Breakdown** | Blends reading speed and inhibition | Disaggregates: <br>• Lexical interference: $RT_W - RT_D$<br>• Semantic/Conflict interference: $RT_C - RT_D$ |

### 4.2 Why Adding Victoria Stroop Enhances the Skripsi Contribution
1. **Reduced Cognitive Fatigue & Habituation:** Classic 100-word Stroop tasks can cause mental exhaustion or rapid habituation. The VST takes only 3 to 5 minutes, aligning with the 3–5 minute stress condition duration used in laboratory stress benchmarks (e.g., WESAD math task, TSST speech phase).
2. **Tri-Phase Cognitive Stress Modulation:** The three blocks (Dots $\to$ Neutral Words $\to$ Incongruent Words) represent an increasing gradient of cognitive load. This allows the thesis to examine whether wearable physiological metrics (EDA Phasic Driver Peaks, ECG RMSSD withdrawal, PPG amplitude attenuation) scale incrementally with task difficulty.
3. **Clinical Grounding:** VST is widely utilized in clinical neuropsychology to assess prefrontal cortex function and executive control, giving the thesis strong academic credibility.

---

## 5. Architectural Integration: Synchronizing SCWT with Galaxy Watch Sensors

In accordance with our [[2026-11-19 Research Note]], our Wear OS Galaxy Watch 9 deployment utilizes a **3-Phase Multi-Sensor Acquisition Protocol** with Time-Division Multiplexing (TDM) cycling:

```
  [ Galaxy Watch Wear OS ]                       [ PEBL Experiment Station ]
 ┌───────────────────────┐                      ┌───────────────────────────┐
 │ Phase 1: Baseline     │                      │ Resting Baseline Screen   │
 │ (3 - 5 minutes rest)  │ <=== Synced Time ===>│ (Passive crosshair view)  │
 ├───────────────────────┤                      ├───────────────────────────┤
 │ Phase 2: Condition    │                      │ Stroop / Victoria Task    │
 │ (TDM EDA/ECG/PPG)     │ <=== Event Logs ===> │ (Active keyboard trials)  │
 ├───────────────────────┤                      ├───────────────────────────┤
 │ Phase 3: Post-Baseline│                      │ Recovery Screen           │
 │ (Recovery spot-check) │ <=== Synced Time ===>│ (Calm neutral image)      │
 └───────────────────────┘                      └───────────────────────────┘
```

### 5.1 Temporal Synchronization Strategy
- Both the stimulus PC running PEBL and the Galaxy Watch must be synchronized to a shared Network Time Protocol (NTP) server (e.g., `id.pool.ntp.org` or local LAN router NTP).
- PEBL records UNIX epoch millisecond timestamps (`timestamp_ms`) at:
  - Task Start & End.
  - Trial Stimulus Onset ($T_{\text{onset}}$).
  - Keypress Response ($T_{\text{response}}$).
- The Galaxy Watch logs timestamps via `CsvLogger.kt` (`System.currentTimeMillis()`) at:
  - Phase 1 $\to$ Phase 2 $\to$ Phase 3 state transitions.
  - Continuous sensor samples (EDA status, ECG voltage, PPG raw, HR, ACC).
- Post-hoc data wrangling uses strict temporal enclosure matching the [[Pipeline STAI User (v2_stai)]] specification.

---

## 6. Recommended Next Steps for Conducting Your Experiment

To move from literature review to physical execution, follow this structured roadmap:

```mermaid
flowchart TD
    A["Step 1: Finalize Paradigm & Software Choice"] --> B["Step 2: Participant Screening & Ethical Clearance"]
    B --> C["Step 3: Environment & Apparatus Standardization"]
    C --> D["Step 4: Clock Synchronization Setup"]
    D --> E["Step 5: Pilot Dry Run (N=2 to 3)"]
    E --> F["Step 6: Full Data Gathering Execution"]
```

### Step 1: Finalize Task Paradigm (Recommendation: PEBL `stroop-vic` or `stroop-color`)
- **Decision:** Use PEBL running on a desktop or laptop PC.
- **Task Choice:**
  - If a standard cognitive stressor matching WESAD's 5-minute block is desired: run **PEBL `stroop-color`** with 60–80 discrete randomized trials.
  - If a multi-level cognitive load analysis is desired: run **PEBL `stroop-vic` (Victoria Stroop)** with the standard 3 blocks (24 Dots, 24 Words, 24 Incongruent Colors).
- **Response Modality:** Standardize on **Keyboard response** (e.g., keys `D`, `F`, `J`, `K` mapped to 4 colors with color stickers on the keys). **Do not use voice input**, to avoid jaw and respiratory motion artifacts that distort wearable PPG and ECG signals.

### Step 2: Participant Screening & Ethical Clearance
1. **Inclusion / Exclusion Criteria:**
   - Normal or corrected-to-normal vision.
   - **Crucial:** Normal color vision verified via **Ishihara 14-Plate or 24-Plate Color Blindness Test** before the experiment (available freely online or printed).
   - Abstain from caffeine, nicotine, and energy drinks for at least 3 hours prior to testing (to prevent artificial baseline tachycardia and EDA hyper-reactivity).
   - No history of diagnosed cardiovascular arrhythmias or autonomic neuropathy.
2. **Subjective Ground Truth:**
   - Administer the **shortened STAI 6-item questionnaire** ([[Pipeline STAI User (v2_stai)]]) immediately before Phase 1 (Baseline), immediately after Phase 2 (Stroop Stressor), and after Phase 3 (Recovery).

### Step 3: Environment & Hardware Setup
- **Testing Room:** A quiet, isolated room (ambient noise $< 45\ \text{dB}$). Closed door with a *"Do Not Disturb"* sign.
- **Lighting:** Constant indirect fluorescent or LED illumination (no direct sunlight glare on the monitor screen).
- **Physical Ergonomics:**
  - Participant seated comfortably in an office chair with armrests.
  - Distance from monitor: $50\text{--}60\ \text{cm}$.
  - Galaxy Watch 9 strapped snugly on the **non-dominant wrist** (to reduce motion while the dominant hand operates the keyboard).
  - Watch positioned 1 finger-width above the ulnar styloid process with the band tight enough to prevent optical leakage without constricting blood flow.

### Step 4: Time Synchronization & Logging Setup
- Ensure the laptop/PC and the Galaxy Watch share exact time synchronization (enable automatic network time over Wi-Fi).
- On the PC, run a terminal script or batch file that records the start marker simultaneously with launching PEBL.
- On the Watch, verify that the 3-Phase UI app (`TrackingManager.kt`) is set to record:
  - Phase 1 (Baseline): 3 minutes quiet sitting.
  - Phase 2 (Condition): Active while the participant performs the PEBL Stroop task.
  - Phase 3 (Post-Condition): 3 minutes quiet recovery.

### Step 5: Pilot Dry Run ($N = 2\text{--}3$)
- Conduct a complete dry run with 2 colleagues or lab peers:
  1. Fit watch $\to$ Run Phase 1 $\to$ Run PEBL Stroop (Phase 2) $\to$ Run Phase 3.
  2. Extract CSV via ADB: `adb pull /storage/emulated/0/Android/data/.../files/sensor_data_*.csv`.
  3. Extract PEBL log CSV from `pebl-exp.0.14/data/`.
  4. Perform data alignment check in Python: verify that timestamps overlay accurately and that EDA tonic shifts reflect the task onset.

---

## 7. Summary & Quick Reference

| Component | Classical Stroop (1935) | Proposed Skripsi Protocol (PEBL) |
| :--- | :--- | :--- |
| **Medium** | Physical Card ($10 \times 10$ matrix) | Computerized Monitor (PEBL discrete trials) |
| **Timing** | Manual Stopwatch ($\pm 200\text{--}300\ \text{ms}$ human latency) | Millisecond-level hardware timestamping |
| **Response** | Verbal / Speech (vocal cord motion artifacts) | Non-dominant watch wrist stationary; dominant hand keypress |
| **Granularity** | Single block completion time (100 words aggregate) | Trial-by-trial Reaction Time, Accuracy, and Error types |
| **Sensor Synchronization** | Impossible without video cameras | Exact epoch timestamp cross-referencing with Galaxy Watch CSV |
| **Variant Recommended** | Standard 1935 reading/naming | **PEBL `stroop-vic` (Victoria Stroop)** for cleaner cognitive staging |

*Next task:* Implement the Python timestamp-alignment script to join PEBL trial event timestamps with the Wear OS TDM sensor CSV records.
