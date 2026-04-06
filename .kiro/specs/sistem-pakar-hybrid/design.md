# Design — Sistem Pakar Hybrid Identifikasi Kecerdasan Majemuk

## Overview

Sistem dibangun dengan arsitektur modular tiga lapisan: Presentasi (Streamlit), Logika Bisnis
(CF Engine + GPT Engine), dan Data (Knowledge Base). Semua komponen ditulis dalam Python murni
tanpa framework backend tambahan.

---

## Struktur File

```
identifikasi-jenis-kecerdasan/
├── app.py                      # Entry point — Streamlit UI
├── engine/
│   ├── __init__.py
│   ├── knowledge_base.py       # Data: 86 rules + nilai CF
│   ├── cf_engine.py            # Logic: Certainty Factor inference
│   └── gpt_engine.py           # Logic: GPT feedback via OpenRouter
├── docs/project/               # Dokumentasi penelitian
├── tests/test.ipynb            # Notebook pengujian API
├── .env                        # Secrets (tidak di-commit)
├── .env.example
├── .gitignore
└── requirements.txt
```

---

## Komponen 1 — Knowledge Base (`engine/knowledge_base.py`)

### Struktur Data

```python
INTELLIGENCE_TYPES: dict[str, str]
# { "TK01": "Linguistik", "TK02": "Logis-Matematis", ... }

RULES: dict[str, list[dict]]
# {
#   "TK01": [
#     { "id": "TK01-R01", "question": "...", "cf": 0.8 },
#     ...
#   ],
#   ...
# }
```

### Konvensi
- Kode rule format: `{TK_CODE}-R{nomor_urut}` (contoh: `TK01-R01`)
- Nilai CF: `0.4` | `0.6` | `0.8` sesuai konsensus jurnal
- Tidak ada dependensi eksternal — pure Python dict

---

## Komponen 2 — CF Engine (`engine/cf_engine.py`)

### Interface

```python
def likert_to_cf_user(score: int) -> float:
    # Konversi Likert 1-5 → CF user [0.0, 1.0]
    # Formula: (score - 1) / 4

def combine_cf(cf1: float, cf2: float) -> float:
    # CF_combined = CF1 + CF2 * (1 - CF1)

def calculate_cf_score(tk_code: str, answers: dict[str, int]) -> float:
    # Hitung skor CF untuk satu tipe kecerdasan
    # Input: kode TK + dict {rule_id: likert_score}
    # Output: float [0.0, 1.0]

def run_inference(answers: dict[str, int]) -> dict[str, float]:
    # Jalankan inferensi untuk semua 9 TK
    # Output: dict diurutkan dari skor tertinggi

def get_dominant_intelligences(scores: dict[str, float], top_n: int = 3) -> list[dict]:
    # Ambil N kecerdasan dominan
    # Output: [{"kode": "TK01", "nama": "Linguistik", "cf_score": 0.72, "persentase": 72.0}]
```

### Alur Kalkulasi per Rule

```
Likert score (1-5)
    │
    ▼ likert_to_cf_user()
CF_user = (score - 1) / 4
    │
    ▼ × CF_rule
CF_evidence = CF_rule × CF_user
    │
    ▼ combine_cf() — sequential untuk semua rule aktif
CF_combined = CF_prev + CF_evidence × (1 - CF_prev)
```

---

## Komponen 3 — GPT Engine (`engine/gpt_engine.py`)

### Interface

```python
def build_prompt(dominant: list[dict], free_text: str, context: dict | None) -> str:
    # Bangun prompt dari CF result + teks bebas + konteks opsional

def get_gpt_feedback(dominant: list[dict], free_text: str, context: dict | None = None) -> str:
    # Generate feedback via OpenRouter
    # Menangani error dengan graceful fallback
```

### Struktur Prompt

```
[SYSTEM]
Kamu adalah psikolog pendidikan...
Gunakan HANYA data yang diberikan.
Output struktur: ringkasan | kekuatan | strategi belajar | saran karir

[HUMAN]
KECERDASAN DOMINAN:
- {nama}: {persentase}% (CF={score})

KONTEKS MAHASISWA (jika ada):
- Jurusan: {jurusan}
- Minat karir: {minat}
- Tantangan belajar: {tantangan}

DESKRIPSI DIRI:
"{free_text}"
```

### Konfigurasi via `.env`

```
OPENROUTER_API_KEY
OPENROUTER_MODEL       # default: openai/gpt-4o-mini
OPENROUTER_TEMPERATURE # default: 0.7
OPENROUTER_MAX_TOKENS  # default: 1500
```

---

## Komponen 4 — Streamlit UI (`app.py`)

### Alur Halaman (Single Page)

```
1. Header + sidebar petunjuk
        │
2. Form (st.form)
   ├── Section per TK: slider Likert untuk setiap rule
   ├── Form konteks (opsional): jurusan, minat karir, tantangan
   └── Teks bebas (wajib)
        │
3. Submit → validasi teks bebas
        │
4. Spinner: "Menghitung CF..."
   └── run_inference(answers)
        │
5. Spinner: "Menghasilkan feedback..."
   └── get_gpt_feedback(dominant, free_text, context)
        │
6. Hasil:
   ├── col1: Radar chart (Plotly Scatterpolar)
   ├── col2: Tabel skor CF semua TK
   ├── Top-3 dominan (st.metric × 3)
   ├── Narasi GPT (st.markdown)
   └── Expander: Explanation Facility
```

### Radar Chart

```python
go.Scatterpolar(
    r=values,           # skor CF × 100 (persentase)
    theta=labels,       # nama tipe kecerdasan
    fill="toself",
)
# range radialaxis: [0, 100]
```

### Explanation Facility

Ditampilkan dalam `st.expander`. Untuk top-3 TK, tampilkan tabel:

| Rule ID | Pernyataan | Likert | CF Rule | CF User | CF Evidence |
|---------|-----------|--------|---------|---------|-------------|
| TK01-R01 | ... | 4 | 0.8 | 0.75 | 0.60 |

---

## Data Flow Lengkap

```
[User Input]
    Likert answers (dict[rule_id, int])
    Form konteks (dict | None)
    Teks bebas (str)
         │
         ├──────────────────────────────────────────┐
         ▼                                          │
    [CF Engine]                                     │
    run_inference(answers)                          │
         │                                          │
         ▼                                          │
    scores: dict[tk_code, float]                    │
    dominant: list[dict] (top-3)                    │
         │                                          │
         └──────────────────────────────────────────┤
                                                    ▼
                                          [GPT Engine]
                                          get_gpt_feedback(
                                            dominant,
                                            free_text,
                                            context   ← form konteks
                                          )
                                                    │
                                                    ▼
                                          feedback: str
         │                                          │
         └──────────────────────────────────────────┘
                          │
                          ▼
                    [Streamlit UI]
                    Render output
```

---

## Error Handling

| Skenario | Penanganan |
|----------|-----------|
| API key tidak valid | Tampilkan pesan error informatif, jangan crash |
| OpenRouter timeout | Tampilkan pesan fallback, skor CF tetap ditampilkan |
| Teks bebas kosong | Validasi di form, tampilkan `st.warning` |
| Rule ID tidak ditemukan di answers | Default ke Likert=1 (CF_user=0.0) |
