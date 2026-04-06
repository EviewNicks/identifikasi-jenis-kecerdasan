# Requirements — Sistem Pakar Hybrid Identifikasi Kecerdasan Majemuk

## Introduction

Sistem pakar hybrid berbasis web untuk mengidentifikasi jenis kecerdasan majemuk (Multiple Intelligences)
mahasiswa menggunakan Certainty Factor (CF) dan Analisis Teks Berbasis GPT. Sistem ini merupakan
prototipe penelitian yang ditujukan untuk mahasiswa S1/S2 di Indonesia.

Referensi desain: #[[file:docs/project/overview.md]]
Knowledge base: #[[file:docs/project/knowledge-base.md]]

---

## Requirements

### 1. Knowledge Base

#### 1.1
Sistem HARUS memuat 86 rules IF-THEN yang mencakup 9 tipe kecerdasan (TK01–TK09) sesuai
konsolidasi dari 5 jurnal referensi.

#### 1.2
Setiap rule HARUS memiliki nilai CF yang ditentukan berdasarkan konsensus jurnal:
- 3+ jurnal = 0.8
- 2 jurnal = 0.6
- 1 jurnal = 0.4

#### 1.3
Knowledge base HARUS direpresentasikan sebagai struktur data Python yang dapat diakses
oleh CF Engine tanpa dependensi eksternal.

---

### 2. CF Engine

#### 2.1
CF Engine HARUS mengkonversi jawaban Likert 1–5 ke nilai CF pengguna menggunakan
normalisasi: `CF_user = (Likert - 1) / 4` sehingga menghasilkan rentang [0.0, 1.0].

#### 2.2
CF Engine HARUS menghitung CF evidence per rule menggunakan formula:
`CF_evidence = CF_rule × CF_user`

#### 2.3
CF Engine HARUS mengkombinasikan CF evidence secara sequential (Forward Chaining)
menggunakan formula: `CF_combined = CF1 + CF2 × (1 - CF1)`

#### 2.4
CF Engine HARUS menghasilkan skor CF untuk setiap 9 tipe kecerdasan dalam rentang [0.0, 1.0].

#### 2.5
CF Engine HARUS mengembalikan hasil yang diurutkan dari skor tertinggi ke terendah.

#### 2.6
CF Engine HARUS bersifat deterministik — input yang sama selalu menghasilkan output yang sama.

#### 2.7
CF Engine TIDAK BOLEH menerima atau memproses input dari form konteks atau teks bebas.

---

### 3. GPT Engine

#### 3.1
GPT Engine HARUS menerima tiga input: skor CF top-3 dominan, data form konteks (opsional),
dan teks bebas pengguna.

#### 3.2
GPT Engine HARUS menggunakan LangChain dengan provider OpenRouter yang dikonfigurasi
melalui variabel environment.

#### 3.3
GPT Engine HARUS menggunakan system prompt yang membatasi output hanya pada data yang
tersedia untuk meminimalkan halusinasi.

#### 3.4
GPT Engine HARUS menghasilkan feedback yang mencakup:
- Ringkasan profil kecerdasan (2–3 kalimat)
- Kekuatan utama berdasarkan kecerdasan dominan
- Rekomendasi strategi belajar
- Saran pilihan karir yang relevan

#### 3.5
GPT Engine HARUS tetap berfungsi meskipun form konteks tidak diisi (fallback ke rekomendasi
umum berdasarkan profil CF).

#### 3.6
GPT Engine HARUS menangani error koneksi API dengan pesan yang informatif, tidak crash.

---

### 4. Form Input

#### 4.1
Sistem HARUS menyediakan kuesioner Likert 1–5 untuk semua 86 rules, dikelompokkan per
tipe kecerdasan.

#### 4.2
Sistem HARUS menyediakan form konteks tambahan yang bersifat opsional dengan field:
- Jurusan / program studi (text input)
- Bidang karir yang diminati (text input atau multiselect)
- Tantangan belajar saat ini (text area)

#### 4.3
Sistem HARUS menyediakan field teks bebas untuk deskripsi diri (wajib diisi, minimal
20 karakter).

#### 4.4
Sistem HARUS memvalidasi bahwa field teks bebas tidak kosong sebelum menjalankan analisis.

---

### 5. Output & Visualisasi

#### 5.1
Sistem HARUS menampilkan radar chart (spider chart) yang memvisualisasikan skor CF
untuk semua 9 tipe kecerdasan.

#### 5.2
Sistem HARUS menampilkan skor CF numerik untuk setiap tipe kecerdasan.

#### 5.3
Sistem HARUS menampilkan top-3 kecerdasan dominan secara menonjol.

#### 5.4
Sistem HARUS menampilkan narasi feedback dari GPT Engine.

#### 5.5
Sistem HARUS menyediakan Explanation Facility yang menampilkan:
- Rule mana yang aktif (CF evidence > 0)
- Nilai CF rule, CF user, dan CF evidence per rule
- Proses kombinasi CF untuk top-3 tipe kecerdasan

---

### 6. Non-Functional Requirements

#### 6.1
Sistem HARUS dapat dijalankan dengan perintah `streamlit run app.py` dari root project.

#### 6.2
Semua konfigurasi sensitif (API key, model name) HARUS dibaca dari file `.env`,
tidak di-hardcode.

#### 6.3
File `.env` TIDAK BOLEH di-commit ke repository (sudah ada di `.gitignore`).

#### 6.4
Sistem HARUS kompatibel dengan Python 3.12 dan environment conda `nlp_project`.

#### 6.5
Waktu respons total (CF + GPT) HARUS di bawah 15 detik dalam kondisi normal.
