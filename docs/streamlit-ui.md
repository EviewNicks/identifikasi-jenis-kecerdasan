# Streamlit UI — Dokumentasi Antarmuka Pengguna

## Daftar Isi
1. [Penjelasan Umum](#penjelasan-umum)
2. [Arsitektur Multi-Step](#arsitektur-multi-step)
3. [Alur Setiap Step](#alur-setiap-step)
4. [Komponen Output](#komponen-output)
5. [State Management](#state-management)
6. [Karakteristik & Keputusan Desain](#karakteristik--keputusan-desain)

---

## Penjelasan Umum

**Streamlit UI** adalah lapisan presentasi sistem yang menghubungkan pengguna dengan CF Engine dan GPT Engine. Diimplementasikan sebagai single-file (`app.py`) dengan pendekatan **Multi-Step Progressive Disclosure** — menampilkan konten secara bertahap agar tidak overwhelming.

### Apa yang Dilakukan UI?

1. Menampilkan 86 pertanyaan kuesioner secara bertahap (5 bagian)
2. Mengumpulkan jawaban Likert dan konteks pengguna
3. Memanggil CF Engine dan GPT Engine saat submit
4. Menampilkan hasil analisis secara visual dan naratif

### Teknologi yang Digunakan

| Komponen     | Library                    |
| --------------| ----------------------------|
| Framework UI | Streamlit                  |
| Visualisasi  | Plotly (`go.Scatterpolar`) |
| Tabel data   | Pandas + `st.dataframe`    |
| State        | `st.session_state`         |

---

## Arsitektur Multi-Step

UI menggunakan `st.session_state.step` sebagai navigator halaman:

```
Step 0 → Landing / Intro
Step 1 → Kuesioner Bagian 1 (~17 soal)
Step 2 → Kuesioner Bagian 2 (~17 soal)
Step 3 → Kuesioner Bagian 3 (~17 soal)
Step 4 → Kuesioner Bagian 4 (~17 soal)
Step 5 → Kuesioner Bagian 5 (~18 soal)
Step 6 → Form Konteks + Teks Bebas + Submit
Step 7 → Halaman Hasil
```

Navigasi dua arah (maju/mundur) didukung di step 1–6. Jawaban tetap tersimpan saat pengguna kembali ke step sebelumnya.



---

## Alur Setiap Step

### Step 0 — Landing Page

Menampilkan ringkasan kuesioner dalam 3 info card:

```
⏱️ ~5–8 menit    |    📋 86 pernyataan    |    🔒 Anonim
```

Tombol "Mulai Kuesioner →" memindahkan ke step 1.

---

### Step 1–5 — Kuesioner Likert

Setiap step menampilkan:
- Progress bar: `Bagian X dari 6`
- Label tematik (bukan nama TK):

| Step | Label |
|------|-------|
| 1 | 🌟 Aktivitas & Kebiasaan Sehari-hari |
| 2 | 🧩 Cara Berpikir & Belajar |
| 3 | 🤝 Interaksi & Lingkungan Sosial |
| 4 | 🎯 Minat, Nilai & Keyakinan |
| 5 | 💡 Kemampuan & Ekspresi Diri |

Slider dirender dalam 2 kolom menggunakan `st.form`:

```python
with st.form(key=f"form_step_{current_step}"):
    col1, col2 = st.columns(2)
    for i, rule in enumerate(step_rules):
        target_col = col1 if i % 2 == 0 else col2
        with target_col:
            st.slider(label=rule["question"], min_value=1, max_value=5, ...)
```

Tombol navigasi: `← Kembali` (disabled di step 1) dan `Lanjut →`.

---

### Step 6 — Form Konteks + Submit

Form konteks opsional (layout 2 kolom):

```
Kolom Kiri              Kolom Kanan
─────────────────       ─────────────────────────
Jurusan (text_input)    Tantangan Belajar (text_area)
Minat Karir (text_input)
```

Di bawahnya: field **Deskripsi Diri** (wajib, minimal 20 karakter).

Saat submit:
1. Validasi teks bebas — jika < 20 karakter → `st.warning` + `st.stop()`
2. Spinner "Menghitung CF..." → panggil `run_inference()`
3. Spinner "Menghasilkan feedback..." → panggil `get_gpt_feedback()`
4. Simpan semua hasil ke `session_state.result`, pindah ke step 7

---

### Step 7 — Halaman Hasil

Lihat bagian [Komponen Output](#komponen-output) di bawah.

---

## Komponen Output

### 1. Radar Chart (Plotly)

Memvisualisasikan skor CF semua 9 TK dalam bentuk spider chart:

```python
go.Scatterpolar(
    r=values,       # (CF + 1) / 2 × 100  →  range [0, 100]
    theta=labels,   # nama tipe kecerdasan
    fill="toself",
)
```

> Konversi `(CF + 1) / 2 × 100` digunakan karena CF raw berada di rentang [-1, 1].

---

### 2. Tabel Skor CF

`st.metric` per TK menampilkan persentase dan nilai CF raw:

```
Linguistik
82.3%
↑ CF = +0.6460
```

Warna delta: hijau jika CF > 0, merah jika CF < 0.

---

### 3. Top-3 Kecerdasan Dominan

3 kolom dengan medal:

```
🥇 Linguistik     🥈 Interpersonal     🥉 Logis-Matematis
   82.3%              78.9%                74.6%
```

---

### 4. Feedback GPT

`st.markdown` merender narasi dari GPT Engine. Ada info banner yang menunjukkan apakah feedback dipersonalisasi (konteks diisi) atau umum.

Jika GPT gagal, tombol **"🔄 Coba Lagi"** muncul tanpa crash aplikasi.

---

### 5. Explanation Facility

`st.expander` yang bisa dibuka/tutup. Menampilkan tabel detail inferensi CF untuk top-3 TK:

| Rule ID | Pernyataan | Likert | CF Rule | CF User | CF Evidence | Status |
|---------|-----------|--------|---------|---------|-------------|--------|
| TK01-R01 | Saya suka membaca | 5 | 0.8 | 1.0 | 0.8 | ✓ Mendukung |
| TK01-R03 | Saya suka diskusi | 3 | 0.6 | 0.1 | 0.06 | ✓ Mendukung |
| TK01-R05 | Saya tidak suka menulis | 1 | 0.4 | 0.0 | 0.0 | – Netral |

---

## State Management

Semua state disimpan di `st.session_state`:

| Key | Tipe | Isi |
|-----|------|-----|
| `step` | `int` | Step aktif saat ini (0–7) |
| `answers` | `dict[str, int]` | Semua jawaban Likert `{rule_id: score}` |
| `shuffled_rules` | `list[dict]` | 86 rules yang sudah diacak |
| `result` | `dict` | Hasil lengkap (scores, dominant, feedback, dll.) |

Tombol "🔄 Mulai Ulang" menghapus semua key ini dan kembali ke step 0.

---

## Karakteristik & Keputusan Desain

### Progressive Disclosure
86 slider sekaligus di satu halaman akan overwhelming. Dengan 5 bagian ~17 soal, pengalaman lebih ringan dan ada progress bar yang jelas.

### Shuffle Rules
Rules diacak agar pengguna tidak menyadari pengelompokan per TK, mengurangi bias sosial (menjawab sesuai yang "diharapkan").

### Jawaban Persisten
Saat pengguna kembali ke step sebelumnya, jawaban tidak hilang — disimpan ke `session_state.answers` sebelum navigasi.

### Graceful Error Handling
- Teks bebas kosong → warning, tidak crash
- GPT gagal → tombol retry, skor CF tetap tampil
- Form konteks kosong → GPT fallback ke rekomendasi umum

---

## Referensi

### File Terkait
- **Implementasi**: `app.py`
- **CF Engine**: `engine/cf_engine.py`
- **GPT Engine**: `engine/gpt_engine.py`
- **Knowledge Base**: `engine/knowledge_base.py`
- **Design**: `.kiro/specs/sistem-pakar-hybrid/design.md`

---

**Versi:** 1.0  
**Terakhir diperbarui:** 2025  
**Target Audience:** Mahasiswa, Dosen, Peneliti
