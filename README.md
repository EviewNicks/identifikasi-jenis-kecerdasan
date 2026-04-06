# Sistem Pakar Hybrid — Identifikasi Kecerdasan Majemuk Mahasiswa

Sistem pakar berbasis web untuk mengidentifikasi jenis kecerdasan majemuk (*Multiple Intelligences*)
mahasiswa menggunakan pendekatan hybrid **Certainty Factor (CF)** dan **Analisis Teks Berbasis GPT**.

> Teori dasar: Howard Gardner — Multiple Intelligences (9 tipe kecerdasan)

---

## Tipe Kecerdasan yang Diidentifikasi

| Kode | Tipe Kecerdasan   |
|------|-------------------|
| TK01 | Linguistik        |
| TK02 | Logis-Matematis   |
| TK03 | Kinestetik        |
| TK04 | Visual-Spasial    |
| TK05 | Musikal           |
| TK06 | Intrapersonal     |
| TK07 | Interpersonal     |
| TK08 | Naturalis         |
| TK09 | Eksistensial      |

---

## Arsitektur Sistem

```
┌─────────────────────────────────────────────────────────────┐
│                     LAPISAN PRESENTASI                      │
│               Streamlit Web App  (app.py)                   │
│                                                             │
│  [1] Kuesioner Likert 1-5   [2] Form Konteks (opsional)     │
│      86 pernyataan               • Jurusan / prodi          │
│      9 tipe kecerdasan           • Minat karir              │
│                                  • Tantangan belajar        │
│  [3] Teks Bebas (deskripsi diri)                            │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│                   LAPISAN LOGIKA BISNIS                     │
│                                                             │
│  ┌───────────────────────┐      ┌────────────────────────┐  │
│  │      CF Engine        │      │      GPT Engine        │  │
│  │   (cf_engine.py)      │      │   (gpt_engine.py)      │  │
│  │                       │      │                        │  │
│  │  • Forward Chaining   │      │  • LangChain           │  │
│  │  • CF Combination     │─────►│    OpenRouter          │  │
│  │  • Likert → CF User   │      │  • Prompt Engineering  │  │
│  │                       │      │  • Feedback Personal   │  │
│  └───────────┬───────────┘      └────────────────────────┘  │
│              │                           ▲                  │
│  ┌───────────▼───────────┐               │                  │
│  │    Knowledge Base     │    Form Konteks + Teks Bebas     │
│  │  (knowledge_base.py)  │               │                  │
│  │  • 86 Rules IF-THEN   │───────────────┘                  │
│  │  • Nilai CF per Rule  │                                  │
│  │  • 9 Tipe Kecerdasan  │                                  │
│  └───────────────────────┘                                  │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│                       OUTPUT SISTEM                         │
│  • Radar Chart (Plotly)  — profil visual kecerdasan         │
│  • Skor CF per tipe kecerdasan (0.0 – 1.0)                  │
│  • Top-3 kecerdasan dominan                                 │
│  • Narasi feedback personal (GPT)                           │
│  • Explanation Facility  — transparansi inferensi CF        │
└─────────────────────────────────────────────────────────────┘
```

---

## Alur Inferensi CF

```
Input Likert (1-5)
      │
      ▼
CF_user  = (Likert - 1) / 4          ← normalisasi ke [0, 1]
      │
      ▼
CF_evidence = CF_rule × CF_user      ← bobot rule dari knowledge base
      │
      ▼
CF_combined = CF1 + CF2 × (1 - CF1) ← kombinasi sequential (forward chaining)
      │
      ▼
Skor CF per TK (0.0 – 1.0)
```

---

## Alur Input ke GPT Engine

```
Skor CF (top-3 dominan)  ──┐
Form Konteks (opsional)  ──┼──► Prompt Builder ──► GPT Engine ──► Feedback Personal
Teks Bebas               ──┘
```

Form konteks bersifat **opsional** — tidak mempengaruhi hasil CF, hanya memperkaya
konteks untuk GPT agar menghasilkan rekomendasi karir dan strategi belajar yang lebih relevan.

---

## Struktur Project

```
identifikasi-jenis-kecerdasan/
├── app.py                      # Streamlit UI — entry point
├── engine/
│   ├── __init__.py
│   ├── knowledge_base.py       # 86 rules + nilai CF
│   ├── cf_engine.py            # Inferensi Certainty Factor
│   └── gpt_engine.py           # Integrasi GPT via OpenRouter
├── docs/
│   └── project/
│       ├── overview.md         # Draft artikel ilmiah
│       └── knowledge-base.md   # Knowledge base + konsolidasi jurnal
├── tests/
│   └── test.ipynb              # Notebook pengujian koneksi API
├── .env                        # API keys (tidak di-commit)
├── .env.example                # Template variabel environment
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Tech Stack

| Komponen        | Teknologi                               |
|-----------------|-----------------------------------------|
| UI              | Streamlit                               |
| CF Engine       | Python (pure logic, no ML)              |
| GPT Integration | LangChain + langchain-openrouter        |
| LLM Provider    | OpenRouter (model configurable via env) |
| Visualisasi     | Plotly                                  |
| Environment     | Conda (`nlp_project`, Python 3.12)      |

---

## Setup & Menjalankan

### 1. Aktifkan environment

```bash
conda activate D:\conda_envs\nlp_project
```

### 2. Install dependencies tambahan

```bash
pip install streamlit plotly
```

### 3. Konfigurasi `.env`

Salin `.env.example` ke `.env` lalu isi:

```env
OPENROUTER_API_KEY=your_api_key_here
OPENROUTER_MODEL=openai/gpt-4o-mini
OPENROUTER_TEMPERATURE=0.7
OPENROUTER_MAX_TOKENS=1500
```

### 4. Jalankan aplikasi

```bash
streamlit run app.py
```

---

## Knowledge Base

- 86 rules total dari konsolidasi 5 jurnal referensi
- Nilai CF berdasarkan konsensus antar jurnal: `3+ jurnal = 0.8`, `2 jurnal = 0.6`, `1 jurnal = 0.4`
- Indikator anak usia dini (Jurnal 1) tidak digunakan — tidak relevan untuk konteks mahasiswa

---

## Status Project

- [x] Brainstorming & desain sistem
- [x] Konsolidasi knowledge base (86 rules)
- [x] Arsitektur & struktur project
- [x] README & .gitignore
- [ ] Spec plan
- [ ] Implementasi CF Engine
- [ ] Implementasi GPT Engine
- [ ] Streamlit UI
- [ ] Pengujian & validasi
