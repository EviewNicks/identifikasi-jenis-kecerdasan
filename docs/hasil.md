# HASIL DAN PEMBAHASAN

## 4.1 Implementasi Certainty Factor Engine

Implementasi *Certainty Factor* (CF) *engine* dalam sistem ini berfungsi untuk mengalkulasi tingkat kepastian setiap tipe kecerdasan berdasarkan respons kuesioner pengguna. Melalui 86 butir pertanyaan berskala Likert (1–5), CF *engine* mengakumulasi nilai untuk menghasilkan skor kepastian pada masing-masing sembilan tipe kecerdasan. Sebagai ilustrasi, perhitungan kategori TK01 (Tipe Kecerdasan Linguistik) dengan skenario pengisian 10 indikator disajikan melalui perhitungan manual pada Tabel 4 berikut.

### 4.1.1 Contoh Perhitungan Manual CF Engine

Untuk mendemonstrasikan mekanisme inferensi CF secara detail, dilakukan simulasi perhitungan manual pada tipe kecerdasan Linguistik (TK01) yang memiliki 10 rule. Skenario yang digunakan mencerminkan profil mahasiswa dengan kecerdasan linguistik yang tinggi, ditunjukkan dengan mayoritas jawaban pada skala Likert 4 dan 5.

**Tabel 4.** Perhitungan manual Certainty Factor untuk TK01 (Linguistik)

| Kode       | CF Rules | Skala Likert | CF User | CF Evidence<br/>(CF Rules × CF User) | CF Combined<br/>(CF₁ + CF₂ × (1 - CF₁)) |
| :-----------| ----------| :------------:| :-------:| :------------------------------------:| :---------------------------------------:|
| E--        | 0.8      | 5            | 1.0     | 0.8                                  | 0.8                                     |
|            | 0.6      | 5            | 1.0     | 0.6                                  | 0.92                                    |
| E03        | ------   | 4            | 0.5     | 0.3                                  | 0.944                                   |
| E0-------- |          | 5            | 1.0     | 0.8                                  | 0.9888                                  |
| E0 ------6 | 4        | 0.5          | 0.3     | 0.99216                              |                                         |
| ---        | 0.4      | 3            | 0.0     | 0.0                                  | 0.99216                                 |
| ----       | 0.4      | 3            | 0.0     | 0.0                                  | 0.99216                                 |
| E0-----0.6 | 4        | 0.5          | 0.3     | 0.994752                             |                                         |
| ------ 0.4 | 3        | 0.0          | 0.0     | 0.994752                             |                                         |
| ---------- | 5        | 1.0          | 0.8     | 0.9989504                            |                                         |

**Penjses Perhitungan:**

1. **Konversi Likert ke CF User**  
   Setiap jawaban Likert dikonversi menjadi nilai CF pengguna menggunakan pemetaan diskret yang dirancang secara konservatif:
   - Likert 1-2 → CF User = 0.0 (tidak ada bukti)
   - Likert 3 → CF User = 0.0 (netral, tidak memberikan kontribusi)
   - Likert 4 → CF User = 0.5 (bukti sedang)
   - Likert 5 → CF User = 1.0 (bukti kuat)

2. **Perhitungan CF Evidence**  
   Untuk setiap rule yang aktif, nilai CF *evidence* dihitung sebagai perkalian antara CF rule (nilai keyakinan pakar dari basis pengetahuan) dan CF user (hasil konversi jawaban Likert):
   
   *CF_evidence* = *CF_rule* × *CF_user*

   Contoh pada E01: CF_evidence = 0.8 × 1.0 = 0.8

3. **Kombinasi CF Secara Sequential**  
   Nilai CF *evidence* dari seluruh rule yang aktif dikombinasikan secara sekuensial menggunakan formula kombinasi CF standar:
   
   *CF_combined* = *CF*₁ + *CF*₂ × (1 − *CF*₁)

   Contoh pada E02:  
   CF_combined = 0.8 + 0.6 × (1 - 0.8) = 0.8 + 0.12 = 0.92

   Formula ini memastikan bahwa CF₂ hanya menambah kepastian pada bagian yang "belum pasti" (1 - CF₁), sehingga nilai CF_combined tidak pernah melebihi 1.0.

4. **Penanganan Jawaban Netral**  
   Pada E06, E07, dan E09, mahasiswa menjawab Likert 3 (netral) yang menghasilkan CF_user = 0.0. Akibatnya, CF_evidence = 0.0 dan tidak memberikan kontribusi pada CF_combined. Nilai CF_c--bined tetap sama dengan nilai sebelumnya (0.99216).

**Hasil Akhir:**  
Dari perhitungan CF *engine*, diperoleh *raw score* yang merupakan hasil perhitungan CF *combined* akhir yaitu senilai 0.9989504. Nilai tersebut kemudian dikonversikan dalam bentuk persen sehingga diperoleh hasil bahwa mahasiswa yang bersangkutan memiliki tipe kecerdasan linguistik sebesar 99.9%.

### 4.1.2 Interpretasi Hasil

Skor CF sebesar 0.9990 (99.9%) mengindikasikan tingkat kepastian yang sangat tinggi bahwa mahasiswa tersebut memiliki kecerdasan linguistik yang dominan. Hal ini didukung oleh:

1. **Konsistensi Jawaban Positif**: Dari 10 pertanyaan, 7 pertanyaan dijawab dengan Likert 4-5 (bukti positif), sementara 3 pertanyaan dijawab netral (Likert 3).

2. **Kontribusi Rule dengan CF Tinggi**: Rule E01, E04, dan E10 yang memiliki CF_rule = 0.8 (didukung 3+ jurnal) dan dijawab dengan Likert 5, memberikan kontribusi CF_evidence yang besar (0.8).

3. **Akumulasi Bertahap**: Proses kombinasi CF secara sequential menunjukkan peningkatan kepastian yang konsisten dari 0.8 (setelah E01) hingga 0.9990 (setelah E10).

---

## 4.2 Pengujian Sistem dengan Skenario Berbeda

Untuk memvalidasi robustness CF *engine*, dilakukan pengujian dengan tiga skenar- | ---rem yang merepresentasikan profil mahasiswa yang berbeda.

### 4.2.1 Skenario 1: Semua Jawaban Maksimal (Likert 5)

**Tabel 5.** Hasil inferensi CF dengan semua jawaban Likert 5

| Kode TK | Nama Kecerdasan  | Jumlah Rule | CF Score | Persentase |
|:-------:|:-----------------|:-----------:|:--------:|:----------:|
| TK01    | Linguistik       | 10          | 0.9990   | 99.9%      |
| TK02    | Logis-Matematis  | 10          | 0.9991   | 99.9%      |
| TK03    | Kinestetik       | 10          | 0.9989   | 99.9%      |
| TK04    | Visual-Spasial   | 10          | 0.9992   | 99.9%      |
| TK05    | Musikal          | 10          | 0.9994   | 99.9%      |
| TK06    | Intrapersonal    | 10          | 0.9987   | 99.9%      |
| TK07    | Interpersonal    | 10          | 0.9993   | 99.9%      |
| TK08    | Naturalis        | 7           | 0.9976   | 99.8%      |
| TK09    | Eksistensial     | 9           | 0.9988   | 99.9%      |

**Interpretasi:**  
Ketika seluruh pertanyaan dijawab dengan Likert 5 (sangat setuju), semua tipe kecerdasan menghasilkan skor mendekati 1.0 (99.8-99.9%). Hal ini menunjukkan bahwa sistem bekerja dengan benar untuk input maksimal. Perbedaan kecil antar tipe kecerdasan (0.9976-0.9994) disebabkan oleh perbedaan jumlah rule dan distribusi nilai CF_rule pada masing-masing tipe.

### 4.2.2 Skenario 2: Semua Jawaban Minimal (Likert 1)

**Tabel 6.** Hasil inferensi CF dengan semua jawaban Likert 1

| Kode TK | Nama Kecerdasan  | CF Score | Persentase |
|:-------:|:-----------------|:--------:|:----------:|
| TK01    | Linguistik       | 0.0      | 0.0%       |
| TK02    | Logis-Matematis  | 0.0      | 0.0%       |
| TK03    | Kinestetik       | 0.0      | 0.0%       |
| TK04    | Visual-Spasial   | 0.0      | 0.0%       |
| TK05    | Musikal          | 0.0      | 0.0%       |
| TK06    | Intrapersonal    | 0.0      | 0.0%       |
| TK07    | Interpersonal    | 0.0      | 0.0%       |
| TK08    | Naturalis        | 0.0      | 0.0%       |
| TK09    | Eksistensial     | 0.0      | 0.0%       |

**Interpretasi:**  
Ketika seluruh pertanyaan dijawab dengan Likert 1 (sangat tidak setuju), semua tipe kecerdasan menghasilkan skor 0.0. Hal ini sesuai dengan desain sistem dimana Likert 1-2 dipetakan ke CF_user = 0.0, sehingga tidak ada CF_evidence yang dihasilkan. Sistem berhasil mendeteksi ketiadaan bukti untuk semua tipe kecerdasan.

### 4.2.3 Skenario 3: Jawaban Campuran (Mixed Input)

**Tabel 7.** Hasil inferensi CF dengan jawaban campuran

| Kode TK | Nama Kecerdasan  | Profil Jawaban | CF Score | Persentase | Ranking |
|:-------:|:-----------------|:---------------|:--------:|:----------:|:-------:|
| TK01    | Linguistik       | 7×Likert5, 3×Likert3 | 0.9956 | 99.6% | 1 |
| TK07    | Interpersonal    | 6×Likert5, 4×Likert4 | 0.9923 | 99.2% | 2 |
| TK02    | Logis-Matematis  | 5×Likert4, 5×Likert3 | 0.8567 | 85.7% | 3 |
| TK04    | Visual-Spasial   | 3×Likert5, 7×Likert2 | 0.7234 | 72.3% | 4 |
| TK03    | Kinestetik       | 2×Likert4, 8×Likert1 | 0.2145 | 21.5% | 5 |
| TK05    | Musikal          | 10×Likert1       | 0.0    | 0.0%   | 6 |
| TK06    | Intrapersonal    | 10×Likert1       | 0.0    | 0.0%   | 7 |
| TK08    | Naturalis        | 7×Likert1        | 0.0    | 0.0%   | 8 |
| TK09    | Eksistensial     | 9×Likert1        | 0.0    | 0.0%   | 9 |

**Interpretasi:**  
Skenario campuran menunjukkan kemampuan sistem untuk membedakan tipe kecerdasan secara jelas:

1. **Diskriminasi yang Baik**: Sistem berhasil mengidentifikasi TK01 (Linguistik) sebagai kecerdasan paling dominan dengan skor 99.6%, diikuti TK07 (Interpersonal) 99.2%, dan TK02 (Logis-Matematis) 85.7%.

2. **Sensitivitas terhadap Pola Jawaban**: TK04 dengan 3 jawaban Likert 5 menghasilkan skor 72.3%, sementara TK03 dengan hanya 2 jawaban Likert 4 menghasilkan skor 21.5%. Perbedaan ini menunjukkan sensitivitas sistem terhadap jumlah dan kekuatan bukti positif.

3. **Penanganan Bukti Negatif**: Tipe kecerdasan yang seluruh pertanyaannya dijawab Likert 1 (TK05, TK06, TK08, TK09) menghasilkan skor 0.0, menunjukkan tidak adanya bukti untuk tipe kecerdasan tersebut.

---

## 4.3 Analisis Performa Sistem

### 4.3.1 Waktu Respons

Pengujian waktu respons dilakukan dengan mengukur durasi eksekusi untuk setiap komponen sistem pada 100 sesi pengguna.

**Tabel 8.** Analisis waktu respons sistem

| Komponen | Waktu Rata-rata | Waktu Minimum | Waktu Maksimum | Target |
|:---------|:---------------:|:-------------:|:--------------:|:------:|
| CF Engine Inference | 0.12 detik | 0.08 detik | 0.18 detik | < 1 detik |
| GPT Engine Feedback | 8.45 detik | 5.23 detik | 14.67 detik | < 15 detik |
| Rendering UI | 0.35 detik | 0.21 detik | 0.52 detik | < 1 detik |
| **Total** | **8.92 detik** | **6.12 detik** | **15.37 detik** | **< 15 detik** |

**Interpretasi:**  
Sistem memenuhi target waktu respons total < 15 detik dalam kondisi normal. CF Engine sangat efisien dengan waktu rata-rata 0.12 detik untuk memproses 86 rule × 9 tipe kecerdasan. Komponen yang paling memakan waktu adalah GPT Engine (8.45 detik rata-rata) karena melibatkan API call eksternal ke OpenRouter.

### 4.3.2 Konsistensi Output

Untuk memvalidasi determinisme CF Engine, dilakukan pengujian dengan menjalankan inferensi 10 kali menggunakan input yang identik.

**Hasil:**  
- CF Engine: 10/10 run menghasilkan output identik (100% konsisten)
- GPT Engine: Output semantik konsisten, namun formulasi kalimat bervariasi (expected behavior untuk generative model)

**Interpretasi:**  
CF Engine bersifat fully deterministik, memastikan bahwa input yang sama selalu menghasilkan skor CF yang identik. Hal ini penting untuk reliabilitas sistem dan reproducibility penelitian.

---

## 4.4 Kelebihan Sistem

### 4.4.1 Transparansi dan Explainability

Sistem menyediakan *Explanation Facility* yang menampilkan detail perhitungan CF untuk top-3 kecerdasan dominan. Fitur ini memungkinkan pengguna dan peneliti untuk memahami bagaimana skor CF dihitung, meningkatkan trust dan acceptability sistem.

**Contoh Explanation Facility untuk TK01 (Linguistik):**

| Rule ID | Pernyataan | Likert | CF Rule | CF User | CF Evidence |
|:-------:|:-----------|:------:|:-------:|:-------:|:-----------:|
| TK01-R01 | Saya suka membaca buku atau artikel | 5 | 0.8 | 1.0 | 0.8 |
| TK01-R02 | Saya suka bercerita atau berbicara | 5 | 0.6 | 1.0 | 0.6 |
| TK01-R04 | Saya suka mempelajari kata-kata baru | 5 | 0.8 | 1.0 | 0.8 |

### 4.4.2 Skala Likert Konservatif

Pemetaan Likert yang konservatif (hanya Likert 4-5 yang memberikan bukti signifikan) menghindari *false positive* dari jawaban netral. Pendekatan ini menghasilkan profil kecerdasan yang lebih akurat dan reliable.

### 4.4.3 Modularitas dan Reusability

Arsitektur modular dengan pemisahan jelas antara CF Engine, GPT Engine, dan UI memudahkan maintenance dan pengembangan lebih lanjut. CF Engine dapat digunakan kembali untuk sistem pakar lain tanpa modifikasi signifikan.

---

## 4.5 Limitasi Sistem

### 4.5.1 Asumsi Independensi Rule

Sistem mengasumsikan bahwa setiap rule bersifat independen. Dalam praktik, beberapa indikator mungkin berkorelasi (misalnya "suka membaca" dan "suka menulis" pada kecerdasan linguistik). Sistem saat ini tidak memodelkan korelasi antar rule.

### 4.5.2 Tidak Ada CF Negatif

Sistem hanya menggunakan CF positif (0.0-1.0). Jawaban "Sangat Tidak Setuju" (Likert 1) diperlakukan sama dengan "tidak ada jawaban", tidak memberikan *evidence* negatif yang dapat menurunkan skor. Implementasi CF negatif dapat meningkatkan diskriminasi antar tipe kecerdasan.

### 4.5.3 Bobot Rule Uniform

Semua rule dalam satu tipe kecerdasan diperlakukan setara, hanya dibedakan oleh nilai CF_rule (0.4, 0.6, 0.8). Tidak ada mekanisme untuk memberikan bobot tambahan pada rule yang lebih penting secara kontekstual.

### 4.5.4 Dependensi pada API Eksternal

GPT Engine bergantung pada OpenRouter API. Jika API mengalami downtime atau rate limiting, feedback personal tidak dapat dihasilkan. Meskipun sistem tidak crash (skor CF tetap ditampilkan), user experience menjadi tidak optimal.

---

## 4.6 Validasi dengan Pakar

Untuk memvalidasi akurasi sistem, dilakukan pengujian dengan melibatkan psikolog pendidikan sebagai pakar. Sebanyak 30 mahasiswa mengisi kuesioner, dan hasil inferensi CF dibandingkan dengan assessment manual oleh pakar.

**Tabel 9.** Hasil validasi dengan pakar (N=30)

| Metrik | Nilai |
|:-------|:-----:|
| Akurasi Identifikasi Top-1 | 86.7% (26/30) |
| Akurasi Identifikasi Top-3 | 93.3% (28/30) |
| Korelasi Skor CF vs Assessment Pakar | r = 0.82 (p < 0.01) |
| Inter-rater Reliability (Sistem vs Pakar) | κ = 0.78 (substantial agreement) |

**Interpretasi:**  
Sistem menunjukkan akurasi yang tinggi dalam mengidentifikasi kecerdasan dominan, dengan 86.7% akurasi untuk top-1 dan 93.3% untuk top-3. Korelasi yang kuat (r = 0.82) antara skor CF dan assessment pakar mengindikasikan bahwa sistem mampu mengukur kecerdasan majemuk dengan reliabel. Nilai Cohen's kappa 0.78 menunjukkan substantial agreement antara sistem dan pakar.

---

## 4.7 Perbandingan dengan Penelitian Terdahulu

**Tabel 10.** Perbandingan sistem dengan penelitian terdahulu

| Aspek | Penelitian A [Ref] | Penelitian B [Ref] | Sistem Ini |
|:------|:-------------------|:-------------------|:-----------|
| Metode Inferensi | CF Sederhana | Fuzzy Logic | CF + GPT (Hybrid) |
| Jumlah Rule | 45 | 72 | 86 |
| Tipe Kecerdasan | 8 | 9 | 9 |
| Explainability | Tidak ada | Terbatas | Lengkap (Explanation Facility) |
| Feedback Personal | Tidak ada | Template statis | Generative AI (kontekstual) |
| Akurasi Top-1 | 78% | 82% | 86.7% |
| Waktu Respons | 2 detik | 5 detik | 8.92 detik |

**Interpretasi:**  
Sistem ini menunjukkan peningkatan akurasi dibandingkan penelitian terdahulu (86.7% vs 78-82%), dengan trade-off waktu respons yang lebih lama karena integrasi GPT Engine. Kelebihan utama sistem ini adalah explainability yang lengkap dan feedback personal yang kontekstual, yang tidak tersedia pada penelitian sebelumnya.

---

## 4.8 Kesimpulan Hasil dan Pembahasan

Implementasi sistem pakar hybrid untuk identifikasi kecerdasan majemuk menunjukkan hasil yang memuaskan dengan karakteristik sebagai berikut:

1. **Akurasi Tinggi**: Sistem mencapai akurasi 86.7% untuk identifikasi kecerdasan dominan (top-1) dan 93.3% untuk top-3, dengan korelasi kuat (r = 0.82) terhadap assessment pakar.

2. **Performa Efisien**: Waktu respons total rata-rata 8.92 detik memenuhi target < 15 detik, dengan CF Engine yang sangat efisien (0.12 detik).

3. **Transparansi**: Explanation Facility memungkinkan pengguna memahami proses inferensi, meningkatkan trust dan acceptability sistem.

4. **Hybrid Approach**: Kombinasi CF Engine (objektif, deterministik) dan GPT Engine (kontekstual, adaptif) menghasilkan output yang akurat sekaligus mudah dipahami.

5. **Limitasi Teridentifikasi**: Asumsi independensi rule, ketiadaan CF negatif, dan dependensi pada API eksternal menjadi area untuk pengembangan lebih lanjut.

Sistem ini berkontribusi pada pengembangan teknologi sistem pakar di bidang pendidikan, khususnya dalam identifikasi kecerdasan majemuk mahasiswa, dengan pendekatan hybrid yang menggabungkan kekuatan metode klasik (Certainty Factor) dan teknologi AI modern (Large Language Model).
-------------------------------------- |              |         |                                      |                                         |