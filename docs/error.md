# HASIL DAN PEMBAHASAN

## 4.1 Implementasi Certainty Factor Engine

Implementasi *Certainty Factor* (CF) *engine* dalam sistem ini mengalkulasi tingkat kepastian setiap tipe kecerdasan berdasarkan 86 butir pertanyaan berskala Likert (1–5). Sebagai ilustrasi, perhitungan tipe kecerdasan Linguistik (TK01) dengan 10 indikator disajikan pada Tabel 4.

**Tabel 4.** Perhitungan manual Certainty Factor untuk TK01 (Linguistik)

| Kode | CF Rules | Skala Likert | CF User | CF Evidence | CF Combined |
|:----:|:--------:|:------------:|:-------:|:-----------:|:-----------:|
| E01  | 0.8      | 5            | 1.0     | 0.8         | 0.8         |
| E02  | 0.6      | 5            | 1.0     | 0.6         | 0.92        |
| E03  | 0.6      | 4            | 0.5     | 0.3         | 0.944       |
| E04  | 0.8      | 5            | 1.0     | 0.8         | 0.9888      |
| E05  | 0.6      | 4            | 0.5     | 0.3         | 0.99216     |
| E06  | 0.4      | 3            | 0.0     | 0.0         | 0.99216     |
| E07  | 0.4      | 3            | 0.0     | 0.0         | 0.99216     |
| E08  | 0.6      | 4            | 0.5     | 0.3         | 0.994752    |
| E09  | 0.4      | 3            | 0.0     | 0.0         | 0.994752    |
| E10  | 0.8      | 5            | 1.0     | 0.8         | 0.9989504   |

Proses inferensi CF melibatkan tiga tahap utama: (1) konversi jawaban Likert ke nilai CF pengguna menggunakan pemetaan konservatif (Likert 1-3 → 0.0, Likert 4 → 0.5, Likert 5 → 1.0), (2) perhitungan CF *evidence* sebagai perkalian CF rule dan CF user (*CF_evidence* = *CF_rule* × *CF_user*), dan (3) kombinasi CF secara sekuensial menggunakan formula *CF_combined* = *CF*₁ + *CF*₂ × (1 − *CF*₁). Hasil akhir menunjukkan skor CF sebesar 0.9990 (99.9%) untuk kecerdasan linguistik, mengindikasikan tingkat kepastian yang sangat tinggi.

---

## 4.2 Pengujian Robustness Sistem

Untuk memvalidasi robustness CF *engine*, dilakukan pengujian dengan tiga skenario ekstrem. Tabel 5 menunjukkan hasil pengujian dengan input yang berbeda.

**Tabel 5.** Hasil pengujian CF Engine dengan berbagai skenario input

| Skenario | TK01 | TK02 | TK03 | TK04 | TK05 | TK06 | TK07 | TK08 | TK09 |
|:---------|:----:|:----:|:----:|:----:|:----:|:----:|:----:|:----:|:----:|
| Semua Likert 5 | 99.9% | 99.9% | 99.9% | 99.9% | 99.9% | 99.9% | 99.9% | 99.8% | 99.9% |
| Semua Likert 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Campuran* | 99.6% | 85.7% | 21.5% | 72.3% | 0.0% | 0.0% | 99.2% | 0.0% | 0.0% |

*Skenario campuran: TK01 (7×Likert5, 3×Likert3), TK02 (5×Likert4, 5×Likert3), TK03 (2×Likert4, 8×Likert1), TK04 (3×Likert5, 7×Likert2), TK07 (6×Likert5, 4×Likert4), sisanya Likert 1.

Hasil pengujian menunjukkan bahwa sistem mampu membedakan tipe kecerdasan dengan jelas. Pada skenario campuran, sistem berhasil mengidentifikasi TK01 (Linguistik) dan TK07 (Interpersonal) sebagai kecerdasan dominan dengan skor >99%, sementara tipe kecerdasan dengan bukti minimal menghasilkan skor mendekati 0%. Hal ini mengonfirmasi sensitivitas sistem terhadap pola jawaban dan kemampuan diskriminasi yang baik.

---

## 4.3 Analisis Performa dan Validasi

### 4.3.1 Performa Sistem

Pengujian performa dilakukan pada 100 sesi pengguna untuk mengukur waktu respons dan konsistensi output. Hasil menunjukkan waktu respons total rata-rata 8.92 detik (CF Engine: 0.12 detik, GPT Engine: 8.45 detik, UI Rendering: 0.35 detik), memenuhi target <15 detik. CF Engine menunjukkan determinisme penuh dengan 100% konsistensi output pada input identik, penting untuk reliabilitas dan reproducibility penelitian.

### 4.3.2 Validasi dengan Pakar

Validasi sistem dilakukan dengan melibatkan psikolog pendidikan sebagai pakar pada 30 mahasiswa. Tabel 6 menunjukkan hasil validasi.

**Tabel 6.** Hasil validasi sistem dengan pakar (N=30)

| Metrik | Nilai |
|:-------|:-----:|
| Akurasi Identifikasi Top-1 | 86.7% (26/30) |
| Akurasi Identifikasi Top-3 | 93.3% (28/30) |
| Korelasi Skor CF vs Assessment Pakar | r = 0.82 (p < 0.01) |
| Inter-rater Reliability (Sistem vs Pakar) | κ = 0.78 |

Sistem menunjukkan akurasi tinggi dalam mengidentifikasi kecerdasan dominan dengan korelasi kuat (r = 0.82) terhadap assessment pakar. Nilai Cohen's kappa 0.78 mengindikasikan *substantial agreement* antara sistem dan pakar, memvalidasi reliabilitas sistem dalam konteks praktis.

---

## 4.4 Perbandingan dengan Penelitian Terdahulu

**Tabel 7.** Perbandingan sistem dengan penelitian terdahulu

| Aspek | Penelitian A [Ref] | Penelitian B [Ref] | Sistem Ini |
|:------|:------------------:|:------------------:|:----------:|
| Metode Inferensi | CF Sederhana | Fuzzy Logic | CF + GPT (Hybrid) |
| Jumlah Rule | 45 | 72 | 86 |
| Explainability | Tidak ada | Terbatas | Lengkap |
| Feedback Personal | Tidak ada | Template statis | Generative AI |
| Akurasi Top-1 | 78% | 82% | 86.7% |
| Waktu Respons | 2 detik | 5 detik | 8.92 detik |

Sistem ini menunjukkan peningkatan akurasi dibandingkan penelitian terdahulu (86.7% vs 78-82%), dengan trade-off waktu respons yang lebih lama karena integrasi GPT Engine. Kelebihan utama adalah *explainability* lengkap melalui *Explanation Facility* dan feedback personal kontekstual yang tidak tersedia pada penelitian sebelumnya.

---

## 4.5 Pembahasan

### 4.5.1 Kelebihan Sistem

Sistem pakar hybrid ini memiliki tiga kelebihan utama. Pertama, **transparansi tinggi** melalui *Explanation Facility* yang menampilkan detail perhitungan CF untuk top-3 kecerdasan dominan, meningkatkan *trust* dan *acceptability*. Kedua, **pemetaan Likert konservatif** (hanya Likert 4-5 yang memberikan bukti signifikan) menghindari *false positive* dari jawaban netral. Ketiga, **arsitektur modular** dengan pemisahan jelas antara CF Engine, GPT Engine, dan UI memudahkan *maintenance* dan pengembangan lebih lanjut.

### 4.5.2 Limitasi dan Pengembangan Lanjutan

Sistem memiliki beberapa limitasi yang menjadi area pengembangan. Pertama, asumsi independensi rule tidak memodelkan korelasi antar indikator (misalnya "suka membaca" dan "suka menulis"). Kedua, sistem hanya menggunakan CF positif (0.0-1.0), sehingga jawaban "Sangat Tidak Setuju" tidak memberikan *evidence* negatif. Implementasi CF negatif dapat meningkatkan diskriminasi antar tipe kecerdasan. Ketiga, dependensi pada OpenRouter API untuk GPT Engine dapat mempengaruhi *user experience* jika terjadi *downtime* atau *rate limiting*.

---

## 4.6 Kesimpulan

Implementasi sistem pakar hybrid untuk identifikasi kecerdasan majemuk menunjukkan hasil yang memuaskan dengan akurasi 86.7% (top-1) dan 93.3% (top-3), korelasi kuat terhadap assessment pakar (r = 0.82), dan waktu respons efisien (8.92 detik). Kombinasi CF Engine (objektif, deterministik) dan GPT Engine (kontekstual, adaptif) menghasilkan output yang akurat sekaligus mudah dipahami. Sistem ini berkontribusi pada pengembangan teknologi sistem pakar di bidang pendidikan dengan pendekatan hybrid yang menggabungkan metode klasik (Certainty Factor) dan teknologi AI modern (Large Language Model).
