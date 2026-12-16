# Repositori Skripsi — Ringkasan Penelitian Menyeluruh

**Terakhir dikonsolidasikan:** 2026-12-11  
**Proyek:** penelitian kecemasan keadaan (state anxiety) berbasis wearable menggunakan WESAD, reduksi modalitas sensor, pengumpulan data primer, dan implementasi smartwatch.

## Ringkasan eksekutif

Repositori ini berisi jejak penelitian dan implementasi untuk mengadaptasi pembelajaran mesin sinyal fisiologis dari WESAD ke studi wearable primer. Isinya mencakup dataset WESAD dan pipeline fitur hasil fork/referensi, eksperimen prapemrosesan dan pemodelan berturut-turut, sinyal smartwatch primer beserta catatan kuesioner/tugas PEBL, aplikasi pengukuran Android Wear OS/Samsung Health Sensor SDK, artefak model terlatih, dan basis pengetahuan skripsi di Obsidian.

Pertanyaan teknis utamanya adalah apakah himpunan sensor pergelangan tangan kecil yang layak untuk smartwatch dapat ditransfer dari WESAD ke tugas baru. Karya percobaan ke-6 (6th try) final membandingkan tiga modalitas pergelangan tangan (ACC, EDA, TEMP), satu varian rekonstruksi celah ACC, dan tiga kemungkinan kombinasi dua modalitas. Hasil data primer teramati terkuat adalah varian EDA+TEMP (C), khususnya LDA: akurasi jendela 0.603 / akurasi seimbang 0.605 untuk STAI-6 dan 0.565 / 0.564 untuk STAI-20. Ini merupakan hasil eksploratif, bukan kinerja klinis yang tervalidasi.

Hasil tersebut mendukung kemungkinan bahwa ACC pergelangan tangan kurang cocok untuk protokol SCWT terkomputerisasi sambil duduk ini, di mana sebagian partisipan hampir tidak menggerakkan tangan. Protokol stres WESAD berbeda dan dapat menghasilkan pola gerakan yang berbeda. Ini merupakan penjelasan pergeseran domain yang masuk akal, bukan temuan kausal: varian memiliki set fitur berbeda dan dilatih secara terpisah. Diperlukan data yang lebih representatif dan perbandingan protokol terkontrol untuk menguji hipotesis tersebut.

Evaluasi data primer percobaan ke-6 sengaja mempertahankan setiap jendela sah yang termuat dalam fase, termasuk baris yang ditandai belum siap model. ACC PCHIP (B) menaikkan jumlah tanda siap dari 48 menjadi 2,110 dari 2,346 jendela sah, sementara kinerja seluruh jendela berubah sedikit. Ini mendukung kesimpulan praktis bahwa rekonstruksi celah ACC artifisial tidak meningkatkan skor saat ini secara material; ini tidak membuktikan interpolasi tidak akan pernah membantu atau menetapkan kinerja pada input yang hanya bersih. Perhitungan akurasi khusus jendela siap bukan bagian dari analisis skripsi final.

Pada evaluasi suara mayoritas fase-partisipan varian C, hasil LDA terbaik adalah akurasi 0.722 / akurasi seimbang 0.731 untuk STAI-6 dan 0.667 / 0.688 untuk STAI-20. Setiap target memiliki 36 unit fase-partisipan dari 12 orang (tiga fase per orang), sehingga ini merupakan observasi berulang, bukan 36 partisipan independen.

## Tujuan penelitian dan data

- **Data pelatihan sumber:** WESAD, dengan sinyal fisiologis dada dan pergelangan tangan serta label protokol. Eksperimen smartwatch terpenggal mempertahankan ACC, EDA, dan TEMP pergelangan tangan; pelatihan model menggunakan 15 subjek WESAD yang tersedia.
- **Studi primer:** sinyal wearable yang dikumpulkan selama Stroop Color-Word Test (SCWT) terkomputerisasi milik pengguna, bersama ekspor kuesioner/tugas PEBL dan pengukuran STAI pra/pasca. Kohort evaluasi yang dianalisis berjumlah 14 partisipan; 12 di antaranya dimasukkan dalam metrik akurasi.
- **Kuesioner/label:** target 2 kelas final didasarkan pada perubahan STAI partisipan. Fase 1 menggunakan STAI pra; fase 2 dan 3 menggunakan label pasca dibanding pra. STAI-6 dan STAI-20 dievaluasi secara terpisah. Label tingkat partisipan ini dilekatkan pada banyak jendela yang tumpang tindih, sehingga bukan anotasi independen per jendela.
- **Deployment:** `Deployment/test1` adalah aplikasi pengukuran Android/Wear OS yang dibangun di sekitar Samsung Health Sensor SDK. Aplikasi ini mencatat pengukuran wearable serta penanda tugas/fase ke CSV. Notebook pemrosesan data primer mengonsumsi data sensor yang diekspor; ini merupakan prototipe pengumpulan data dan deployment, bukan bukti model waktu-nyata yang tervalidasi klinis.

## Peta repositori

| Area | Peran |
| --- | --- |
| `WESAD/` | Berkas dataset WESAD sumber yang digunakan untuk pengembangan model. |
| `_forked/` | Kode fork referensi/hulu dan definisi fitur yang digunakan untuk penyelarasan dan perbandingan. |
| `Scripts/` | Eksperimen historis, ekstraksi data, analisis sinyal, notebook pelatihan dan pemrosesan data primer, serta kode pembantu bersama. |
| `Data/` | Data WESAD/primer mentah dan turunan, ekspor PEBL, sinyal tersinkronisasi/direkonstruksi/difilter, fitur jendela, hasil inferensi, dan tabel evaluasi. |
| `Models/` | Paket model/scaler terserialisasi dan ringkasan pelatihan/LOSO. Direktori khusus varian memisahkan versi model. |
| `Deployment/test1/` | Sumber aplikasi Android Wear OS/Samsung Health Sensor SDK dan konfigurasi build. |
| `PDF/` | Proposal skripsi dan dokumen penelitian pendukung. |
| `_Obsidian Notes/` | Catatan penelitian, metodologi, inventaris data/model, riwayat pipeline, dan ringkasan terkonsolidasi ini. |
| `Scripts/6th try/fb_code/` | Fungsi pembantu sinyal dan fitur turunan fork bersama yang digunakan oleh notebook penelitian. |

README tingkat atas menjelaskan tata letak prapemrosesan WESAD yang lebih awal dan generik. Untuk eksekusi data primer dan percobaan ke-6 saat ini, gunakan notebook dan jalur artefak yang tercantum di bawah, alih-alih mengasumsikan jalur README lama menggambarkan pipeline terbaru.

## Skrip percobaan ke-6: fungsi folder

`Scripts/6th try/` berisi alur kerja pemodelan WESAD-ke-data-primer yang dikembangkan serta eksplorasi pendukung:

- `extract_primary_data.ipynb` menyusun/mengekspor data sensor primer untuk analisis hilir.
- `wesad_data_preview.ipynb` dan `primary_data_processing/0_primary_data_preview.ipynb` memeriksa sinyal sumber dan sinyal primer.
- `analyze_sensor_modality_weight.ipynb` mengeksplorasi kontribusi modalitas/kepentingan fitur.
- `reconstruct_signal_gap.ipynb`, `reconstruct_signal_gaps_options.ipynb`, dan `primary_data_processing/2_0_reconstruct_methods.ipynb` membandingkan metode rekonstruksi kandidat; ini merupakan eksplorasi metode, berbeda dari konfigurasi pipeline yang dipilih.
- `primary_data_processing/1_fs_sync.ipynb` menggabungkan ekspor CSV mentah seorang partisipan, mempertahankan ACC/EDA/TEMP serta penanda fase/tugas, dan merekonstruksi stempel waktu nominal 25 Hz di dalam callback ACC yang dibatch HAL. Ini adalah penguraian stempel waktu untuk ACC primer; ini bukan operasi yang sama dengan resampling setiap kanal dalam pelatihan WESAD.
- `2class/` menyimpan jalur pelatihan WESAD dua kelas: modalitas penuh, modalitas pergelangan tangan terpenggal, dan pasangan modalitas minimum. `3class/` menyimpan eksperimen pelatihan STAI tiga kelas.
- `primary_data_processing/2a`–`2e` membuat varian sinyal, merekonstruksi celah terpilih, menerapkan penyaringan, menyimpan sinyal, dan mempratinjau hasil. A adalah baseline tiga modalitas; B tambahan merekonstruksi ACC; C/D/E mewakili EDA+TEMP, ACC+TEMP, dan ACC+EDA.
- `3a`–`3e` mengekstrak fitur jendela 60 detik dengan loncatan 6 detik, menghasilkan jendela yang sangat tumpang tindih, dan mempertahankan metadata kualitas sinyal/kesiapan.
- `4a`–`4e` memilih skema fitur pasangan/model, mengimputasi fitur numerik tidak hingga sebagai nol bila diperlukan untuk kompatibilitas model, dan menstandarkan dengan scaler yang terkait dengan model terlatih yang sesuai.
- `5a`–`5e` menerapkan paket model/scaler tersimpan ke jendela primer dan menyimpan prediksi per jendela serta ringkasannya.
- `6a`–`6e` melekatkan ground truth STAI yang sesuai fase, menegakkan keterkandungan fase, mematuhi pengecualian partisipan, dan membuat keluaran tingkat jendela, fase-partisipan, per-subjek, makro-subjek gaya Skema B, matriks konfusi, dan laporan.
- `7_conclusions_n_findings.ipynb` membaca artefak evaluasi/pelatihan tersimpan dan mereproduksi hitungan lintas varian serta tabel ringkasan tanpa pelatihan ulang atau melakukan evaluasi khusus jendela siap.
- `watch_windowing.py` mengimplementasikan ekstraksi fitur jendela waktu pergelangan tangan yang dapat digunakan kembali oleh pipeline primer.

### Resampling WESAD dan pelatihan fitur/model

Notebook pelatihan WESAD membedakan frekuensi sensor mentah asli dari frekuensi perangkat target dan menggunakan resampling polifase (`resample_poly`) ketika laju berbeda. Pada run TEMP terpenggal 1/30 Hz final, laju sumber dan target adalah:

| Sinyal pergelangan tangan | Laju sumber WESAD | Laju target pelatihan | Resampling |
| --- | ---: | ---: | --- |
| ACC | 32 Hz | 32 Hz | Tidak ada; sudah pada laju target |
| EDA | 4 Hz | 1 Hz | Downsampling polifase |
| TEMP | 4 Hz | tepat `Fraction(1, 30)` Hz | Downsampling polifase |

Menggunakan `Fraction(1, 30)` mempertahankan laju rasional yang eksak. EDA WESAD difilter low-pass pada 0.4 Hz, lalu distandarkan untuk dekomposisi tonik/fasik. ACC difilter FIR dan digunakan untuk fitur domain waktu dan spektral, termasuk subjendela bersarang 5 detik yang digeser 0.25 detik. TEMP menyumbang statistik dasar, rentang dinamis, dan kemiringan; TEMP tidak diberi filter low-pass fisiologis tambahan.

Notebook pelatihan 2 kelas mem-parsing nilai STAI dan waktu peristiwa protokol, melekatkan label relatif-baseline ke jendela yang termuat dalam kondisi, mengekstrak fitur, dan menjalankan:

1. **Skema A:** pembagian jendela acak naif. Karena jendela bertetangga sangat tumpang tindih, ini dapat menempatkan observasi yang nyaris duplikat ke kedua partisi latih dan uji serta menghasilkan skor yang terlalu optimistis.
2. **Skema B:** evaluasi leave-one-subject-out (LOSO). Setiap lipatan menahan satu subjek, memberikan validasi WESAD yang lebih bermakna dan independen-subjek.

Artefak terserialisasi memasangkan estimator dengan scaler terpasang dan daftar fitur terurutnya. Standardisasi dan inferensi data primer harus menggunakan paket yang cocok; menggunakan scaler yang dilatih untuk skema fitur/modalitas/laju berbeda tidak valid.

### Pipeline sinyal dan fitur data primer

Notebook data primer menerapkan urutan ini pada ekspor smartwatch. Operasi ini berbeda dari resampling pelatihan WESAD: khususnya, TEMP diinterpolasi secara linear pada data primer, sedangkan TEMP WESAD di-resampling dengan `resample_poly`.

1. **Gabungkan dan uraikan stempel waktu:** `1_fs_sync.ipynb` menggabungkan CSV setiap partisipan dan mempertahankan sensor serta penanda tugas/fase. Callback ACC yang dibatch HAL dideteksi ketika stempel waktu kedatangan yang berdekatan berbeda lebih dari **500 ms**. Sampel yang ada dalam setiap batch diberi stempel waktu nominal **25 Hz**, berjarak **40 ms**. Ini memperbaiki stempel waktu; ini tidak menghasilkan pengukuran ACC baru.
2. **Rekonstruksi EDA:** semua varian menempatkan EDA primer pada grid **1 Hz** menggunakan `PchipInterpolator` SciPy. Stempel waktu duplikat dirata-ratakan terlebih dahulu. Grid dimulai pada observasi EDA valid pertama dan berakhir pada titik grid terakhir dalam interval teramati, sehingga tidak ada ekstrapolasi titik akhir. PCHIP mempertahankan bentuk dan mengurangi risiko lonjakan dibandingkan interpolasi kubik tanpa kendala, tetapi nilai yang disisipkan tetap merupakan estimasi, bukan fisiologi terukur. `TDM_GAP_THRESHOLD_S = 2.5` menandai interval EDA panjang pada pratinjau; ini **tidak** menjadi gerbang apakah PCHIP diterapkan—grid dibangun melintasi interval teramati.
3. **Selaraskan TEMP:** ketika TEMP menjadi bagian varian, setiap kanal suhu yang tersedia diinterpolasi linear dengan `numpy.interp` ke grid **1/30 Hz** (satu sampel setiap **30 detik**). Karena TEMP primer kira-kira satu observasi per 60 detik, ini menyisipkan titik tengah di antara observasi tipikal. Ini dapat memberikan dua sampel grid dalam jendela 60 detik, tetapi tidak menambah informasi fisiologis independen. Grid dibatasi oleh observasi dan tidak melakukan ekstrapolasi.
4. **Tangani celah ACC menurut varian:** A mempertahankan sampel dan celah ACC yang ada. B menginterpolasi setiap sumbu ACC dengan PCHIP ke grid **25 Hz** reguler. `ACC_GAP_THRESHOLD_S = 0.06` digunakan untuk audit celah/kesiapan, bukan sebagai kondisi untuk menginterpolasi secara selektif hanya celah tertentu. C, D, dan E menggunakan jalur ACC teramati gaya A ketika ACC disertakan; C tidak menggunakan ACC.

#### Pengaturan filter data primer yang tepat

| Sinyal | Filter dan pengaturan | Laju sampling yang digunakan | Urutan operasi |
| --- | --- | ---: | --- |
| EDA | Butterworth low-pass, cutoff **0.4 Hz**, orde **6** | 1 Hz | Setelah rekonstruksi EDA; lalu distandarkan dan didekomposisi menjadi SCR (fasik) dan SCL (tonik) oleh NeuroKit |
| Sumbu ACC | FIR low-pass, cutoff **0.4 Hz**, **64 tap** | 25 Hz | Setelah rekonstruksi pada B; selain itu diterapkan pada sampel ACC teramati selagi celah masih ada |
| TEMP | Tidak ada filter low-pass tambahan | grid 1/30 Hz | Interpolasi linear saja |

Helper FIR bersama membangun koefisien dengan `firwin` SciPy (yang secara default memakai jendela Hamming) dan menerapkan filter dengan `lfilter`. Helper Butterworth juga memakai `lfilter`, bukan `filtfilt` fase-nol; oleh karena itu penyaringan bersifat kausal dan dapat menghasilkan transien awal. Pemanggilan pelatihan ACC WESAD menggunakan laju default helper **32 Hz**, sedangkan ACC primer secara eksplisit menggunakan **25 Hz**. Keduanya berbagi cutoff dan jumlah tap nominal, tetapi laju sampling yang berbeda berarti respons filter diskretnya tidak persis identik. TEMP tidak difilter pada kedua jalur.

5. **Jendelakan dan ekstrak fitur:** `3a`–`3e` membuat **jendela 60 detik setiap 6 detik**, sehingga jendela bertetangga tumpang tindih secara substansial. Fitur ACC merangkum sumbu dan akselerasi neto, integral absolut dan frekuensi puncak, plus subjendela 5 detik yang dimajukan **0.25 detik**. Sebuah subjendela dihitung tercakup secara reguler ketika jumlah sampel ACC mendekati yang diharapkan dan tidak ada celah antar-sampel di atas **0.06 detik**. Fitur EDA mencakup statistik EDA/SCR/SCL, kemiringan, dan rentang dinamis; fitur TEMP mencakup statistik ringkasan, kemiringan, dan rentang dinamis.
6. **Standarkan dan pertahankan indikator kualitas:** `4a`–`4e` memilih skema fitur terurut persis setiap model, mengganti fitur numerik tidak hingga dengan nol bila diperlukan untuk kompatibilitas model, dan menerapkan scaler yang dipasangkan dengan model terlatih tersebut. Tanda `model_ready` mencatat kelengkapan fitur dan status celah ACC; ini tidak mencegah prediksi.
7. **Prediksi dan evaluasi:** `5a`–`5e` menerapkan model WESAD tersimpan ke jendela primer. `6a`–`6e` melekatkan label STAI PEBL yang sesuai fase: Fase 1 menggunakan STAI pra; Fase 2 dan 3 menggunakan perubahan pasca dibanding pra. Jendela yang melintasi batas fase dihapus. `EXCLUDED_PARTICIPANTS` mempertahankan `dionisiuspa` dan `risangd` dalam keluaran audit tetapi mengecualikan mereka dari metrik kinerja. Baik STAI-6 maupun STAI-20 dievaluasi.

Evaluasi final mencakup setiap jendela sah, termasuk baris yang ditandai belum siap model. Ini bukan skor khusus jendela siap. Untuk perbandingan A–E final, setiap varian memiliki 3,033 kandidat; 2,720 termuat dalam fase, 374 jendela EDA tidak valid dikecualikan, dan 2,346 jendela dari 12 partisipan dinilai.

Untuk detail implementasi tingkat notebook, lihat `primary_data_processing/1_fs_sync.ipynb`, `2a_reconstruct_n_filter_acc_filt.ipynb`, `2b_reconstruct_n_filter_acc_pchip.ipynb`, `3a_windowing.ipynb`, `watch_windowing.py`, dan `2class/Sliced_sensor_modals/stai_2class_fs_sync_sliced_sensor_temp_1_30.ipynb`.

## Hasil data primer final

Setiap varian memiliki 3,033 jendela kandidat. Penyaringan fase ketat mempertahankan 2,720 jendela; mengecualikan 374 jendela EDA tidak valid menyisakan **2,346 jendela yang dinilai dari 12 partisipan**. `dionisiuspa` dan `risangd` tetap berada dalam audit tetapi bukan dalam kohort metrik. Run metrik menilai setiap jendela sah terlepas dari `model_ready`.

| Varian | Modalitas terpilih / perubahan | Siap di antara jendela yang dinilai | Akurasi jendela STAI-6 terbaik (akurasi seimbang) | Akurasi jendela STAI-20 terbaik (akurasi seimbang) |
| --- | --- | ---: | --- | --- |
| A | ACC + EDA + TEMP; baseline | 48 / 2,346 | 0.532 KNN (0.500; kelas konstan) | 0.529 RBF SVM (0.500; kelas konstan) |
| B | ACC + EDA + TEMP; celah ACC direkonstruksi dengan PCHIP | 2,110 / 2,346 | 0.532 KNN (0.500; kelas konstan) | 0.529 RBF SVM (0.500; kelas konstan) |
| C | EDA + TEMP | 2,110 / 2,346 | 0.603 LDA (0.605) | 0.565 LDA (0.564) |
| D | ACC + TEMP | 118 / 2,346 | 0.532 KNN (0.500; kelas konstan); seimbang terbaik 0.503 XGBoost | 0.531 XGBoost (0.506) |
| E | ACC + EDA | 54 / 2,346 | 0.544 Random Forest (0.521) | 0.545 XGBoost (0.537) |

Perbedaan skor B vs A dapat diabaikan meskipun kesiapan naik tajam. Oleh karena itu, untuk pengaturan evaluasi ini, penambahan sampel celah ACC artifisial tidak meningkatkan skor model seluruh jendela secara material. Ini bukan uji kinerja jendela bersih dan tidak menetapkan bahwa semua rekonstruksi sinyal tidak berguna.

C adalah hasil berpasangan terkuat. Peningkatan relatifnya konsisten dengan hipotesis bahwa ACC tidak membantu atau tidak cocok secara domain untuk pengaturan SCWT duduk. Namun, setiap pasangan memiliki model terlatihnya sendiri, sehingga ini bukan ablasi ACC yang terkontrol sempurna. Lebih penting lagi, konteks pengumpulan WESAD berbasis TSST berbeda dari SCWT terkomputerisasi sambil duduk; tanda gerakan, intensitas protokol, label, dan populasi semuanya dapat bergeser. Data mendukung penyelidikan ketidakcocokan ini, bukan klaim bahwa hal itu menyebabkan hasilnya. Partisipan yang melaporkan tidak ada kenaikan STAI juga merupakan observasi yang sah; paparan tugas tidak menjamin kenaikan subjektif.

Ukuran sampel tingkat jendela bukan jumlah partisipan: 2,346 catatan berasal dari 12 partisipan dan tumpang tindih setiap 6 detik. Ringkasan fase-partisipan hanya menyediakan 36 unit per target dan masih mengulang observasi dalam satu orang. Akurasi seimbang dan keluaran tingkat subjek harus menyertai akurasi mentah, terutama karena beberapa model hanya memprediksi satu kelas.

Keputusan final studi adalah **tidak** menghitung metrik akurasi baru yang dibatasi pada jendela siap. Catat hal itu secara eksplisit saat menyajikan keluaran yang ada: keluaran tersebut adalah hasil semua jendela sah dengan kesiapan sebagai tanda kualitas.

## Kesimpulan penelitian

### Didukung oleh bukti repositori

- Target prapemrosesan TEMP final adalah 1/30 Hz dan stempel waktu TEMP primer yang direkonstruksi mengikuti interval 30,000 ms.
- Rekonstruksi PCHIP meningkatkan cakupan siap model pada B relatif terhadap A; tabel skor seluruh jendela berubah sedikit.
- EDA+TEMP (C) memiliki skor teramati lebih tinggi daripada varian lain dalam tabel data primer tersimpan.
- Kohort data primer yang dievaluasi kecil (12 partisipan yang disertakan) dan label merupakan respons STAI tingkat partisipan yang dipetakan ke fase/jendela.
- Jalur data deployment melibatkan pengumpulan terjadwal/TDM dan pembatchingan callback ACC, yang keduanya memperumit kelengkapan temporal dan penyelarasan.

### Interpretasi masuk akal tetapi belum terbukti

- Perbedaan TSST versus SCWT, postur duduk, dan gerakan tangan rendah dapat menggeser fitur ACC menjauh dari distribusi WESAD.
- Pengalaman yang kurang menegangkan bagi sebagian partisipan dapat membantu menjelaskan tidak adanya perubahan STAI positif, tetapi ini bergantung pada respons subjektif individu.
- Hasil C yang lebih kuat mungkin berarti ACC menyumbang noise dalam konteks ini, tetapi perubahan model terlatih/set fitur dan kohort kecil mencegah atribusi kausal.

### Keterbatasan studi

- Jumlah partisipan primer kecil, jendela tumpang tindih berulang, target laporan diri subjektif, dan kemungkinan ketidaksepakatan STAI-6/STAI-20.
- Pergeseran domain antara WESAD dan partisipan primer, tugas, postur, penempatan sensor/hardware, dan jadwal akuisisi.
- Metrik gabungan mencakup jendela yang ditandai belum siap model; fitur yang diimputasi nol dapat memengaruhi prediksi.
- Validasi jendela acak Skema A dapat membocorkan jendela tumpang tindih antara latih/uji. LOSO lebih tepat untuk generalisasi model, tetapi validasi eksternal data primer tetap terbatas.
- Interpolasi PCHIP dan linear mengisi nilai secara matematis; keduanya tidak dapat memulihkan fisiologi yang tidak teramati atau menjamin sinyal yang genuine.

## Arah studi lanjutan yang direkomendasikan

1. Kumpulkan sinyal kontinu dari sensor terpilih, atau kurangi jumlah sensor simultan agar penjadwalan TDM tidak diperlukan, jika SDK perangkat, baterai, dan kebutuhan studi memungkinkan.
2. Bandingkan SCWT dengan protokol bergaya TSST dalam desain terkontrol yang disetujui secara etis; standarkan dan catat postur, gerakan tangan, peristiwa tugas, dan waktu STAI.
3. Rekrut lebih banyak partisipan, pertahankan evaluasi yang terpisah-partisipan, dan laporkan ketidakpastian pada tingkat partisipan.
4. Validasi penempatan sensor/sampling perangkat dan cakupan sinyal secara prospektif; perlakukan kesiapan, data hilang, dan asal-usul interpolasi sebagai metadata kualitas data yang eksplisit.
5. Hindari menafsirkan prediksi wearable sebagai diagnosis kecemasan klinis tanpa kerangka validasi serta keselamatan/etika yang dirancang terpisah.

## Berkas dan catatan kunci

- Alur kerja percobaan ke-6: `Scripts/6th try/primary_data_processing/`
- Model WESAD dua kelas modalitas penuh: `Scripts/6th try/2class/stai_2class_fs_sync.ipynb`
- Model sensor terpenggal WESAD, TEMP 1/30 Hz: `Scripts/6th try/2class/Sliced_sensor_modals/stai_2class_fs_sync_sliced_sensor_temp_1_30.ipynb`
- Varian model berpasangan TEMP 1/30 Hz WESAD: `Scripts/6th try/2class/Minimum_sensor_modals/stai_2class_fs_sync_minimum_sensor_{c,d,e}_*_1_30.ipynb`
- Ekstraksi fitur primer yang dapat digunakan kembali: `Scripts/6th try/primary_data_processing/watch_windowing.py`
- Pemeriksaan A–E final yang dapat direproduksi: `Scripts/6th try/primary_data_processing/7_conclusions_n_findings.ipynb`
- Folder keluaran evaluasi A–E: `Data/Primary Data/Evaluation/{TEMP_1_30,ACC_PCHIP_TEMP_1_30,C_EDA_TEMP_1_30,D_ACC_TEMP_1_30,E_ACC_EDA_1_30}/`
- Temuan bertanggal final: `Research Notes/2026-12-11 Research Note.md`
- Peta repositori/data/model: `MOC - Skripsi Repository.md`, `Scripts & Implementation/Data Artefacts Overview.md`, dan `Scripts & Implementation/Machine Learning Models & Evaluation.md`

## Catatan tentang interpretasi

Ringkasan ini adalah sintesis penelitian atas repositori dan keluaran notebook saat ini, bukan penilaian klinis atau analisis kausal independen. Perlakukan hasil model sebagai bukti akademik eksploratif dan pertahankan pembedaan antara pengukuran, nilai terinterpolasi, prediksi model, dan label kuesioner subjektif.
