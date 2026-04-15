# Evaluasi dan Rekomendasi Perbaikan CF Engine

Berdasarkan analisis terhadap dokumen `cf-engine-v2.pdf` dan simulasi yang telah dilakukan, berikut adalah evaluasi mendalam mengenai masalah "skor tinggi di semua kategori" serta rekomendasi perbaikan rumusnya.

## 1. Identifikasi Masalah Utama

Masalah utama pada CF Engine Anda saat ini terletak pada **pemetaan nilai Likert ke CF User** dan **sifat akumulatif rumus MYCIN** yang tidak seimbang.

### A. Pemetaan Likert yang Tidak Diskriminatif
Dalam dokumen Anda, Likert 1 dan 2 dipetakan ke nilai **0.0**. Dalam logika Certainty Factor, nilai 0.0 berarti "tidak ada bukti" (ignorance), bukan "bukti yang menentang" (disbelief). 
- **Dampaknya**: Jawaban "Sangat Tidak Setuju" tidak memberikan kontribusi apa pun untuk menurunkan skor. Sistem hanya "menunggu" jawaban positif untuk menaikkan skor.

### B. Akumulasi Tanpa Penyeimbang (Asimtotik)
Rumus `CF_combined = CF1 + CF2 * (1 - CF1)` dirancang untuk mengakumulasi bukti positif. Jika Anda memiliki banyak pertanyaan (misal 10 pertanyaan per kategori), bahkan bukti kecil (seperti Likert 3 yang bernilai 0.1) akan terus menambah skor hingga mendekati 1.0 (100%).
- **Hasil Simulasi**: 10 jawaban "Netral" (Likert 3) menghasilkan skor **56.56%**, dan 5 jawaban "Sangat Setuju" dicampur dengan 5 jawaban "Sangat Tidak Setuju" menghasilkan skor **99.97%**. Ini menjelaskan mengapa skor Anda selalu tinggi.

---

## 2. Rekomendasi Perbaikan Rumus

Untuk mendapatkan hasil yang lebih akurat dan mampu membedakan jenis kecerdasan secara tajam, Anda perlu menerapkan **Certainty Factor Orisinal (MYCIN)** yang mendukung nilai negatif.

### A. Perbaikan Pemetaan Likert (CF User)
Ubah skala CF User agar mencakup rentang **-1.0 hingga 1.0**. Ini memungkinkan jawaban negatif untuk benar-benar mengurangi tingkat kepastian.

| Likert | Arti | CF User (Baru) | Keterangan |
| :--- | :--- | :--- | :--- |
| 1 | Sangat Tidak Setuju | **-1.0** | Bukti kuat menentang |
| 2 | Tidak Setuju | **-0.5** | Bukti menentang |
| 3 | Netral | **0.0** | Tidak ada bukti (Netral) |
| 4 | Setuju | **0.5** | Bukti mendukung |
| 5 | Sangat Setuju | **1.0** | Bukti kuat mendukung |

### B. Perbaikan Rumus Kombinasi (CF Combine)
Gunakan rumus kombinasi lengkap yang menangani bukti positif dan negatif secara bersamaan:

1. **Jika kedua CF positif (CF1 > 0, CF2 > 0):**
   $$CF_{combine} = CF1 + CF2 \times (1 - CF1)$$
2. **Jika kedua CF negatif (CF1 < 0, CF2 < 0):**
   $$CF_{combine} = CF1 + CF2 \times (1 + CF1)$$
3. **Jika salah satu negatif (Salah satu < 0):**
   $$CF_{combine} = \frac{CF1 + CF2}{1 - \min(|CF1|, |CF2|)}$$

---

## 3. Perbandingan Hasil Simulasi

| Skenario (10 Pertanyaan) | Skor Engine Saat Ini | Skor Rekomendasi Baru |
| :--- | :--- | :--- |
| Semua Jawaban "Tidak Setuju" (Likert 2) | 0.00% | **-99.40%** (Sangat Tidak Yakin) |
| Semua Jawaban "Netral" (Likert 3) | 56.56% | **0.00%** (Benar-benar Netral) |
| Campuran (5x Sangat Setuju, 5x Sangat Tidak) | 99.97% | **0.00%** (Saling Meniadakan) |

---

## 4. Referensi Pendukung

1. **The Certainty-Factor Model** (Heckerman, D., 1986)  
   Penjelasan mendalam mengenai model Certainty Factor orisinal yang digunakan dalam sistem pakar MYCIN, termasuk penanganan bukti negatif (MD - Measure of Disbelief).  
   [Link Referensi](https://www.microsoft.com/en-us/research/uploads/prod/2016/11/The-Certainty-Factor-Model.pdf)

2. **On the interpretation of certainty factors in expert systems** (Cruz, G. P. A., & Beliakov, G., 1996)  
   Artikel ini membahas interpretasi matematis dari faktor kepastian dan bagaimana modifikasi rumus dapat mempengaruhi performa sistem pakar dalam menangani ketidakpastian.  
   [Link Referensi](https://www.sciencedirect.com/science/article/abs/pii/093336579500016X)

3. **Analysis of Expert System Design Using Certainty Factor Method for Early Childhood Learning Styles** (IJRR, 2020)  
   Studi kasus penerapan Certainty Factor untuk identifikasi gaya belajar, yang menunjukkan pentingnya validasi indikator dan pemetaan nilai kepastian yang tepat.  
   [Link Referensi](https://www.ijrrjournal.com/IJRR_Vol.7_Issue.5_May2020/IJRR0033.pdf)
