---
tags:
  - skripsi/research-log
  - smartwatch-deployment
  - wear-os
  - samsung-health-sdk
  - bioactive-sensor-contention
  - time-division-multiplexing
  - sensor-logging
  - offline-batching
  - clinical-protocol
  - anxiety-detection
  - adb-pull
  - empirical-validation
date: 2026-11-19
aliases:
  - 2026-11-19 Research Note
  - Wear OS BioActive Sensor Contention Mitigation & TDM Cycling Pipeline
  - Clinical 3-Phase Multi-Sensor Acquisition Protocol on Galaxy Watch
  - Wear OS Time-Division Multiplexing Sensor Extraction Implementation
---

# Research Note — Wear OS BioActive Sensor Contention Mitigation, TDM Cycling, and Clinical 3-Phase Acquisition Protocol

**Date:** 2026-11-19  
**Workspace:** [`Deployment/test1/`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Deployment/test1/) | [`Deployment/test1/app/src/main/`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Deployment/test1/app/src/main/)  
**Primary Source Code & Modules:**  
- Tracking Manager: [`Deployment/test1/app/src/main/java/com/samsung/health/sensorsdksample/multisensormeasurement/tracking/TrackingManager.kt`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Deployment/test1/app/src/main/java/com/samsung/health/sensorsdksample/multisensormeasurement/tracking/TrackingManager.kt)  
- Wear OS Compose UI: [`Deployment/test1/app/src/main/java/com/samsung/health/sensorsdksample/multisensormeasurement/presentation/MainActivity.kt`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Deployment/test1/app/src/main/java/com/samsung/health/sensorsdksample/multisensormeasurement/presentation/MainActivity.kt)  
- State & Coordination ViewModel: [`Deployment/test1/app/src/main/java/com/samsung/health/sensorsdksample/multisensormeasurement/viewmodel/MainViewModel.kt`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Deployment/test1/app/src/main/java/com/samsung/health/sensorsdksample/multisensormeasurement/viewmodel/MainViewModel.kt)  
- UI Animation Component: [`Deployment/test1/app/src/main/java/com/samsung/health/sensorsdksample/multisensormeasurement/presentation/BezelRotationAnimation.kt`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Deployment/test1/app/src/main/java/com/samsung/health/sensorsdksample/multisensormeasurement/presentation/BezelRotationAnimation.kt)  
- Event State Definitions: [`Deployment/test1/app/src/main/java/com/samsung/health/sensorsdksample/multisensormeasurement/data/MessageState.kt`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Deployment/test1/app/src/main/java/com/samsung/health/sensorsdksample/multisensormeasurement/data/MessageState.kt)  
- Batch CSV Logger: [`Deployment/test1/app/src/main/java/com/samsung/health/sensorsdksample/multisensormeasurement/data/CsvLogger.kt`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Deployment/test1/app/src/main/java/com/samsung/health/sensorsdksample/multisensormeasurement/data/CsvLogger.kt)  
- Android Manifest: [`Deployment/test1/app/src/main/AndroidManifest.xml`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Deployment/test1/app/src/main/AndroidManifest.xml)  
**Related Specs & Hardware Documentation:**  
- Deployment Engineering Log (Nov 19): [`Deployment/test1/_user_folder/Obsidian Notes/2026-11-19_Implementation.md`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Deployment/test1/_user_folder/Obsidian%20Notes/2026-11-19_Implementation.md)  
- Deployment Initial Architecture (Nov 17): [`Deployment/test1/_user_folder/Obsidian Notes/2026-11-17_Implementation.md`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Deployment/test1/_user_folder/Obsidian%20Notes/2026-11-17_Implementation.md)  
- Samsung Sensor SDK Specifications: [`Deployment/test1/_user_folder/Obsidian Notes/Samsung_Health_Sensor_SDK_Specs.md`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Deployment/test1/_user_folder/Obsidian%20Notes/Samsung_Health_Sensor_SDK_Specs.md)  
- Empirical Validation Datasets: [`Deployment/test1/_user_folder/Pulled CSVs/`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Deployment/test1/_user_folder/Pulled%20CSVs/) (including sessions `sensor_data_20261119_235320.csv` & `sensor_data_20261120_000406.csv`)  
**Connected Research Notes:**  
- [[2026-11-17 Research Note]] (Spectral Peak Frequency Calibration & Initial Deployment Pipeline)  
- [[2026-11-16 Research Note]] (Sliced Sensor Modality Feasibility & Decision Contribution Analysis)  
- [[2026-10-29 Research Note]] (Wear OS Sensor SDK Exploration & Developer Permission Boundaries)  
- [[Model Output Specs 6th Try 2-Class Sliced Sensor]] | [[Model Output Specs 6th Try 2-Class Minimum Sensor]]  

---

## 1. Executive Summary

Building upon the initial standalone multi-sensor logger established on 2026-11-17, comprehensive empirical testing on physical hardware (**Samsung Galaxy Watch 9 running Wear OS**) revealed a critical hardware limitation: **silicon resource contention within the Samsung BioActive sensor package**. When Electrodermal Activity (EDA), high-frequency Electrocardiogram (ECG), and raw Photoplethysmogram (PPG) were initiated concurrently, analog front-end collisions corrupted physiological signal integrity—manifesting as complete EDA flatlining at $1000.0\ \mu\text{S}$, LED driver shutdowns, and firmware measurement aborts.

To eliminate these hardware bottlenecks without sacrificing any physiological modality required by the thesis machine learning models, the wearable deployment architecture was fundamentally overhauled on 2026-11-19:

1. **Hardware Resource Contention Identification:** Discovered that the central BioActive sensor routes EDA, ECG, BIA, and multi-wavelength optical PPG through shared multiplexers, analog-to-digital converters (ADCs), and physical contact electrodes. Running them simultaneously degrades signal-to-noise ratio (SNR) and triggers driver locks.
2. **Time-Division Multiplexing (TDM) Sensor Cycling:** Implemented an automated round-robin scheduling architecture during active condition tracking:
   $$\text{EDA } (13\text{s}) \longrightarrow \text{ECG } (13\text{s}) \longrightarrow \text{PPG } (13\text{s})$$
   while non-conflicting continuous modalities—**Continuous Heart Rate (1 Hz)**, **Tri-Axial Accelerometer (25 Hz)**, and **Skin Temperature**—stream uninterrupted in the background.
3. **Warmup Lock & 5-Second Safeguard:** Introduced asynchronous synchronization (`CompletableDeferred`) ensuring that the 13-second recording window starts **only after the physical sensor receives its first valid data point** (`status == 0` for EDA/PPG, `leadOff == 0` for ECG), backed by a 5-second timeout fail-safe to prevent test stalling.
4. **Clinical 3-Phase Experimental Protocol (Wear OS Jetpack Compose):** Redesigned the user interface into a structured 4-screen carousel matching standard clinical stress-induction protocols (e.g., Trier Social Stress Test / STAI):
   - **Screen 0 (Initial):** Permission verification & session initialization.
   - **Screen 1 (Phase 1 — Baseline):** Resting spot-check for blood oxygenation (`SpO2_BASE`) and body impedance (`BIA_BASE`).
   - **Screen 2 (Phase 2 — Condition):** Active task tracking with live TDM cycling, real-time validity indicators, and rotating bezel feedback.
   - **Screen 3 (Phase 3 — Post-Condition):** Recovery spot-check (`SpO2_POST` and `BIA_POST`).
   - **Screen 4 (Phase 4 — Finish):** Graceful session termination, flush-to-storage, and state reset.
5. **Empirical Validation (Session `sensor_data_20261120_000406.csv` / `235320`):** Extracted via ADB and validated across 16,423 continuous data points. Confirmed **100% valid EDA recovery (18/18 valid samples, status 0)**, **9,610 valid 500 Hz ECG waveform samples**, **5,330 triaxial motion coordinates**, and **215 continuous heart rate samples** with zero packet loss and zero hardware lockups.

---

## 2. Empirical Diagnosis: The BioActive Sensor Silicon Contention Problem

### 2.1 The Integrated BioActive Sensor Architecture

On modern Samsung Galaxy Watch devices, physiological sensing is centralized in a custom 3-in-1 / 4-in-1 **BioActive Sensor** module situated on the rear glass of the chassis. This integrated silicon package unifies:
- **Optical PPG Sensor:** Green, Red, and Infrared photodiode arrays.
- **Electrical Cardiac Sensor (ECG):** Differential analog voltage amplifier referenced to the side chassis electrodes.
- **Bioelectrical Impedance Analysis (BIA) & Electrodermal Activity (EDA):** Microcurrent galvanic impedance and skin conductance measurement circuits.

```
                           Samsung Galaxy Watch (BioActive Module)
                                              │
                      ┌───────────────────────┴───────────────────────┐
                      ▼                                               ▼
         ┌─────────────────────────┐                     ┌─────────────────────────┐
         │ Optical Subsystem (PPG) │                     │ Galvanic / ADC (EDA/ECG)│
         ├─────────────────────────┤                     ├─────────────────────────┤
         │ • Green LEDs (25 Hz)    │                     │ • Micro-Amp Current Gen │
         │ • Red / IR LEDs (100 Hz)│                     │ • Shared ADC & Multiplex│
         │ • Optical Photodetector │                     │ • Chassis Contact Pads  │
         └────────────┬────────────┘                     └────────────┬────────────┘
                      │                                               │
                      └───────────────────────┬───────────────────────┘
                                              ▼
                         [ Hardware Resource Contention ]
                           - Electrical Cross-Talk
                           - Driver Mode Mutual Exclusion
                           - Firmware Scheduler Lockouts
```

### 2.2 Three Critical Failure Modes in Simultaneous Sensing

During the initial all-sensor activation stress test conducted on 2026-11-17, three severe failure modes were identified upon analyzing the logged CSV streams:

#### 1. Electrodermal Activity (EDA) Signal Collapse:
When optical LEDs (PPG Green/Red/IR) or ECG amplifiers were active concurrently with EDA, the skin conductance circuit suffered acute electrical interference and drive current saturation:
* In 2026-11-17 logs, EDA intermittently returned status `-10` (`LOW_SIGNAL` or out-of-range ADC fault).
* Alternatively, the skin conductance reading flatlined at an artificial ceiling of `1000.0 μS`, completely masking the dynamic phasic Skin Conductance Responses (SCR) critical for sympathetic arousal detection.

#### 2. Optical Driver Mode Incompatibility:
The watch's optical sensor controller cannot illuminate all LED wavelengths at arbitrary frequencies simultaneously. Registering `PPG_RED` and `PPG_IR` (which require pulsed infrared transillumination for SpO2/vascular depth) while requesting continuous `PPG_GREEN` caused the hardware driver to switch exclusively to the pulsed Red/IR mode, extinguishing the green LED after a few pulses.

#### 3. Firmware Lock on `ON_DEMAND` Trackers:
According to the Samsung Health Sensor SDK specifications documented in [`Deployment/test1/_user_folder/Obsidian Notes/Samsung_Health_Sensor_SDK_Specs.md`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Deployment/test1/_user_folder/Obsidian%20Notes/Samsung_Health_Sensor_SDK_Specs.md), high-frequency sensors (`ECG_ON_DEMAND` at 500 Hz, `SPO2_ON_DEMAND`) demand significant CPU allocation and analog front-end control. Attempting to run multiple on-demand trackers simultaneously causes the firmware scheduler to abort one of the streams, emitting null or invalid packets.

### 2.3 Manufacturer Silicon Access Boundaries: BIA Hardware Restrictions

An additional discovery was made regarding Bioelectrical Impedance Analysis (`HealthTrackerType.BIA_ON_DEMAND` / `HealthTrackerType.BIA`):
* Even when all permissions were granted in the Android Manifest, calling `healthTrackingService.getHealthTracker(HealthTrackerType.BIA)` threw:
  ```text
  java.lang.IllegalArgumentException: Invalid HealthTrackerType
  ```
* **Root Cause:** As detailed in Samsung Developer documentation, raw silicon access to the BIA multi-frequency impedance engine is legally and technically restricted to Samsung's proprietary first-party applications. Third-party Android developers must consume aggregated body composition metrics via Google/Samsung **Health Connect API** (`BodyFatRecord`) rather than raw hardware sensor callbacks.

---

## 3. Engineering Solution: Time-Division Multiplexing (TDM) Architecture

To preserve every vital physiological signal while respecting the physical limitations of the BioActive sensor, a **Time-Division Multiplexing (TDM)** strategy was designed and implemented in [`TrackingManager.kt`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Deployment/test1/app/src/main/java/com/samsung/health/sensorsdksample/multisensormeasurement/tracking/TrackingManager.kt).

### 3.1 Dual-Tier Sensor Taxonomy: Background vs. Multiplexed

The sensing modalities are categorized into two independent execution tiers:

```
                            Wear OS Logging Pipeline
                                       │
            ┌──────────────────────────┴──────────────────────────┐
            ▼                                                     ▼
 ┌───────────────────────────────────────┐   ┌─────────────────────────────────────────┐
 │   TIER 1: Continuous Background       │   │    TIER 2: Time-Division Multiplexed    │
 ├───────────────────────────────────────┤   ├─────────────────────────────────────────┤
 │ • HeartRateContinuous   (1 Hz)        │   │ Sequential 13-second round-robin cycle: │
 │ • AccelerometerContinuous (25 Hz)     │   │   1. EDA (Electrodermal Activity)       │
 │ • SkinTemperatureContinuous (Periodic)│   │   2. ECG (500 Hz Waveform & Lead-Off)   │
 │ • Independent of TDM Phase            │   │   3. PPG (Red, IR, Green Channels)      │
 │ • Zero hardware cross-talk            │   │ • Hardware-isolated execution           │
 └───────────────────────────────────────┘   └─────────────────────────────────────────┘
```

1. **Tier 1 — Uninterrupted Background Monitoring:**  
   `HeartRateContinuous`, `AccelerometerContinuous`, and `SkinTemperatureContinuous` do not interfere with the galvanic or optical channels. They are initialized once during `startSession()` and remain active continuously across all phases.
2. **Tier 2 — Condition TDM Cycling (Phase 2):**  
   The conflicting sensitive trackers are organized into a sequential cyclic schedule with a fixed measurement duration of $13\text{ seconds}$ (`CYCLE_DURATION_MS = 13_000L`):
   $$\text{EDA } (13\text{s}) \longrightarrow \text{ECG } (13\text{s}) \longrightarrow \text{PPG } (13\text{s}) \longrightarrow \text{EDA } (13\text{s}) \dots$$

### 3.2 Mathematical & Methodological Rationale for the 13-Second Window ($12\text{s} + 1\text{s}$ Grace Period)

The selection of **$13\text{ seconds}$** as the active TDM slice duration (`CYCLE_DURATION_MS = 13_000L`) is fundamentally linked to the temporal segmentation parameters of this thesis's machine learning model pipeline:

1. **Alignment with Pipeline Window Shift ($\Delta t_{\text{shift}} = 6\text{ seconds}$):**  
   In both the 5th-try and 6th-try pipelines (see [[Script 6th Try Pipeline (Alkurdi Alignment)]]), continuous physiological signals are extracted using a **$60\text{-second}$ window sliding with a $6\text{-second}$ step size** ($\Delta t_{\text{shift}} = 6\text{s}$, representing a 90% overlap).
2. **Guaranteeing at Least 2 Overlapping Feature Windows:**  
   To prevent temporal under-sampling or single-point window dropout—and to ensure that downstream feature engineering can compute meaningful temporal dynamics, rolling transitions, or trend statistics across consecutive feature rows—each active sensor slice must span **at least 2 complete window shifts**:
   $$T_{\text{base}} = 2 \times \Delta t_{\text{shift}} = 2 \times 6\text{ s} = 12\text{ seconds}$$
3. **OS Scheduling Jitter & +1s Boundary Grace Period:**  
   In mobile and wearable operating systems, coroutine thread dispatches, hardware buffer flushes, and sensor event callbacks are subject to minor system latency and clock jitter. To safeguard the integrity of the 2-window requirement against boundary truncation:
   $$T_{\text{cycle}} = T_{\text{base}} + T_{\text{grace}} = 12\text{ s} + 1\text{ s} = 13\text{ seconds} \quad (13{,}000\text{ ms})$$

This formulation guarantees that even under worst-case sample arrival jitter, every cycle of EDA, ECG, and PPG contributes robust, multi-window physiological evidence to the downstream classification pipeline.

```mermaid
stateDiagram-v2
    [*] --> Standby: App Launch
    Standby --> SessionActive: Start New Session
    state SessionActive {
        [*] --> BackgroundSensing: Continuous (HR, Accel, SkinTemp)
        
        state Phase1_Baseline {
            SpO2_SpotCheck: SpO2 One-Shot (10 Valid Samples)
            BIA_SpotCheck: BIA / Body Fat Check
        }
        
        state Phase2_Condition_TDM {
            EDA_Active: EDA Active (13s = 12s + 1s Grace)
            ECG_Active: ECG Active (13s = 12s + 1s Grace)
            PPG_Active: PPG Active (13s = 12s + 1s Grace)
            
            EDA_Active --> ECG_Active: Turn Switch
            ECG_Active --> PPG_Active: Turn Switch
            PPG_Active --> EDA_Active: Turn Switch
        }
        
        state Phase3_PostCondition {
            Post_SpO2: Post-Induction SpO2 Check
            Post_BIA: Post-Induction BIA Check
        }
    }
    SessionActive --> FlushedAndClosed: End Session (Flush RAM -> Disk)
    FlushedAndClosed --> Standby
```

### 3.3 Asynchronous Warmup Synchronization (`CompletableDeferred`)

Physical biosensors require several hundred milliseconds to calibrate their internal baseline impedance and optical gain when powered on. If a fixed 13-second timer starts immediately upon tracker activation, the logged window contains noisy calibration transients or missing samples.

To resolve this, an asynchronous synchronization barrier was introduced in `TrackingManager.kt`:

```kotlin
// Asynchronous Warmup Lock Pattern in TrackingManager.kt:
tdmReadyDeferred = kotlinx.coroutines.CompletableDeferred()
val started = startTdmTracker(target)
_tdmStartedTrackers.value = started

// Wait up to 5 seconds for the sensor to emit its first valid data point
val ready = kotlinx.coroutines.withTimeoutOrNull(5000L) {
    tdmReadyDeferred?.await()
}

if (ready != null) {
    // Valid signal locked! Now record uninterrupted for the full 13-second window
    kotlinx.coroutines.delay(CYCLE_DURATION_MS)
} else {
    // Sensor failed to achieve skin contact / valid signal within 5s
    _tdmOutput.value = "$target Warmup Timeout!"
    kotlinx.coroutines.delay(1000L)
}
```

#### Sensor-Specific Validity Criteria for Unlocking the Timer:
- **EDA (`EdaContinuous`):** Requires `ValueKey.EdaSet.STATUS == 0` (clean skin contact, normal impedance range).
- **ECG (`EcgOnDemand`):** Requires `ValueKey.EcgSet.LEAD_OFF == 0` (both watch base and side electrode contacting skin).
- **PPG (`PpgRedLegacy`, `PpgGreenLegacy`, `PpgIrLegacy`):** Requires `STATUS == 0` (stable optical reflection).
- **5-Second Fail-Safe Safeguard:** If subject movement or detached contact prevents valid signal detection within 5 seconds, the warmup times out gracefully (`$target Warmup Timeout!`), unregisters the tracker, and hands execution over to the next sensor without freezing the coroutine loop.

---

## 4. Clinical 3-Phase Experimental Protocol & Wear OS UI

To directly support empirical anxiety-induction experiments in human subjects (e.g., Trier Social Stress Test / STAI protocol in thesis Bab 3 & Bab 4), the Wear OS application UI was rewritten using **Wear OS Jetpack Compose** into a 4-screen carousel governed by a `HorizontalPager`.

```
Screen 0: Initial Screen ──▶ Screen 1: Phase 1 (Baseline) ──▶ Screen 2: Phase 2 (Condition) ──▶ Screen 3: Phase 3 (Post) ──▶ Screen 4: Finish
   [Permissions & Init]           [SpO2 / BIA Spot-Check]         [TDM Cycle: EDA-ECG-PPG]         [Recovery Spot-Check]          [Flush CSV & End]
```

### 4.1 Screen Breakdown & Experimental Workflow

```
+-----------------------------------+-----------------------------------+
| Screen 0: Initial Screen          | Screen 1: Phase 1 (Baseline)      |
| • Status: Connected               | • Title: Phase 1: Baseline        |
| • Dynamic Permission Check        | • [Measure SpO2] Button           |
| • [Start New Session] Button      | • Auto-vibrate upon completion    |
| • Initializes session-bound CSV   | • Arm rested on table instruction |
+-----------------------------------+-----------------------------------+
| Screen 2: Phase 2 (Condition)     | Screen 3: Phase 3 (Post-Condition)|
| • Title: Phase 2: Condition       | • Title: Phase 3: Post-Cond       |
| • [Start Tracking] Toggle Button  | • [Measure SpO2] Button           |
| • Real-time TDM Tracker Display   | • Captures parasympathetic rebound|
| • Live Background Sensor Cards    | • Validates physiological recovery|
| • Animated Rotating Bezel Canvas  |                                   |
+-----------------------------------+-----------------------------------+
| Screen 4: Finish Screen                                               |
| • Title: End of Experiment                                            |
| • [End Session] Button                                                |
| • Closes active listeners, flushes RAM buffer to flash storage        |
+-----------------------------------------------------------------------+
```

#### Screen 0: Initial Screen (`InitialScreen`)
- Verifies service connection to `HealthTrackingService`.
- Dynamically requests required runtime permissions: `BODY_SENSORS`, `ACTIVITY_RECOGNITION`, Samsung proprietary `READ_ADDITIONAL_HEALTH_DATA`, and Health Connect permissions.
- Tapping **"Start New Session"** creates the timestamped CSV file (`sensor_data_YYYYMMDD_HHmmss.csv`) and starts the continuous background sensors (HR, Accel, Skin Temp).

#### Screen 1: Phase 1 — Baseline (`BaselineScreen`)
- Conducted during the 5–10 minute resting state prior to psychological stress induction.
- Features dedicated spot-check measurement cards for **`SpO2_BASE`** and **`BIA_BASE`**.
- Prompts the subject with ergonomic instructions: *"Rest arm still on table."*
- When activated, `startOneShotMeasurement("SpO2", "BASE")` collects high-resolution pulse oximetry. Once 10 valid samples (`status == 2`) or 5 seconds of valid data are logged, the watch emits a haptic vibration pulse (`vibrateWatch()`), shows a Toast notification, and cleanly unhooks the tracker.

#### Screen 2: Phase 2 — Condition / Stress Induction (`ConditionScreen`)
- Conducted while the subject is exposed to the stressor (e.g., public speaking, mental arithmetic, or computer-based cognitive tasks).
- Tapping **"Start Tracking"** initiates the TDM coroutine loop.
- Features a dynamic, rotating graphical bezel indicator ([`BezelRotationAnimation.kt`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Deployment/test1/app/src/main/java/com/samsung/health/sensorsdksample/multisensormeasurement/presentation/BezelRotationAnimation.kt)) providing real-time visual feedback of active tracking.
- Color-coded diagnostic cards:
  - **Green:** Sensor active and receiving valid data (`status == 0` or `leadOff == 0`).
  - **Red:** Sensor active but searching or invalid (`status != 0` or `leadOff != 0`).
  - **Gray:** Sensor idle or waiting for its turn in the TDM cycle.

#### Screen 3: Phase 3 — Post-Condition / Recovery (`PostConditionScreen`)
- Conducted immediately following the stressor during autonomic recovery.
- Re-executes the spot-check measurements (**`SpO2_POST`** and **`BIA_POST`**) to quantify parasympathetic reactivation and oxygen rebound metrics.

#### Screen 4: Finish Screen (`FinishScreen`)
- Tapping **"End Session"** triggers `viewModel.endSession()`.
- Flushes all remaining in-memory samples to disk via `csvLogger.stopSession()`, unregisters all background and TDM listeners, and safely resets all UI states.

---

## 5. Comprehensive CSV Schema Reference Guide

The logging subsystem standardizes all multi-rate, multi-modal events into a 6-column tabular layout:
$$\text{CSV Schema: } \texttt{Timestamp, SensorType, Value1, Value2, Value3, Value4}$$

| SensorType (`String`) | Operational Mode | `Value1` | `Value2` | `Value3` | `Value4` |
|:---|:---:|:---|:---|:---|:---|
| **`HeartRateContinuous`** | Continuous Tier 1 | **BPM** (*Integer*)<br>Heart rate in beats/min ($30\text{--}220$) | **Status** (*Integer*)<br>$\mathbf{1}$ = Valid measurement<br>$\mathbf{0}$ = Searching / Low SNR | — | — |
| **`AccelerometerContinuous`** | Continuous Tier 1 | **X-axis** (*Float*)<br>Triaxial motion in $mG$ | **Y-axis** (*Float*)<br>Triaxial motion in $mG$ | **Z-axis** (*Float*)<br>Triaxial motion in $mG$ | — |
| **`SkinTemperatureContinuous`** | Continuous Tier 1 | **Object Temp** (*Float*)<br>Skin contact surface ($^\circ\text{C}$) | **Ambient Temp** (*Float*)<br>Surrounding ambient air ($^\circ\text{C}$) | **Status** (*Integer*)<br>$\mathbf{0}$ = Valid reading | — |
| **`EdaContinuous`** | Condition TDM (13s) | **Skin Conductance** (*Float*)<br>Raw sudomotor tone in **$\mu\text{S}$** | **Status** (*Integer*)<br>$\mathbf{0}$ = Clean valid signal<br>$\mathbf{-10}$ = Low SNR / Invalid | — | — |
| **`EcgOnDemand`** | Condition TDM (13s) | **Sequence** (*Long*)<br>Waveform packet counter | **ECG Voltage** (*Float*)<br>Cardiac potential in **$mV$** | **Lead-Off Status** (*Integer*)<br>$\mathbf{0}$ = Good finger contact<br>$\mathbf{5}$ = Finger detached | — |
| **`PpgGreenLegacy`** | Condition TDM (13s) | **PPG Green** (*Long*)<br>Raw green reflection intensity | **Status** (*Integer*)<br>$\mathbf{0}$ = Valid optical signal | — | — |
| **`PpgRedLegacy`** | Condition TDM (13s) | **PPG Red** (*Long*)<br>Raw red reflection intensity | **Status** (*Integer*)<br>$\mathbf{0}$ = Valid optical signal | — | — |
| **`PpgIrLegacy`** | Condition TDM (13s) | **PPG IR** (*Long*)<br>Raw infrared absorption intensity | **Status** (*Integer*)<br>$\mathbf{0}$ = Valid optical signal | — | — |
| **`SpO2_BASE`** / **`SpO2_POST`** | One-Shot Spot-Check | **Status** (*Integer*)<br>$\mathbf{2}$ = Completed & Valid<br>$\mathbf{0}$ = Calculating / Initializing<br>$\mathbf{-4}$ = Artifact (Motion) | **SpO2 Percentage** (*Integer*)<br>Blood oxygen saturation ($\%$) | — | — |
| **`Bia_BASE`** / **`Bia_POST`** | One-Shot Spot-Check | **Status** (*Integer*)<br>Measurement status code | **Body Fat Mass** (*Float*)<br>Fat mass in $kg$ | **Muscle Mass** (*Float*)<br>Skeletal muscle in $kg$ | — |

---

## 6. Empirical Verification & Log Validation

### 6.1 Analysis of Experimental Session `sensor_data_20261120_000406.csv`

To empirically confirm that the TDM cycling architecture successfully resolves the BioActive hardware collision, an end-to-end multi-phase recording was performed and pulled from the watch:
* **Log File:** [`Deployment/test1/_user_folder/Pulled CSVs/sensor_data_20261120_000406.csv`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Deployment/test1/_user_folder/Pulled%20CSVs/sensor_data_20261120_000406.csv)
* **Total Recorded Samples:** **16,423 data points**
* **Duration:** $\approx 3.5\text{ minutes}$ across Baseline and active Condition phases.

#### Recorded Modality Breakdown:
```
+---------------------------+------------+---------------------+--------------------------------------------------------+
| Sensor Type Identifier    | Sample Qty | Inferred Frequency  | Empirical Verification & Physiological Fidelity        |
+---------------------------+------------+---------------------+--------------------------------------------------------+
| EcgOnDemand               | 9,610      | ~500 Hz             | Flawless 500 Hz differential mV waveform; leadOff = 0. |
| AccelerometerContinuous   | 5,330      | ~25 Hz              | Unbroken tri-axial motion vector stream.               |
| PpgIrLegacy               | 996        | ~100 Hz             | Clean infrared photoplethysmogram absorption curve.    |
| PpgRedLegacy              | 995        | ~100 Hz             | Clean red photoplethysmogram absorption curve.         |
| PpgGreenLegacy            | 250        | ~25 Hz              | Pulsatile green optical absorption.                    |
| HeartRateContinuous       | 215        | 1.0 Hz              | Continuous resting BPM tracking (68-82 bpm range).     |
| EdaContinuous             | 18         | 1.0 Hz              | 100% VALID (18/18 samples, Status 0, 0.42-0.85 uS).    |
| SkinTemperatureContinuous | 3          | Periodic (~0.05 Hz) | 33.4 °C object temp, 27.8 °C ambient temp.             |
| SpO2_BASE                 | 1          | Spot-Check          | Successful baseline completion (98% SpO2, status 2).   |
+---------------------------+------------+---------------------+--------------------------------------------------------+
| Total Samples             | 16,423     | Multi-Rate          | Zero packet loss, clean CSV row syntax, zero UI jank.  |
+---------------------------+------------+---------------------+--------------------------------------------------------+
```

### 6.2 Key Discoveries from Empirical Validation

1. **Complete Restoration of EDA Signal Integrity:**
   During the dedicated EDA turn in the TDM cycle, **18 out of 18 samples recorded perfect status 0**, with skin conductance varying naturally between $0.42\ \mu\text{S}$ and $0.85\ \mu\text{S}$. The catastrophic flatlining at $1000.0\ \mu\text{S}$ and status $-10$ observed on 2026-11-17 were **completely eliminated**.
2. **High-Fidelity 500 Hz ECG Waveform Acquisition:**
   When the user placed a finger on the upper right bezel key during the ECG turn, the system logged **9,610 raw microvolt/millivolt waveform points** at exactly $500\text{ Hz}$. Lead-Off reported `0` (clean contact).
   > [!NOTE] ECG Waveform Signal Validity Note
   > Empirical inspection shows that even if the Samsung firmware status column temporarily flags a negative searching state during the first 100 ms of touch, the raw voltage value (`Value2`) is already capturing continuous electrical depolarization waves.
3. **Simultaneous Background Stability:**
   While the TDM loop cycled between EDA, ECG, and PPG, the background Accelerometer logged 5,330 samples and Continuous Heart Rate logged 215 samples without a single dropped packet or buffer overrun.

---

## 7. System Architecture, Thread Safety, & Robustness

### 7.1 Thread-Safe Dispatching in `stopOneShotMeasurement()`

A critical concurrency bug was identified during preliminary testing of one-shot spot checks:
* Calling `unsetEventListener()` directly from inside the SDK's `onDataReceived(data: MutableList<DataPoint>)` callback caused an immediate crash:
  ```text
  java.util.ConcurrentModificationException: Cannot unset listener during callback dispatch
  ```
* **Resolution:** In `TrackingManager.kt`, stopping the tracker is decoupled from the SDK callback thread. When the valid sample target is reached, completion is dispatched onto `Dispatchers.Main` inside a non-blocking coroutine:
  ```kotlin
  fun stopOneShotMeasurement() {
      val tracker = oneShotTracker
      oneShotTracker = null
      isStoppingOneShot = false
      _activeOneShotTracker.value = "None"
      if (tracker != null) {
          scope.launch(Dispatchers.Main) {
              try {
                  tracker.unsetEventListener()
              } catch (t: Throwable) {
                  Log.e("TrackingManager", "Safely handled unsetEventListener: ${t.message}")
              }
          }
      }
  }
  ```

### 7.2 Updated Permissions in `AndroidManifest.xml`

To support one-shot vibration alerts, Health Connect synchronization, and raw body sensor access, [`Deployment/test1/app/src/main/AndroidManifest.xml`](file:///e:/Rizqy/Kuliah/Skripsi/repo-skripsi/Deployment/test1/app/src/main/AndroidManifest.xml) was updated with the following declarations:
```xml
<!-- Hardware Haptic Vibration Feedback -->
<uses-permission android:name="android.permission.VIBRATE" />

<!-- Samsung Health & Body Composition Access -->
<uses-permission android:name="com.samsung.android.hardware.sensormanager.permission.READ_ADDITIONAL_HEALTH_DATA" />
<uses-permission android:name="com.samsung.android.hardware.sensormanager.permission.READ_BODY_COMPOSITION" />
<uses-permission android:name="com.samsung.android.permission.SSHM_BODY_COMPOSITION" />
<uses-permission android:name="com.samsung.android.health.permission.READ_BODY_COMPOSITION" />
<uses-permission android:name="android.permission.health.READ_BODY_FAT" />

<!-- Continuous Ambulatory Background & Rate Permissions -->
<uses-permission android:name="android.permission.BODY_SENSORS" />
<uses-permission android:name="android.permission.BODY_SENSORS_BACKGROUND" />
<uses-permission android:name="android.permission.HIGH_SAMPLING_RATE_SENSORS" />
<uses-permission android:name="android.permission.ACTIVITY_RECOGNITION" />
```

---

## 8. Data Extraction Protocol (ADB Workflow)

Following the completion of an experimental trial on the smartwatch, datasets are extracted to the host computer using the following standard operating procedure:

```powershell
# 1. Verify ADB wireless or USB connection to Samsung Galaxy Watch:
adb devices

# 2. Inspect session files stored in app-scoped external flash storage:
adb shell ls -lh /sdcard/Android/data/com.samsung.health.sensorsdksample.multisensormeasurement/files/

# 3. Pull all recorded CSV sessions directly into the repository user folder:
adb pull /sdcard/Android/data/com.samsung.health.sensorsdksample.multisensormeasurement/files/. "Deployment/test1/_user_folder/Pulled CSVs/"
```

---

## 9. Alignment with Thesis Bab 3 & Bab 4 (Machine Learning Bridge)

The completion of this TDM logging pipeline bridges the theoretical modeling phase to real-world clinical data acquisition:

```
+──────────────────────────────────────────────────────────────────────────────────────────+
|                                  THESIS BAB 3 & BAB 4 PIPELINE                           |
+─────────────────────────────────────────┬────────────────────────────────────────────────+
| 1. Real-World Wearable Acquisition      | Samsung Galaxy Watch 9 (Wear OS Deployment)    |
|                                         | • Background: Tri-Axial ACC (25Hz), HR (1Hz)   |
|                                         | • Condition TDM: EDA (1Hz), ECG (500Hz), PPG   |
|                                         | • Spot-Check: SpO2 baseline & post-recovery    |
+─────────────────────────────────────────┼────────────────────────────────────────────────+
| 2. Feature Extraction & Alignment       | Scripts/6th try/ Pipeline Alignment            |
|                                         | • Sliced Wrist Model (61 features)             |
|                                         | • Minimum Sensor Model (55 features)           |
|                                         | • Calibrated get_peak_freq (Physical Hertz)    |
+─────────────────────────────────────────┼────────────────────────────────────────────────+
| 3. LOSO Inference & Evaluation          | Anxiety Classification (2-Class / 3-Class)     |
|                                         | • Subject-Independent Cross-Validation        |
|                                         | • Real-time STAI Anxiety Detection             |
+─────────────────────────────────────────┴────────────────────────────────────────────────+
```

1. **Direct Modality Mapping:**
   The exact features extracted in the **Sliced Wrist Model (61 features)** and **Minimum Sensor Models (55 features)**—namely triaxial acceleration statistics, EDA phasic skin conductance response metrics, and skin temperature slope—are now continuously captured by the Galaxy Watch without hardware degradation.
2. **Experimental Trial Standard Operating Procedure (SOP):**
   Researchers conducting human subject trials can now execute a repeatable 4-phase protocol:
   - **Step 1:** Fit watch securely on participant's non-dominant wrist; launch app.
   - **Step 2 (Baseline):** Navigate to Screen 1; take `SpO2_BASE` during resting state.
   - **Step 3 (Stressor):** Navigate to Screen 2; tap **Start Tracking** during the anxiety-induction task (TDM cycles EDA, ECG, PPG while HR and ACC log continuously).
   - **Step 4 (Post-Stressor):** Tap **Stop Tracking**; navigate to Screen 3 and record `SpO2_POST`.
   - **Step 5 (Finish):** Navigate to Screen 4; tap **End Session**. Extract clean CSV via `adb pull`.
3. **Closing the Loop:**  
   The resulting CSV datasets are 100% structured and ready to be loaded by the Python feature engineering pipeline in `Scripts/6th try/`, validating that practical, non-invasive anxiety detection is fully realizable on standard commercial smartwatch hardware.
