# Draft Awal Artikel Ilmiah — Proyek Akhir Expert System

> Draft ini disusun sesuai konsep proyek **Sistem Pakar Hybrid Berbasis Web untuk Identifikasi Jenis Kecerdasan Mahasiswa** menggunakan Certainty Factor (CF) dan Analisis Teks Berbasis GPT. Latar belakang mengacu pada teori Multiple Intelligences Howard Gardner, referensi penelitian terkait, dan latar belakang sementara yang telah dilampirkan.

---

## 1. Judul

**Pengembangan Sistem Pakar Hybrid Berbasis Web untuk Identifikasi Jenis Kecerdasan Majemuk Mahasiswa Menggunakan Metode Certainty Factor dan Analisis Teks Berbasis GPT**

---

## 2. Abstrak Singkat

Penelitian ini bertujuan mengembangkan sistem pakar hybrid berbasis web yang mampu mengidentifikasi jenis kecerdasan majemuk (*Multiple Intelligences*) mahasiswa sesuai teori Howard Gardner. Sistem mengintegrasikan dua pendekatan utama:

- **Certainty Factor (CF)** — untuk inferensi berbasis aturan yang deterministik dan penanganan ketidakpastian.
- **Analisis teks berbasis GPT** — untuk menghasilkan feedback personal dan deskriptif yang lebih humanis.

Pengguna (mahasiswa) mengisi tiga bagian input: kuesioner terstruktur (skala Likert 1–5), form konteks tambahan opsional (jurusan, minat karir, tantangan belajar), dan respons teks bebas. Mesin inferensi CF menghitung tingkat keyakinan setiap jenis kecerdasan secara deterministik dari jawaban Likert, sementara modul GPT memproses hasil CF bersama konteks tambahan dan teks bebas untuk menghasilkan rekomendasi pengembangan diri, strategi pembelajaran, dan pilihan karir yang lebih personal dan relevan.

Penelitian ini diharapkan dapat mengatasi keterbatasan tes psikologi konvensional yang mahal dan kurang aksesibel, serta memberikan solusi inklusif yang mendukung transformasi pendidikan tinggi menuju pendekatan yang lebih adaptif. Prototipe sistem diuji dengan metrik akurasi CF, kualitas feedback GPT, dan tingkat kepuasan pengguna.

---

## 3. Permasalahan

### 3.1 Masalah yang Ingin Diselesaikan

Sistem pendidikan tinggi saat ini masih banyak mengandalkan pengukuran kecerdasan melalui *Intelligence Quotient* (IQ) yang sempit, sehingga mengabaikan dimensi kecerdasan majemuk seperti:

- Linguistik
- Logika-matematika
- Visual-spasial
- Kinestetik
- Musikal
- Interpersonal
- Intrapersonal
- Naturalis
- Eksistensial

Proses identifikasi kecerdasan mahasiswa masih bersifat manual, bergantung pada psikolog profesional, memakan waktu lama, dan memiliki akses terbatas karena biaya tinggi serta rasio mahasiswa terhadap tenaga ahli yang tidak seimbang. Selain itu, hasil tes konvensional jarang memberikan rekomendasi personal dan deskriptif yang mendalam, sehingga potensi mahasiswa tidak terpetakan secara optimal.

### 3.2 Mengapa Masalah Ini Penting

Pendekatan yang sempit terhadap kecerdasan menciptakan kesenjangan antara:

- **Kondisi ideal** — pendidikan yang inklusif dan menghargai keberagaman potensi individu.
- **Kondisi nyata** — evaluasi yang masih berfokus pada aspek kognitif tertentu.

Hal ini menyebabkan banyak mahasiswa dengan kecerdasan dominan di luar logika dan bahasa kurang mendapat ruang pengembangan, yang berdampak pada rendahnya motivasi belajar, ketidaksesuaian pilihan karir, dan penurunan produktivitas lulusan.

Di era transformasi pendidikan digital, kehadiran sistem pakar hybrid yang murah, cepat, dan dapat diakses kapan saja menjadi sangat relevan. Integrasi Certainty Factor dengan GPT menawarkan solusi inovatif untuk menangani ketidakpastian data sekaligus menghasilkan output yang lebih personal.

---

## 4. Jenis Data

### 4.1 Data yang Dibutuhkan

Data dibagi menjadi dua kategori utama:

| Kategori | Deskripsi |
|---|---|
| **Data pengetahuan statis** | 86 aturan IF-THEN berbasis teori Multiple Intelligences Gardner beserta nilai CF, diturunkan dari konsolidasi 5 jurnal referensi (2022–2024). |
| **Data input dinamis** | (1) Respons Likert 1–5 untuk inferensi CF, (2) form konteks opsional (jurusan, minat karir, tantangan belajar) untuk memperkaya GPT, (3) teks bebas untuk analisis semantik GPT. |

### 4.2 Pola yang Ingin Dikenali

Fokus pada pola respons mahasiswa yang mencerminkan dominasi satu atau lebih jenis kecerdasan majemuk. Contoh:

- Kombinasi skor tinggi pada pertanyaan kinestetik dan interpersonal → potensi kecerdasan kinestetik-interpersonal.
- Pola kata dalam respons teks seperti *"saya suka memimpin diskusi kelompok dan memahami perspektif teman"* → indikasi kecerdasan interpersonal.

Pola-pola ini dikenali melalui aturan CF untuk inferensi awal, lalu diproses GPT untuk menghasilkan narasi deskriptif.

### 4.3 Perkiraan Jumlah & Karakteristik Dataset

- **Dataset primer**: 300–500 responden mahasiswa (S1/S2) dari berbagai jurusan dan universitas di Indonesia.
  - Usia: 18–25 tahun
  - Distribusi gender seimbang
  - Latar belakang akademik beragam
  - Setiap responden menghasilkan 1 record (kuesioner + teks bebas)
- **Dataset validasi**: Label ahli (psikolog) pada minimal 100 sampel untuk mengukur akurasi CF.
- **Karakteristik**: Labeled, multi-modal (numerik + teks), dengan tingkat ketidakpastian yang disengaja untuk menguji kemampuan CF dalam menangani ambiguitas.

---

## 5. Arsitektur / Alur Sistem

### 5.1 Gambaran Umum

Sistem pakar hybrid ini dirancang dengan arsitektur berbasis web yang modular, terdiri dari tiga lapisan utama:

1. **Lapisan Presentasi** (Frontend)
2. **Lapisan Logika Bisnis** (Backend)
3. **Lapisan Kecerdasan** (Hybrid Engine)

### 5.2 Alur Sistem

```
Pengguna
   │
   ▼
[a] Input Pengguna
   ├── Kuesioner Likert 1–5 (86 pernyataan, 9 tipe kecerdasan)
   ├── Form Konteks Tambahan (opsional)
   │     • Jurusan / program studi
   │     • Bidang karir yang diminati
   │     • Tantangan belajar saat ini
   └── Teks Bebas (deskripsi diri)
   │
   ▼
[b] Inferensi Certainty Factor (CF)
   Input: Jawaban Likert saja
   Forward Chaining → Skor CF per jenis kecerdasan (0.0–1.0)
   │
   ├──────────────────────────────────────┐
   ▼                                      ▼
[c] Analisis Teks Berbasis GPT
   Input: Skor CF (top-3) + Form Konteks + Teks Bebas
   Prompt Engineering → Model GPT via OpenRouter
   Feedback personal, rekomendasi karir & strategi belajar
   │
   ▼
[d] Output & Penjelasan
   Diagram radar + Skor CF + Narasi GPT + Explanation Facility
   (< 10 detik per pengguna)
```

### 5.3 Detail Setiap Tahap

**a. Tahap Input Pengguna**
Mahasiswa mengakses antarmuka web dan mengisi tiga bagian input:
1. *Kuesioner Likert 1–5* — 86 pernyataan yang mencakup 9 tipe kecerdasan, diturunkan dari konsolidasi 5 jurnal referensi.
2. *Form konteks tambahan (opsional)* — jurusan/prodi, bidang karir yang diminati, dan tantangan belajar saat ini. Form ini tidak mempengaruhi hasil CF, namun memperkaya konteks untuk GPT agar menghasilkan rekomendasi yang lebih relevan dan personal.
3. *Teks bebas* — deskripsi diri singkat yang dianalisis secara semantik oleh modul GPT.

**b. Tahap Inferensi Certainty Factor (CF)**
Mesin inferensi berbasis aturan menerapkan *Forward Chaining* pada basis pengetahuan (86 aturan IF-THEN + nilai CF). Modul ini menghitung tingkat keyakinan untuk setiap jenis kecerdasan menggunakan formula kombinasi CF standar: `CF_combined = CF1 + CF2 × (1 − CF1)`. Hasil CF bersifat deterministik dan transparan — tidak dipengaruhi oleh form konteks maupun teks bebas.

**c. Tahap Analisis Teks Berbasis GPT**
Output CF (top-3 kecerdasan dominan) dikombinasikan dengan form konteks dan teks bebas, lalu dikirim ke model GPT via OpenRouter menggunakan LangChain. *Prompt engineering* dirancang ketat untuk: (1) menjaga konsistensi narasi dengan hasil CF, (2) memanfaatkan konteks akademik dan karir dari form tambahan, dan (3) meminimalkan halusinasi dengan membatasi output hanya pada data yang tersedia.

**d. Tahap Output dan Penjelasan**
Sistem menampilkan laporan visual (diagram radar kecerdasan, skor CF per tipe, narasi GPT) dilengkapi *explanation facility* yang menunjukkan alasan logis setiap kesimpulan CF — rule mana yang aktif, nilai CF-nya, dan bagaimana kombinasi dilakukan.

---

## 6. Hasil Penelitian yang Diharapkan

Penelitian ini diharapkan menghasilkan prototipe sistem pakar hybrid berbasis web yang berfungsi penuh dan dapat diakses secara publik. Hasil utama yang diantisipasi:

### Akurasi dan Keandalan
Tingkat akurasi inferensi CF mencapai minimal **85%** dibandingkan label ahli psikolog, dengan peningkatan kualitas feedback hingga **30%** dibandingkan sistem pakar konvensional berbasis CF saja (berdasarkan evaluasi metrik BLEU/ROUGE dan penilaian ahli).

### Manfaat Praktis
Sistem mampu mengidentifikasi jenis kecerdasan majemuk mahasiswa secara cepat, murah, dan inklusif, sehingga memberikan rekomendasi personal yang mendukung perencanaan karir dan strategi pembelajaran yang lebih tepat.

### Kontribusi Ilmiah
Bukti empiris bahwa integrasi Certainty Factor dengan analisis teks berbasis GPT dapat mengurangi kelemahan masing-masing pendekatan (ketidakpastian data dan halusinasi LLM) sekaligus meningkatkan transparansi serta penerimaan pengguna.

### Dampak Sosial
Memberikan kontribusi nyata terhadap transformasi pendidikan tinggi di Indonesia dengan mendukung pendekatan pendidikan yang lebih adaptif, inklusif, dan berorientasi pada keberagaman kecerdasan manusia.

---

> Secara keseluruhan, penelitian ini diharapkan menjadi fondasi bagi pengembangan sistem pakar hybrid di bidang psikologi pendidikan dan dapat dikembangkan lebih lanjut menjadi aplikasi produksi yang terintegrasi dengan platform kampus.
