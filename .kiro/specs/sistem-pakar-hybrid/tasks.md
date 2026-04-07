# Tasks — Sistem Pakar Hybrid Identifikasi Kecerdasan Majemuk

## Overview

Implementasi dibagi menjadi 4 task utama yang dikerjakan secara berurutan.
Setiap task memiliki kriteria selesai yang jelas dan dapat diverifikasi.

---

## Task 1 — Knowledge Base

**File:** `engine/knowledge_base.py`

Implementasi struktur data knowledge base yang memuat semua 86 rules dan 9 tipe kecerdasan.

### Sub-tasks

- [x] 1.1 Definisikan `INTELLIGENCE_TYPES` dict (9 entri TK01–TK09)
- [x] 1.2 Definisikan `RULES` dict dengan semua rules TK01 (10 rules)
- [x] 1.3 Tambahkan rules TK02 (10 rules)
- [x] 1.4 Tambahkan rules TK03 (10 rules)
- [x] 1.5 Tambahkan rules TK04 (10 rules)
- [x] 1.6 Tambahkan rules TK05 (10 rules)
- [x] 1.7 Tambahkan rules TK06 (10 rules)
- [x] 1.8 Tambahkan rules TK07 (10 rules)
- [x] 1.9 Tambahkan rules TK08 (7 rules)
- [x] 1.10 Tambahkan rules TK09 (9 rules)

### Kriteria Selesai
- Total rules = 86
- Setiap rule memiliki key: `id`, `question`, `cf`
- Nilai CF hanya berisi: `0.4`, `0.6`, atau `0.8`
- Tidak ada import eksternal

---

## Task 2 — CF Engine

**File:** `engine/cf_engine.py`

Implementasi mesin inferensi Certainty Factor dengan Forward Chaining.

### Sub-tasks

- [x] 2.1 Implementasi `likert_to_cf_user(score: int) -> float`
  - Input: 1–5, Output: [0.0, 1.0]
  - Formula: `(score - 1) / 4`
  - Handle input di luar range dengan clamp

- [x] 2.2 Implementasi `combine_cf(cf1: float, cf2: float) -> float`
  - Formula: `CF1 + CF2 * (1 - CF1)`

- [x] 2.3 Implementasi `calculate_cf_score(tk_code, answers) -> float`
  - Loop semua rules untuk tk_code
  - Hitung CF_evidence = CF_rule × CF_user
  - Kombinasikan secara sequential
  - Return nilai dibulatkan 4 desimal

- [x] 2.4 Implementasi `run_inference(answers) -> dict[str, float]`
  - Panggil `calculate_cf_score` untuk semua 9 TK
  - Return dict diurutkan dari skor tertinggi

- [x] 2.5 Implementasi `get_dominant_intelligences(scores, top_n=3) -> list[dict]`
  - Return list dict dengan key: `kode`, `nama`, `cf_score`, `persentase`

- [x] 2.6 Verifikasi manual: input semua Likert=5 harus menghasilkan skor > 0.99 untuk semua TK
- [x] 2.7 Verifikasi manual: input semua Likert=1 harus menghasilkan skor = 0.0 untuk semua TK

### Kriteria Selesai
- Semua fungsi berjalan tanpa error
- Hasil deterministik (run dua kali dengan input sama → output sama)
- Skor selalu dalam rentang [0.0, 1.0]

---

## Task 3 — GPT Engine

**File:** `engine/gpt_engine.py`

Implementasi modul feedback personal menggunakan LangChain + OpenRouter.

### Sub-tasks

- [x] 3.1 Definisikan `SYSTEM_PROMPT` konstanta
  - Instruksi peran psikolog pendidikan
  - Batasan: gunakan hanya data yang diberikan
  - Struktur output yang diharapkan (4 bagian)
  - Bahasa Indonesia

- [x] 3.2 Implementasi `build_prompt(dominant, free_text, context) -> str`
  - Format skor CF dominan
  - Sertakan konteks jika ada (jurusan, minat, tantangan)
  - Sertakan teks bebas
  - Handle `context=None` dengan graceful

- [x] 3.3 Implementasi `get_gpt_feedback(dominant, free_text, context=None) -> str`
  - Inisialisasi `ChatOpenRouter` dari env vars
  - Kirim `[SystemMessage, HumanMessage]`
  - Return `response.content`
  - Wrap dalam try/except, return pesan error yang informatif jika gagal

- [x] 3.4 Test koneksi manual via notebook atau script kecil

### Kriteria Selesai
- Fungsi berjalan dan mengembalikan string non-empty
- Error API ditangani tanpa crash
- Tidak ada API key yang di-hardcode

---

## Task 4 — Streamlit UI

**File:** `app.py`

Implementasi antarmuka web lengkap dengan semua komponen output.

### Sub-tasks

- [x] 4.1 Setup halaman: `st.set_page_config`, judul, sidebar petunjuk

- [x] 4.2 Bangun form kuesioner Likert
  - Loop per TK, tampilkan subheader nama TK
  - Render slider 1–5 untuk setiap rule
  - Layout 2 kolom per TK untuk efisiensi ruang

- [x] 4.3 Tambahkan form konteks opsional (setelah kuesioner)
  - `st.text_input` untuk jurusan
  - `st.text_input` untuk minat karir
  - `st.text_area` untuk tantangan belajar
  - Label jelas bahwa bagian ini opsional

- [x] 4.4 Tambahkan field teks bebas (wajib)
  - `st.text_area` dengan placeholder contoh
  - Validasi minimal 20 karakter

- [x] 4.5 Implementasi submit handler
  - Validasi teks bebas
  - Kumpulkan `context` dict dari form konteks
  - Panggil `run_inference(answers)`
  - Panggil `get_dominant_intelligences(scores)`
  - Panggil `get_gpt_feedback(dominant, free_text, context)`

- [x] 4.6 Render radar chart (Plotly Scatterpolar)
  - Label: nama TK
  - Nilai: skor CF × 100
  - Range radialaxis: [0, 100]

- [x] 4.7 Render tabel skor CF semua TK (st.metric atau tabel)

- [x] 4.8 Render top-3 dominan dengan `st.metric` (3 kolom)

- [x] 4.9 Render narasi GPT dengan `st.markdown`

- [x] 4.10 Implementasi Explanation Facility dalam `st.expander`
  - Untuk top-3 TK: tampilkan tabel rule aktif
  - Kolom: Rule ID, Pernyataan, Likert, CF Rule, CF User, CF Evidence

### Kriteria Selesai
- Aplikasi berjalan dengan `streamlit run app.py`
- Semua komponen output tampil setelah submit
- Tidak ada error saat form konteks dikosongkan
- Radar chart tampil dengan benar

---

## Urutan Pengerjaan

```
Task 1 (Knowledge Base)
    │
    ▼
Task 2 (CF Engine)        ← depends on Task 1
    │
    ▼
Task 3 (GPT Engine)       ← depends on Task 2 (butuh dominant list)
    │
    ▼
Task 4 (Streamlit UI)     ← depends on Task 2 + Task 3
```

---

## Checklist Akhir Sebelum Push ke GitHub

- [ ] `streamlit run app.py` berjalan tanpa error
- [ ] Semua Likert diisi → hasil CF muncul
- [ ] Teks bebas kosong → muncul warning, tidak crash
- [ ] Form konteks dikosongkan → GPT tetap menghasilkan feedback
- [ ] `.env` tidak ikut ter-commit (cek `.gitignore`)
- [ ] `requirements.txt` up to date
- [ ] README akurat dengan struktur project aktual
