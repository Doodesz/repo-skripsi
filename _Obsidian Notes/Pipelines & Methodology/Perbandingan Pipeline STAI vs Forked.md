---
tags:
  - skripsi/komparasi
  - skripsi/metodologi
  - feature-engineering
  - dataset/wesad
aliases:
  - Perbandingan Pipeline STAI vs Forked
  - STAI vs Forked Comparison
  - Komparasi Pipeline
---
# Perbandingan Pipeline STAI vs Forked

> **Indeks Vault:** [[MOC - Skripsi Repository]]  
> **Catatan Terkait:** [[2026-10-06 Research Note]], [[Pipeline STAI User (v2_stai)]], [[Pipeline Forked (WESAD Protocol)]], [[Model Output Specs 6th Try 2-Class]], [[Model Output Specs 6th Try 3-Class]]

Catatan analisis perbedaan mendasar arsitektur ekstraksi fitur, pelabelan, segmentasi jendela, dan format data antara pipeline kuesioner mandiri STAI dengan kode referensi upstream (`_forked/fb_code/feature_extraction.py`).

---

## 1. Tabel Komparasi Fitur & Pipeline

| Aspek Komparasi                           | Repositori Referensi `_forked` (Alkurdi)                                                                                       | Pipeline STAI Pengguna (6th Try)                                                                                                                                 |
| :---------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Definisi Ground Truth**                 | **Kondisi Protokol Eksperimen WESAD**<br>• Baseline (1)<br>• Stress / TSST (2)<br>• Amusement (0)                              | **Peningkatan Respons Mandiri STAI**<br>• 2-Class: $\Delta_{\text{sum}} > 0$ (Anxiety Increased)<br>• 3-Class: $\Delta_{\text{norm}} > 1/24$ (Anxiety Increased) |
| **Sifat Anotasi**                         | Objektif eksperimental (stimulus terjadwal laboratorium).                                                                      | Subjektif psikologis relatif terhadap baseline individu.                                                                                                         |
| **Durasi Jendela (*Window Length*)**      | 60 detik ($42.000$ sampel pada $700\text{ Hz}$).                                                                               | 60 detik ($42.000$ sampel pada $700\text{ Hz}$).                                                                                                                 |
| **Pergeseran Jendela (*Stride / Shift*)** | **60 detik (Non-overlapping / Tumbling Window)**.<br>Tidak ada overlap antar-jendela berturutan.                               | **6 detik (Sliding Window dengan overlap 90%)**.<br>Menghasilkan sampel representatif per kondisi afektif.                                                       |
| **Penyaringan Batas Waktu (*Filtering*)** | Mengelompokkan seluruh sinyal berdasarkan label protokol mentah via `.groupby('label')`, lalu memotong jendela pada tiap grup. | **Strict Temporal Enclosure**.<br>Jendela wajib 100% berada dalam rentang kondisi bertarget dengan respons STAI valid. Jendela perbatasan dibuang (*dropped*).   |
| **Dimensi Fitur Prediktif ($X$)**         | 120 fitur fisiologis.                                                                                                          | **155 fitur prediktif** (119 fitur dasar + 36 fitur kinetik sub-jendela akselerometer 5s/0.25s).                                                                 |
| **Format Kolom Target**                   | **One-Hot Encoded (3 Kolom)**:<br>`['0', '1', '2']`                                                                            | **Kolom Numerik Tunggal**:<br>`anxiety_label` (0/1 pada 2-class, 0/1/2 pada 3-class)                                                                             |
| **Metadata Pelacak Jendela**              | *Hanya kolom `subject`* saat file digabung.                                                                                    | **12 Kolom Metadata Pelacak**:<br>`subject_id`, `condition`, `window_start_seconds`, `window_end_seconds`, `condition_stai_sum`, `baseline_stai_sum`, dll.       |
| **Format Berkas Output**                  | CSV tabular (`S{id}_feats.csv`).                                                                                               | Serialized Pickle (`S{id}_stai_*.pkl`), menjaga native dtypes.                                                                                                   |
| **Jumlah Jendela per Subjek**             | **~37–40 jendela** per subjek (total 577 jendela kohort).                                                                      | **257–289 jendela** per subjek (total 4.095 jendela kohort).                                                                                                     |

---

## 2. Implikasi Metodologis

1. **Inkompatibilitas Skor Evaluasi Head-to-Head:**
   Metrik performa model antara kedua pipeline tidak dapat dibandingkan langsung secara angka nominal karena targetnya berbeda secara konseptual:
   - Pipeline forked mengevaluasi: *"Apakah sinyal ini berasal dari subjek yang sedang diintervensi stres TSST?"*
   - Pipeline STAI mengevaluasi: *"Apakah subjek secara sadar merasakan kecemasan subjektif di atas baseline-nya?"*

2. **Dampak Pergeseran Jendela (Sliding Window 6s):**
   Overlap 90% meningkatkan jumlah sampel observasi, namun menghasilkan autokorelasi temporal tinggi antar-jendela berturutan. Evaluasi model klasifikasi wajib menggunakan skema pengelompokan berdasarkan subjek (**Leave-One-Subject-Out / LOSO**) guna mencegah kebocoran data (*data leakage*).

---

## 3. Alasan Adaptasi dari Pipeline Alkurdi (`_forked`)

1. **Agregasi Sub-Jendela ACC (5s / 0.25s → `mean` & `std`, bukan 60s langsung):**
   - `_forked` menghitung `abs_integral` dan `peak_freq` langsung pada jendela penuh 60 detik, yang mengaburkan ledakan gerakan singkat (*fidgeting*, perubahan postur, gestur) menjadi satu nilai rata-rata.
   - Pipeline STAI mengembalikan skema sub-jendela **5 detik dengan pergeseran 0.25 detik** (221 sub-jendela per jendela 60s) sesuai literatur asli WESAD (Schmidt et al., 2018), lalu mengambil `mean` dan `std` lintas sub-jendela (+36 fitur) untuk menangkap intensitas sekaligus variabilitas gerakan dalam satu menit.
2. **Pergeseran Jendela 6 Detik (90% Overlap, bukan Tumbling 60s):**
   - Memperbanyak jumlah sampel per subjek (~257–289 jendela vs. ~37–40 jendela) agar model memiliki data latih yang memadai, dengan syarat wajib evaluasi berbasis **LOSO** untuk mencegah kebocoran temporal.
3. **Strict Temporal Enclosure (bukan `.groupby('label')`):**
   - Menjamin setiap jendela 60 detik berada 100% di dalam satu kondisi yang memiliki skor STAI valid sehingga tidak ada jendela perbatasan yang tercampur labelnya.
4. **Target Pelabelan Berbasis STAI (`anxiety_label`):**
   - Mengubah target dari sekadar kondisi eksperimen (Baseline/TSST/Amusement) menjadi perubahan kecemasan subjektif relatif terhadap baseline individu.
5. **12 Kolom Metadata Pelacak & Format Pickle:**
   - Menjaga keterlacakan (`subject_id`, `condition`, rentang waktu, dan skor STAI) serta tipe data asli untuk kebutuhan evaluasi LOSO dan analisis error.

---

## 4. Rate-Aware Filtering & Primary ACC Gap Caveat

- `filterSignalFIR` in `Scripts/6th try/fb_code/utils.py` now accepts an optional sampling-rate argument (`fs`). Its default remains 32 Hz to preserve existing WESAD callers; the primary-data preprocessing notebook passes 25 Hz after validating the measured median ACC interval.
- The EDA Butterworth helper accepts an explicit `fs` argument. The primary-data notebook reconstructs EDA at 1 Hz and filters with `fs=1`, so the fixed ACC rate in `utils.fs_dict` does not apply to that EDA call.
- Primary ACC timestamps have a 40 ms median interval, but include 575 intervals over 60 ms and 8 over 1 s across 14 subjects (largest 6.67 s). Estimated missing samples are about 0.7% overall; a gap-overlap check shows 16.5% of nominal 5 s ACC subwindows touch at least one >60 ms gap. These are quality indicators, not direct model-performance measurements.
- A separate whole-recording audit counts 12,119/75,542 unique 5 s windows (16.04%) overlapping a >60 ms gap. This differs from 16.5% above because the earlier count enumerates subwindows inside every overlapping 60 s model window, repeating physical intervals across overlapping model windows; neither percentage is a model-performance result. See [[validate_pd_signal.ipynb]] for the audit.
- Do **not** fill ACC gaps wholesale with EDA-style PCHIP: interpolation across motion dropouts can fabricate or suppress movement. Instead, assess timestamp-aware filtering/segmentation and window-quality exclusions against feature and inference sensitivity. Long gaps may affect ACC subwindow `std`, absolute integral, and peak frequency, but their effect on final predictions has not yet been quantified.
- Zero missing/non-finite ACC feature cells in the regenerated WESAD pickles does not imply gap-free primary ACC. The pickles contain window features, not raw primary streams. The STAI extractor drops sparse outer-join ACC rows before sample-count-based subwindowing; it does not detect or compensate for genuine timestamp gaps, which could make samples across a dropout appear adjacent if that logic is used on gapped data.
- The 25 Hz FIR parameter fixes the filter design rate only. WESAD model feature extraction is configured for 32 Hz, so direct primary-data inference also requires consistent ACC resampling or rate-aware feature extraction and validation.
- Detailed measurements and caveats: [[2026-12-10 Research Note]].

---

## 5. Primary-Data Transfer Evaluation

The primary-data STAI experiment applies saved WESAD models to primary-data features; it does not retrain the models or perform primary-data LOSO validation. Its window-level and participant-phase scores are therefore a transfer diagnostic, not directly comparable to the WESAD benchmark results above.

The first evaluation also has a major input-quality limitation: 2,344 of 2,346 metric windows are flagged feature-incomplete, and predictions are still made after non-finite features are zero-filled. Do not treat those metrics as confirmed model transfer performance; see [[2026-12-11 Research Note]] and [[2026-12-11 Primary Data STAI Evaluation Outputs]].

---

## 6. Tautan Terkait
- Katalog 155 fitur fisiologis: [[Katalog Fitur Fisiologis]]
- Catatan pipeline STAI: [[Pipeline STAI User (v2_stai)]]
- Catatan pipeline protokol: [[Pipeline Forked (WESAD Protocol)]]
- Catatan temuan metodologis: [[2026-10-06 Research Note]]
- Spesifikasi model: [[Model Output Specs 6th Try 2-Class]], [[Model Output Specs 6th Try 3-Class]]
- Evaluasi model: [[Machine Learning Models & Evaluation]]
- Peta konsep utama: [[MOC - Skripsi Repository]]
