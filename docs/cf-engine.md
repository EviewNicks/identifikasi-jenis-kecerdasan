# CF Engine — Certainty Factor Inference Engine

## Daftar Isi
1. [Penjelasan Umum](#penjelasan-umum)
2. [Tujuan](#tujuan)
3. [Konsep Certainty Factor](#konsep-certainty-factor)
4. [Implementasi Teknis](#implementasi-teknis)
5. [Alur Kerja](#alur-kerja)
6. [Contoh Perhitungan](#contoh-perhitungan)
7. [Referensi](#referensi)

---

## Penjelasan Umum

**CF Engine** adalah mesin inferensi berbasis **Certainty Factor (CF)** yang digunakan untuk mengidentifikasi jenis kecerdasan majemuk (Multiple Intelligences) mahasiswa. Engine ini mengimplementasikan metode **Forward Chaining** dengan formula kombinasi CF standar.

CF Engine menerima input berupa jawaban kuesioner Likert (skala 1-5) dari pengguna, kemudian menghitung tingkat kepastian (certainty) untuk setiap tipe kecerdasan berdasarkan 86 rules yang telah didefinisikan dalam knowledge base.

### Karakteristik Utama
- **Deterministik**: Input yang sama selalu menghasilkan output yang sama
- **Transparan**: Setiap langkah perhitungan dapat dijelaskan (explainable AI)
- **Modular**: Terpisah dari komponen lain (UI, GPT Engine)
- **Pure Python**: Tidak ada dependensi eksternal

---

## Tujuan

### Tujuan Utama
1. **Mengukur tingkat kepastian** setiap tipe kecerdasan berdasarkan jawaban pengguna
2. **Mengidentifikasi kecerdasan dominan** (top-3) dari 9 tipe kecerdasan
3. **Memberikan skor terukur** dalam rentang [0.0, 1.0] yang dapat dibandingkan
4. **Menyediakan explanation facility** untuk transparansi proses inferensi

### Tujuan Teknis
- Implementasi Forward Chaining yang efisien
- Normalisasi skor untuk menghindari bias akumulasi CF
- Handling edge cases (jawaban kosong, input invalid)
- Skor yang mencerminkan dominasi relatif antar tipe kecerdasan

---

## Konsep Certainty Factor

### Apa itu Certainty Factor?

**Certainty Factor (CF)** adalah metode untuk menangani ketidakpastian dalam sistem pakar. CF mengukur tingkat kepercayaan terhadap suatu hipotesis berdasarkan evidence yang tersedia.

**Rentang nilai CF**: `-1.0` hingga `+1.0`
- `+1.0` = Pasti benar (definitely true)
- `0.0` = Tidak tahu (unknown)
- `-1.0` = Pasti salah (definitely false)

Dalam sistem ini, kita hanya menggunakan CF positif (`0.0` hingga `1.0`).

### Komponen CF dalam Sistem

#### 1. CF Rule (CF Pakar)
Nilai kepastian yang diberikan oleh pakar/jurnal terhadap suatu rule.

**Dalam sistem ini:**
- `CF = 0.8` → Rule didukung oleh 3+ jurnal (konsensus tinggi)
- `CF = 0.6` → Rule didukung oleh 2 jurnal (konsensus sedang)
- `CF = 0.4` → Rule didukung oleh 1 jurnal (konsensus rendah)

**Contoh:**
```python
{
    "id": "TK01-R01",
    "question": "Saya suka membaca buku atau artikel",
    "cf": 0.8  # ← CF Rule (dari pakar/jurnal)
}
```

#### 2. CF User (CF Pengguna)
Nilai kepastian yang diberikan oleh pengguna melalui jawaban Likert.

**Konversi Likert ke CF User:**
```
Likert 1 (Sangat Tidak Setuju) → CF_user = 0.0
Likert 2 (Tidak Setuju)         → CF_user = 0.0
Likert 3 (Netral)               → CF_user = 0.1
Likert 4 (Setuju)               → CF_user = 0.5
Likert 5 (Sangat Setuju)        → CF_user = 1.0
```

**Catatan Penting:**
- Skala ini **konservatif** → hanya Likert 4-5 yang memberikan evidence signifikan
- Likert 3 (netral) hanya memberikan CF 0.1 untuk menghindari akumulasi berlebihan
- Likert 1-2 tidak memberikan evidence sama sekali (CF = 0.0)

#### 3. CF Evidence
Hasil perkalian antara CF Rule dan CF User.

**Formula:**
```
CF_evidence = CF_rule × CF_user
```

**Contoh:**
```python
CF_rule = 0.8  # Rule dari jurnal
CF_user = 0.5  # User menjawab Likert 4
CF_evidence = 0.8 × 0.5 = 0.4
```

#### 4. CF Combined
Hasil kombinasi dari multiple evidence menggunakan Forward Chaining.

**Formula Kombinasi CF:**
```
CF_combined = CF1 + CF2 × (1 - CF1)
```

**Properti:**
- Bersifat **asosiatif**: urutan kombinasi tidak mempengaruhi hasil akhir
- Nilai selalu dalam rentang `[0.0, 1.0]`
- Semakin banyak evidence positif, semakin tinggi CF combined

---

## Implementasi Teknis

### Struktur File
```
engine/
├── knowledge_base.py    # Data: 86 rules + 9 tipe kecerdasan
└── cf_engine.py         # Logic: 5 fungsi utama
```

### Fungsi-Fungsi Utama

#### 1. `likert_to_cf_user(score: int) -> float`

**Tujuan:** Konversi skor Likert (1-5) ke nilai CF pengguna (0.0-1.0)

**Input:**
- `score`: integer 1-5 (Likert scale)

**Output:**
- `float`: CF user dalam rentang [0.0, 1.0]

**Implementasi:**
```python
def likert_to_cf_user(score: int) -> float:
    score = max(1, min(5, score))  # Clamp ke range 1-5
    mapping = {1: 0.0, 2: 0.0, 3: 0.1, 4: 0.5, 5: 1.0}
    return mapping[score]
```

**Contoh:**
```python
likert_to_cf_user(5)  # → 1.0
likert_to_cf_user(4)  # → 0.5
likert_to_cf_user(3)  # → 0.1
likert_to_cf_user(1)  # → 0.0
```

---

#### 2. `combine_cf(cf1: float, cf2: float) -> float`

**Tujuan:** Kombinasi dua nilai CF menggunakan formula standar

**Input:**
- `cf1`: CF pertama (0.0-1.0)
- `cf2`: CF kedua (0.0-1.0)

**Output:**
- `float`: CF combined (0.0-1.0)

**Formula:**
```
CF_combined = CF1 + CF2 × (1 - CF1)
```

```lementasi:**
```python
def combine_cf(cf1: float, cf2: float) -> float:
    return cf1 + cf2 * (1 - cf1)
```

**Contoh:**
```python
combine_cf(0.4, 0.3)  # → 0.4 + 0.3×(1-0.4) = 0.4 + 0.18 = 0.58
combine_cf(0.6, 0.6)  # → 0.6 + 0.6×(1-0.6) = 0.6 + 0.24 = 0.84
```

**Intuisi:**
- CF2 hanya menambah kepastian pada bagian yang "belum pasti" dari CF1
- Jika CF1 = 0.8, maka hanya ada 0.2 "ruang" untuk CF2 berkontribusi

---

#### 3. `calculate_cf_score(tk_code: str, answers: dict[str, int]) -> float`

**Tujuan:** Hitung skor CF untuk SATU tipe kecerdasan

**Input:**
- `tk_code`: kode tipe kecerdasan (contoh: "TK01")
- `answers`: dictionary `{rule_id: likert_score}`

**Output:**
- `float`: CF final untuk tipe kecerdasan tersebut (0.0-1.0)

**Algoritma:**
```
1. Ambil semua rules untuk tk_code dari knowledge base
2. Inisialisasi cf_combined = 0.0
3. Untuk setiap rule:
   a. Ambil CF_rule dari knowledge base
   b. Ambil jawaban Likert dari answers (default=1 jika tidak ada)
   c. Konversi Likert → CF_user
   d. Hitung CF_evidence = CF_rule × CF_user
   e. Jika CF_evidence > 0:
      - Kombinasikan dengan cf_combined menggunakan combine_cf()
4. Return cf_combined (dibulatkan 4 desimal)
```

**Implementasi:**
```python
def calculate_cf_score(tk_code: str, answers: dict[str, int]) -> float:
    rules = RULES.get(tk_code, [])
    cf_combined = 0.0

    for rule in rules:
        rule_id = rule["id"]
        cf_rule = rule["cf"]
        likert = answers.get(rule_id, 1)  # default 1 jika tidak dijawab

        cf_user = likert_to_cf_user(likert)
        cf_evidence = cf_rule * cf_user

        if cf_evidence > 0:
            cf_combined = combine_cf(cf_combined, cf_evidence)

    return round(cf_combined, 4)
```

**Contoh:**
```python
answers = {
    "TK01-R01": 5,  # CF_user=1.0, CF_rule=0.8 → CF_evidence=0.8
    "TK01-R02": 4,  # CF_user=0.5, CF_rule=0.6 → CF_evidence=0.3
    "TK01-R03": 3,  # CF_user=0.1, CF_rule=0.6 → CF_evidence=0.06
}

# Kombinasi sequential:
# Step 1: cf = 0.8
# Step 2: cf = 0.8 + 0.3×(1-0.8) = 0.8 + 0.06 = 0.86
# Step 3: cf = 0.86 + 0.06×(1-0.86) = 0.86 + 0.0084 = 0.8684

calculate_cf_score("TK01", answers)  # → 0.8684
```

---

#### 4. `run_inference(answers: dict[str, int]) -> dict[str, float]`

**Tujuan:** Jalankan inferensi untuk SEMUA 9 tipe kecerdasan dengan normalisasi

**Input:**
- `answers`: dictionary `{rule_id: likert_score}` untuk semua 86 rules

**Output:**
- `dict`: `{tk_code: cf_normalized}` diurutkan dari tertinggi ke terendah

**Algoritma:**
```
1. Hitung skor CF aktual untuk semua 9 TK
2. Hitung skor CF maksimum teoritis (semua Likert=5)
3. Normalisasi: skor_aktual / skor_maksimum
4. Urutkan dari tertinggi ke terendah
5. Return dictionary terurut
```

**Mengapa Perlu Normalisasi?**

Tanpa normalisasi, semua tipe kecerdasan akan mendekati 1.0 karena akumulasi CF. Normalisasi membuat skor mencerminkan **dominasi relatif** antar tipe kecerdasan.

**Implementasi:**
```python
def run_inference(answers: dict[str, int]) -> dict[str, float]:
    # Hitung skor aktual
    raw_scores = {
        tk_code: calculate_cf_score(tk_code, answers) 
        for tk_code in RULES
    }

    # Hitung skor maksimum teoritis (semua Likert=5)
    max_answers = {
        r["id"]: 5 
        for rules in RULES.values() 
        for r in rules
    }
    max_scores = {
        tk_code: calculate_cf_score(tk_code, max_answers) 
        for tk_code in RULES
    }

    # Normalisasi
    normalized = {}
    for tk_code in RULES:
        max_val = max_scores[tk_code]
        if max_val > 0:
            normalized[tk_code] = round(raw_scores[tk_code] / max_val, 4)
        else:
            normalized[tk_code] = 0.0

    # Urutkan dari tertinggi
    return dict(sorted(normalized.items(), key=lambda x: x[1], reverse=True))
```

**Contoh Output:**
```python
{
    "TK01": 0.8234,  # Linguistik (tertinggi)
    "TK07": 0.7891,  # Interpersonal
    "TK02": 0.7456,  # Logis-Matematis
    "TK06": 0.6123,  # Intrapersonal
    ...
}
```

---

#### 5. `get_dominant_intelligences(scores: dict[str, float], top_n: int = 3) -> list[dict]`

**Tujuan:** Ambil N tipe kecerdasan dominan dengan format yang user-friendly

**Input:**
- `scores`: dictionary hasil dari `run_inference()`
- `top_n`: jumlah kecerdasan dominan yang diambil (default=3)

**Output:**
- `list[dict]`: list berisi top-N kecerdasan dengan detail lengkap

**Implementasi:**
```python
def get_dominant_intelligences(scores: dict[str, float], top_n: int = 3) -> list[dict]:
    result = []
    for i, (tk_code, score) in enumerate(scores.items()):
        if i >= top_n:
            break
        result.append({
            "kode": tk_code,
            "nama": INTELLIGENCE_TYPES[tk_code],
            "cf_score": score,
            "persentase": round(score * 100, 1),
        })
    return result
```

**Contoh Output:**
```python
[
    {
        "kode": "TK01",
        "nama": "Linguistik",
        "cf_score": 0.8234,
        "persentase": 82.3
    },
    {
        "kode": "TK07",
        "nama": "Interpersonal",
        "cf_score": 0.7891,
        "persentase": 78.9
    },
    {
        "kode": "TK02",
        "nama": "Logis-Matematis",
        "cf_score": 0.7456,
        "persentase": 74.6
    }
]
```

---

## Alur Kerja

### Diagram Alur Lengkap

```
┌─────────────────────────────────────────────────────────────────┐
│                    INPUT: User Answers                          │
│  answers = {"TK01-R01": 5, "TK01-R02": 4, ..., "TK09-R09": 3}  │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│              STEP 1: run_inference(answers)                     │
├─────────────────────────────────────────────────────────────────┤
│  Loop untuk setiap TK (TK01 hingga TK09):                      │
│    1. Panggil calculate_cf_score(tk_code, answers)             │
│    2. Simpan raw_score                                          │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│         STEP 2: calculate_cf_score(tk_code, answers)            │
├─────────────────────────────────────────────────────────────────┤
│  Untuk setiap rule dalam tk_code:                              │
│                                                                 │
│    ┌──────────────────────────────────────────┐               │
│    │ Rule: TK01-R01                           │               │
│    │ Question: "Saya suka membaca buku"       │               │
│    │ CF_rule: 0.8                             │               │
│    │ Likert: 5                                │               │
│    └──────────────┬───────────────────────────┘               │
│                   │                                             │
│                   ▼                                             │
│    ┌──────────────────────────────────────────┐               │
│    │ likert_to_cf_user(5) → 1.0               │               │
│    └──────────────┬───────────────────────────┘               │
│                   │                                             │
│                   ▼                                             │
│    ┌──────────────────────────────────────────┐               │
│    │ CF_evidence = 0.8 × 1.0 = 0.8            │               │
│    └──────────────┬───────────────────────────┘               │
│                   │                                             │
│                   ▼                                             │
│    ┌──────────────────────────────────────────┐               │
│    │ cf_combined = combine_cf(0.0, 0.8)       │               │
│    │             = 0.0 + 0.8×(1-0.0) = 0.8    │               │
│    └──────────────┬───────────────────────────┘               │
│                   │                                             │
│                   ▼                                             │
│    ┌──────────────────────────────────────────┐               │
│    │ Rule: TK01-R02                           │               │
│    │ CF_rule: 0.6, Likert: 4                  │               │
│    │ CF_user: 0.5                             │               │
│    │ CF_evidence: 0.6 × 0.5 = 0.3             │               │
│    └──────────────┬───────────────────────────┘               │
│                   │                                             │
│                   ▼                                             │
│    ┌──────────────────────────────────────────┐               │
│    │ cf_combined = combine_cf(0.8, 0.3)       │               │
│    │             = 0.8 + 0.3×(1-0.8) = 0.86   │               │
│    └──────────────┬───────────────────────────┘               │
│                   │                                             │
│                   ▼                                             │
│    ... (lanjut untuk rule berikutnya)                          │
│                                                                 │
│  Return: cf_combined (contoh: 0.9234)                          │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│              STEP 3: Normalisasi Skor                          │
├─────────────────────────────────────────────────────────────────┤
│  1. Hitung max_scores (semua Likert=5):                        │
│     TK01_max = 0.9987                                           │
│     TK02_max = 0.9991                                           │
│     ...                                                         │
│                                                                 │
│  2. Normalisasi:                                                │
│     TK01_normalized = 0.9234 / 0.9987 = 0.9246                 │
│     TK02_normalized = 0.8123 / 0.9991 = 0.8130                 │
│     ...                                                         │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│              STEP 4: Sorting & Output                           │
├─────────────────────────────────────────────────────────────────┤
│  Urutkan dari tertinggi:                                        │
│  {                                                              │
│    "TK01": 0.9246,  # Linguistik                               │
│    "TK07": 0.8567,  # Interpersonal                            │
│    "TK02": 0.8130,  # Logis-Matematis                          │
│    ...                                                          │
│  }                                                              │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│       STEP 5: get_dominant_intelligences(scores, top_n=3)       │
├─────────────────────────────────────────────────────────────────┤
│  [                                                              │
│    {"kode": "TK01", "nama": "Linguistik",                      │
│     "cf_score": 0.9246, "persentase": 92.5},                   │
│    {"kode": "TK07", "nama": "Interpersonal",                   │
│     "cf_score": 0.8567, "persentase": 85.7},                   │
│    {"kode": "TK02", "nama": "Logis-Matematis",                 │
│     "cf_score": 0.8130, "persentase": 81.3}                    │
│  ]                                                              │
└─────────────────────────────────────────────────────────────────┘


---

## Referensi

### Literatur Certainty Factor
1. Shortliffe, E. H., & Buchanan, B. G. (1975). "A model of inexact reasoning in medicine". *Mathematical Biosciences*, 23(3-4), 351-379.
2. Durkin, J. (1994). *Expert Systems: Design and Development*. Prentice Hall.
3. Giarratano, J., & Riley, G. (2005). *Expert Systems: Principles and Programming*. Thomson Course Technology.

### Implementasi dalam Sistem
- **File**: `engine/cf_engine.py`
- **Knowledge Base**: `engine/knowledge_base.py`
- **Tests**: `tests/test_cf_engine.py`
- **Design Doc**: `.kiro/specs/sistem-pakar-hybrid/design.md`
- **Requirements**: `.kiro/specs/sistem-pakar-hybrid/requirements.md`

### Formula Utama
```
1. CF_user = mapping[Likert]
2. CF_evidence = CF_rule × CF_user
3. CF_combined = CF1 + CF2 × (1 - CF1)
4. CF_normalized = CF_raw / CF_max
```

---

## Catatan Penting

### Keputusan Desain

1. **Skala Likert Konservatif**
   - Likert 1-2 → CF 0.0 (tidak ada evidence)
   - Likert 3 → CF 0.1 (evidence minimal)
   - Likert 4-5 → CF 0.5-1.0 (evidence signifikan)
   - **Alasan**: Menghindari akumulasi CF dari jawaban netral

2. **Normalisasi Wajib**
   - Tanpa normalisasi, semua skor mendekati 1.0
   - Dengan normalisasi, skor mencerminkan dominasi relatif
   - **Alasan**: Membuat hasil lebih interpretable

3. **Forward Chaining Sequential**
   - Kombinasi CF dilakukan secara berurutan
   - Urutan tidak mempengaruhi hasil (asosiatif)
   - **Alasan**: Sederhana dan efisien

4. **Default Likert = 1**
   - Jika rule tidak dijawab, default ke Likert 1 (CF_user=0.0)
   - **Alasan**: Tidak memberikan evidence jika tidak ada jawaban

### Limitasi

1. **Tidak Menangani CF Negatif**
   - Sistem hanya menggunakan CF positif (0.0-1.0)
   - Tidak ada mekanisme untuk "evidence negatif"

2. **Asumsi Independensi**
   - Setiap rule dianggap independen
   - Tidak ada modeling untuk korelasi antar rules

3. **Tidak Ada Bobot Rule**
   - Semua rule dalam satu TK diperlakukan setara
   - Hanya CF yang membedakan

---

**Dokumentasi ini dibuat untuk:** Sistem Pakar Hybrid Identifikasi Kecerdasan Majemuk  
**Versi:** 1.0  
**Terakhir diperbarui:** 2025  
**Penulis:** Tim Pengembang Sistem Pakar
