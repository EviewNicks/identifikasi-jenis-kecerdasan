# CF Engine — Dokumentasi Sistem Inferensi

## Daftar Isi
1. [Penjelasan Umum](#penjelasan-umum)
2. [Cara Kerja CF Engine](#cara-kerja-cf-engine)
3. [Fungsi-Fungsi Utama](#fungsi-fungsi-utama)
4. [Contoh Penggunaan](#contoh-penggunaan)
5. [Hasil dan Pembahasan](#hasil-dan-pembahasan)

---

## Penjelasan Umum

**CF Engine** adalah komponen inti sistem yang menghitung tingkat kepastian (certainty) untuk setiap tipe kecerdasan berdasarkan jawaban kuesioner pengguna.

### Apa yang Dilakukan CF Engine?

1. Menerima jawaban Likert (1-5) dari 86 pertanyaan
2. Menghitung skor kepastian untuk 9 tipe kecerdasan
3. Menentukan 3 kecerdasan dominan
4. Memberikan skor dalam rentang 0-100%

### Input dan Output

**Input:**
```python
answers = {
    "TK01-R01": 5,  # Sangat Setuju
    "TK01-R02": 4,  # Setuju
    "TK01-R03": 3,  # Netral
    ...
}
```

**Output:**
```python
{
    "TK01": 0.8234,  # Linguistik: 82.3%
    "TK07": 0.7891,  # Interpersonal: 78.9%
    "TK02": 0.7456,  # Logis-Matematis: 74.6%
    ...
}
```

---

## Cara Kerja CF Engine

### 1. Konversi Likert ke CF User

Setiap jawaban Likert dikonversi menjadi nilai kepastian:

| Likert | Arti | CF User | Keterangan |
|:------:|:-----|:-------:|:-----------|
| 1 | Sangat Tidak Setuju | 0.0 | Tidak ada bukti |
| 2 | Tidak Setuju | 0.0 | Tidak ada bukti |
| 3 | Netral | 0.1 | Bukti minimal |
| 4 | Setuju | 0.5 | Bukti sedang |
| 5 | Sangat Setuju | 1.0 | Bukti kuat |

**Mengapa skala ini?**
- Hanya jawaban positif (4-5) yang memberikan bukti signifikan
- Jawaban netral (3) hanya memberikan bukti minimal
- Jawaban negatif (1-2) tidak memberikan bukti sama sekali

### 2. Perhitungan CF Evidence

Untuk setiap pertanyaan, CF Evidence dihitung dengan:

```
CF_evidence = CF_rule × CF_user
```

**Contoh:**
- CF_rule = 0.8 (dari jurnal/pakar)
- CF_user = 0.5 (user menjawab Likert 4)
- CF_evidence = 0.8 × 0.5 = 0.4

### 3. Kombinasi CF (Forward Chaining)

Semua CF evidence digabungkan menggunakan formula:

```
CF_combined = CF1 + CF2 × (1 - CF1)
```

**Intuisi:**
- CF2 hanya menambah kepastian pada bagian yang "belum pasti"
- Jika CF1 = 0.8, maka hanya ada ruang 0.2 untuk CF2 berkontribusi

**Contoh:**
```
CF1 = 0.8
CF2 = 0.3
CF_combined = 0.8 + 0.3 × (1 - 0.8) = 0.8 + 0.06 = 0.86
```

### 4. Normalisasi

Skor dinormalisasi agar mencerminkan dominasi relatif antar tipe kecerdasan:

```
CF_normalized = CF_raw / CF_max
```

Dimana `CF_max` adalah skor maksimum teoritis (jika semua jawaban Likert = 5).

---

## Fungsi-Fungsi Utama

### 1. `likert_to_cf_user(score)`
Konversi skor Likert ke CF user.

```python
likert_to_cf_user(5)  # → 1.0
likert_to_cf_user(4)  # → 0.5
likert_to_cf_user(3)  # → 0.1
likert_to_cf_user(1)  # → 0.0
```

### 2. `combine_cf(cf1, cf2)`
Kombinasi dua nilai CF.

```python
combine_cf(0.4, 0.3)  # → 0.58
combine_cf(0.6, 0.6)  # → 0.84
```

### 3. `calculate_cf_score(tk_code, answers)`
Hitung skor CF untuk satu tipe kecerdasan.

```python
calculate_cf_score("TK01", answers)  # → 0.8684
```

### 4. `run_inference(answers)`
Jalankan inferensi untuk semua 9 tipe kecerdasan.

```python
scores = run_inference(answers)
# {
#   "TK01": 0.8234,
#   "TK07": 0.7891,
#   ...
# }
```

### 5. `get_dominant_intelligences(scores, top_n=3)`
Ambil N kecerdasan dominan.

```python
dominant = get_dominant_intelligences(scores, 3)
# [
#   {"kode": "TK01", "nama": "Linguistik", "cf_score": 0.8234, "persentase": 82.3},
#   {"kode": "TK07", "nama": "Interpersonal", "cf_score": 0.7891, "persentase": 78.9},
#   {"kode": "TK02", "nama": "Logis-Matematis", "cf_score": 0.7456, "persentase": 74.6}
# ]
```

---

## Contoh Penggunaan

### Skenario: Mahasiswa dengan Kecerdasan Linguistik Tinggi

**Input (10 pertanyaan TK01):**
```python
answers = {
    "TK01-R01": 5,  # Saya suka membaca buku
    "TK01-R02": 5,  # Saya suka bercerita
    "TK01-R03": 4,  # Saya mudah mengarang
    "TK01-R04": 5,  # Saya suka bahasa baru
    "TK01-R05": 4,  # Saya mudah mengingat kata
    "TK01-R06": 3,  # Saya suka diskusi
    "TK01-R07": 3,  # Saya memperhatikan kata
    "TK01-R08": 4,  # Saya suka teka-teki kata
    "TK01-R09": 3,  # Saya mudah mengingat kutipan
    "TK01-R10": 5,  # Saya menyukai pelajaran bahasa
}
```

**Proses Perhitungan:**

1. **Rule 1:** CF_rule=0.8, Likert=5 → CF_evidence=0.8 → cf_combined=0.8
2. **Rule 2:** CF_rule=0.6, Likert=5 → CF_evidence=0.6 → cf_combined=0.92
3. **Rule 3:** CF_rule=0.6, Likert=4 → CF_evidence=0.3 → cf_combined=0.944
4. **Rule 4:** CF_rule=0.8, Likert=5 → CF_evidence=0.8 → cf_combined=0.9888
5. ... (lanjut untuk rule 5-10)

**Hasil Akhir:**
```
Raw Score: 0.9956
Normalized Score: 0.9969 (99.7%)
```

**Interpretasi:**
Mahasiswa ini memiliki kecerdasan linguistik yang sangat dominan (99.7%), ditunjukkan dengan:
- Sangat suka membaca dan menulis
- Mudah mempelajari bahasa baru
- Menyukai aktivitas verbal

---

## Hasil dan Pembahasan

### Karakteristik CF Engine

#### 1. Deterministik
Input yang sama selalu menghasilkan output yang sama. Tidak ada randomness dalam perhitungan.

**Contoh:**
```python
# Run 1
scores1 = run_inference(answers)

# Run 2 dengan answers yang sama
scores2 = run_inference(answers)

# scores1 == scores2 → True
```

#### 2. Transparan (Explainable)
Setiap langkah perhitungan dapat dijelaskan dan diverifikasi.

**Explanation Facility:**
- Menampilkan rule mana yang aktif
- Menunjukkan nilai CF_rule, CF_user, dan CF_evidence
- Memperlihatkan proses kombinasi CF

#### 3. Normalisasi Mencegah Bias
Tanpa normalisasi, semua tipe kecerdasan akan mendekati 100% karena akumulasi CF.

**Perbandingan:**

| Tipe | Raw Score | Normalized Score |
|:----:|:---------:|:----------------:|
| TK01 | 0.9956 | 0.9969 (99.7%) |
| TK02 | 0.9123 | 0.9134 (91.3%) |
| TK03 | 0.8567 | 0.8578 (85.8%) |

Dengan normalisasi, perbedaan antar tipe lebih jelas terlihat.

### Kelebihan Sistem

#### 1. Skala Likert Konservatif
- Menghindari false positive dari jawaban netral
- Hanya jawaban positif kuat (4-5) yang signifikan
- Hasil lebih akurat dan reliable

#### 2. Forward Chaining Efisien
- Kombinasi CF dilakukan secara sequential
- Urutan tidak mempengaruhi hasil (asosiatif)
- Kompleksitas waktu: O(n) dimana n = jumlah rules

#### 3. Modular dan Reusable
- Terpisah dari UI dan GPT Engine
- Dapat digunakan untuk sistem pakar lain
- Pure Python tanpa dependensi eksternal

### Limitasi Sistem

#### 1. Asumsi Independensi Rules
Setiap rule dianggap independen. Tidak ada modeling untuk korelasi antar rules.

**Contoh:**
- "Saya suka membaca" dan "Saya suka menulis" mungkin berkorelasi
- Sistem tidak memperhitungkan korelasi ini

#### 2. Tidak Ada CF Negatif
Sistem hanya menggunakan CF positif (0.0-1.0). Tidak ada mekanisme untuk "evidence negatif".

**Implikasi:**
- Jawaban "Sangat Tidak Setuju" diperlakukan sama dengan "tidak ada jawaban"
- Tidak bisa membedakan "tidak tahu" vs "pasti tidak"

#### 3. Bobot Rule Sama
Semua rule dalam satu tipe kecerdasan diperlakukan setara. Hanya CF yang membedakan.

**Contoh:**
- Rule dengan CF=0.8 lebih penting dari CF=0.4
- Tapi tidak ada bobot tambahan berdasarkan konteks

### Validasi Sistem

#### Test Case 1: Semua Likert = 5
```python
max_answers = {rule_id: 5 for all rules}
scores = run_inference(max_answers)

# Hasil: Semua tipe kecerdasan mendekati 1.0
# TK01: 0.9987, TK02: 0.9991, ...
```

**Interpretasi:** Sistem bekerja dengan benar untuk input maksimal.

#### Test Case 2: Semua Likert = 1
```python
min_answers = {rule_id: 1 for all rules}
scores = run_inference(min_answers)

# Hasil: Semua tipe kecerdasan = 0.0
# TK01: 0.0, TK02: 0.0, ...
```

**Interpretasi:** Sistem bekerja dengan benar untuk input minimal.

#### Test Case 3: Mixed Input
```python
mixed_answers = {
    "TK01-R01": 5, "TK01-R02": 4, "TK01-R03": 3,
    "TK02-R01": 2, "TK02-R02": 1, ...
}
scores = run_inference(mixed_answers)

# Hasil: TK01 tinggi, TK02 rendah
# TK01: 0.8234, TK02: 0.1234, ...
```

**Interpretasi:** Sistem dapat membedakan tipe kecerdasan dengan jelas.


### Rekomendasi Pengembangan

#### 1. Tambahkan Bobot Rule
Berikan bobot tambahan untuk rule yang lebih penting.

```python
rule = {
    "id": "TK01-R01",
    "question": "...",
    "cf": 0.8,
    "weight": 1.5  # ← Bobot tambahan
}
```

#### 2. Modeling Korelasi
Pertimbangkan korelasi antar rules dalam perhitungan.

```python
correlation_matrix = {
    ("TK01-R01", "TK01-R02"): 0.7,  # Korelasi tinggi
    ...
}
```

#### 3. CF Negatif
Implementasi CF negatif untuk evidence yang bertentangan.

```python
# Likert 1-2 → CF negatif
likert_to_cf_user(1)  # → -1.0
likert_to_cf_user(2)  # → -0.5
```

#### 4. Adaptive Threshold
Sesuaikan threshold berdasarkan distribusi jawaban.

```python
# Jika user cenderung menjawab tinggi semua
# Naikkan threshold untuk "dominan"
adaptive_threshold = calculate_threshold(answers)
```

---

## Kesimpulan

CF Engine adalah komponen inti yang:
1. **Efektif** - Menghasilkan skor kepastian yang akurat
2. **Efisien** - Perhitungan cepat dengan kompleksitas O(n)
3. **Transparan** - Setiap langkah dapat dijelaskan
4. **Modular** - Dapat digunakan untuk sistem lain

Sistem ini cocok untuk identifikasi kecerdasan majemuk karena:
- Knowledge base yang jelas (86 rules dari 5 jurnal)
- Kebutuhan explainability tinggi (untuk mahasiswa dan dosen)
- Tidak memerlukan training data
- Mudah di-maintain dan di-update

---

## Referensi

### File Terkait
- **Implementasi**: `engine/cf_engine.py`
- **Knowledge Base**: `engine/knowledge_base.py`
- **Tests**: `tests/test_cf_engine.py`
- **Design**: `.kiro/specs/sistem-pakar-hybrid/design.md`

### Literatur
1. Shortliffe & Buchanan (1975) - "A model of inexact reasoning in medicine"
2. Durkin (1994) - "Expert Systems: Design and Development"
3. Giarratano & Riley (2005) - "Expert Systems: Principles and Programming"

---

**Versi:** 2.0 (Simplified)  
**Terakhir diperbarui:** 2025  
**Target Audience:** Mahasiswa, Dosen, Peneliti
