# Draft Artikel — Bagian METHOD (Section 2)

> **Status:** Draft v1 — siap review
> **Target jurnal:** ELITS (Diginus)
> **Bahasa:** Indonesia
> **Catatan:** Diagram Mermaid perlu di-export ke gambar (PNG/SVG) sebelum dimasukkan ke Word.

---

## 2. METHOD

Penelitian ini menggunakan pendekatan pengembangan sistem (*system development*) dengan metode
deskriptif-eksploratif. Sistem yang dikembangkan merupakan sistem pakar hybrid berbasis web yang
mengintegrasikan dua komponen utama: mesin inferensi berbasis *Certainty Factor* (CF) dan modul
analisis teks berbasis model kecerdasan buatan (*Artificial Intelligence*/AI). Pengembangan sistem
dilakukan dalam empat tahap utama: (1) pembangunan basis pengetahuan, (2) implementasi mesin
inferensi CF, (3) integrasi modul AI, dan (4) pembangunan antarmuka pengguna. Pada artikel ini,
pembahasan difokuskan pada tahap (1) dan (2) sebagai inti dari kontribusi teknis penelitian.

Arsitektur sistem dirancang secara modular dengan tiga lapisan: lapisan presentasi (*Streamlit*
web application), lapisan logika bisnis (CF Engine dan GPT Engine), dan lapisan data (basis
pengetahuan). Gambaran umum alur sistem ditunjukkan pada Gambar 1.

```mermaid
flowchart LR
    A([Mahasiswa]) --> B[Input\nKuesioner & Konteks]
    B --> C[CF Engine\nInferensi Kecerdasan]
    C --> D[Top-3 Kecerdasan\nDominan]
    D --> E[GPT Engine\nFeedback Personal]
    D --> F[Output\nRadar Chart & Skor]
    E --> F
```

**Gambar 1.** Diagram alur sistem pakar hybrid identifikasi kecerdasan majemuk.

---

### 2.1 Pembangunan Basis Pengetahuan

#### 2.1.1 Akuisisi Pengetahuan

Basis pengetahuan (*knowledge base*) merupakan komponen inti sistem pakar yang menyimpan
representasi pengetahuan domain dalam bentuk aturan produksi IF-THEN beserta nilai
kepastiannya. Pada penelitian ini, akuisisi pengetahuan dilakukan melalui studi literatur
sistematis terhadap lima jurnal ilmiah yang membahas identifikasi kecerdasan majemuk berbasis
teori Howard Gardner [REFERENSI].

Proses akuisisi pengetahuan dilakukan dalam tiga tahap:

1. **Ekstraksi indikator** — setiap indikator kecerdasan dari masing-masing jurnal diekstraksi
   beserta kode tipe kecerdasannya.
2. **Konsolidasi dan deduplikasi** — indikator yang secara semantik sama atau sangat mirip
   antar jurnal digabungkan menjadi satu rule representatif.
3. **Penetapan nilai CF** — nilai CF awal ditetapkan berdasarkan tingkat konsensus antar
   jurnal sebagaimana ditunjukkan pada Tabel 1.

**Tabel 1.** Konvensi penetapan nilai CF awal berdasarkan konsensus jurnal.

| Tingkat Konsensus          | Nilai CF |
|----------------------------|----------|
| Muncul di 3 jurnal atau lebih | 0.8   |
| Muncul di 2 jurnal         | 0.6      |
| Muncul di 1 jurnal         | 0.4      |

Nilai CF ini merepresentasikan tingkat keyakinan pakar (*expert belief*) bahwa suatu indikator
merupakan gejala valid dari tipe kecerdasan yang bersangkutan.

#### 2.1.2 Struktur Basis Pengetahuan

Basis pengetahuan direpresentasikan dalam format aturan produksi sebagai berikut:

```
IF [indikator/gejala terkonfirmasi] THEN [tipe kecerdasan] CF [nilai]
```

Setiap mahasiswa mengisi kuesioner dengan skala Likert 1–5. Skor ≥ 4 memberikan kontribusi
*evidence* yang signifikan terhadap tipe kecerdasan yang bersangkutan. Sistem mengidentifikasi
sembilan tipe kecerdasan majemuk sesuai teori Gardner yang telah dikembangkan, sebagaimana
ditunjukkan pada Tabel 2.

**Tabel 2.** Tipe kecerdasan majemuk yang diidentifikasi dalam sistem.

| Kode | Tipe Kecerdasan  | Deskripsi Singkat                                          |
|------|------------------|------------------------------------------------------------|
| TK01 | Linguistik       | Kemampuan berbahasa, membaca, menulis, dan bercerita       |
| TK02 | Logis-Matematis  | Kemampuan berpikir logis, analitis, dan matematis          |
| TK03 | Kinestetik       | Kemampuan fisik, koordinasi tubuh, dan keterampilan gerak  |
| TK04 | Visual-Spasial   | Kemampuan visualisasi, navigasi, dan seni visual           |
| TK05 | Musikal          | Kemampuan musikal, ritme, dan kepekaan nada                |
| TK06 | Intrapersonal    | Kemampuan refleksi diri dan kesadaran emosi internal       |
| TK07 | Interpersonal    | Kemampuan sosial, empati, dan komunikasi interpersonal     |
| TK08 | Naturalis        | Kepekaan terhadap alam, hewan, dan lingkungan hidup        |
| TK09 | Eksistensial     | Kepekaan terhadap makna hidup, spiritualitas, dan filsafat |

Secara keseluruhan, basis pengetahuan yang dibangun terdiri dari 86 rule yang mencakup
kesembilan tipe kecerdasan tersebut. Distribusi rule per tipe kecerdasan ditunjukkan pada
Tabel 3.

**Tabel 3.** Distribusi rule basis pengetahuan per tipe kecerdasan.

| Kode | Tipe Kecerdasan  | Jumlah Rule | Rule CF 0.8 | Rule CF 0.6 | Rule CF 0.4 |
|------|------------------|-------------|-------------|-------------|-------------|
| TK01 | Linguistik       | 10          | 3           | 3           | 4           |
| TK02 | Logis-Matematis  | 10          | 3           | 2           | 5           |
| TK03 | Kinestetik       | 10          | 3           | 2           | 5           |
| TK04 | Visual-Spasial   | 10          | 4           | 3           | 3           |
| TK05 | Musikal          | 10          | 5           | 2           | 3           |
| TK06 | Intrapersonal    | 10          | 3           | 2           | 5           |
| TK07 | Interpersonal    | 10          | 4           | 4           | 2           |
| TK08 | Naturalis        | 7           | 2           | 2           | 3           |
| TK09 | Eksistensial     | 9           | 3           | 4           | 2           |
| **Total** | —           | **86**      | **30**      | **24**      | **32**      |

---

### 2.2 Mesin Inferensi Certainty Factor

#### 2.2.1 Konversi Jawaban Likert ke Nilai CF Pengguna

Jawaban kuesioner dalam skala Likert 1–5 dikonversi ke nilai CF pengguna (*CF_user*) menggunakan
pemetaan diskret yang dirancang secara konservatif. Pendekatan ini dipilih agar skor netral
(Likert = 3) tidak menghasilkan akumulasi CF yang berlebihan. Pemetaan yang digunakan adalah
sebagai berikut:

**Tabel 4.** Pemetaan nilai Likert ke CF pengguna.

| Skor Likert | Interpretasi         | CF Pengguna |
|-------------|----------------------|-------------|
| 1           | Sangat tidak setuju  | 0.0         |
| 2           | Tidak setuju         | 0.0         |
| 3           | Netral               | 0.1         |
| 4           | Setuju               | 0.5         |
| 5           | Sangat setuju        | 1.0         |

Hanya skor Likert 4 dan 5 yang memberikan kontribusi *evidence* yang signifikan terhadap
inferensi kecerdasan.

#### 2.2.2 Perhitungan CF Evidence per Rule

Untuk setiap rule yang aktif, nilai CF *evidence* dihitung sebagai perkalian antara CF rule
(nilai keyakinan pakar dari basis pengetahuan) dan CF pengguna (hasil konversi jawaban Likert),
sebagaimana ditunjukkan pada Persamaan (1).

*CF_evidence* = *CF_rule* × *CF_user*   (1)

di mana *CF_rule* adalah nilai keyakinan pakar untuk rule yang bersangkutan (0.4, 0.6, atau 0.8),
dan *CF_user* adalah nilai CF pengguna hasil konversi dari skor Likert.

#### 2.2.3 Kombinasi CF Secara Sekuensial

Nilai CF *evidence* dari seluruh rule yang aktif untuk satu tipe kecerdasan dikombinasikan
secara sekuensial menggunakan formula kombinasi CF standar sebagaimana ditunjukkan pada
Persamaan (2).

*CF_combined* = *CF*₁ + *CF*₂ × (1 − *CF*₁)   (2)

di mana *CF*₁ adalah nilai CF kumulatif sebelumnya dan *CF*₂ adalah nilai CF *evidence* dari
rule berikutnya. Proses ini diulang secara berurutan (*forward chaining*) untuk semua rule
yang memiliki *CF_evidence* > 0.

Diagram alur proses inferensi CF untuk satu tipe kecerdasan ditunjukkan pada Gambar 2.

```mermaid
flowchart TD
    A([Mulai: TK_code, Answers]) --> B[Ambil semua rule\nuntuk TK_code]
    B --> C[CF_combined = 0.0]
    C --> D{Masih ada rule?}
    D -->|Ya| E[Ambil rule berikutnya\nrule_id, CF_rule]
    E --> F[Ambil jawaban Likert\nuntuk rule_id]
    F --> G[CF_user = pemetaan\nLikert → CF]
    G --> H[CF_evidence =\nCF_rule × CF_user]
    H --> I{CF_evidence > 0?}
    I -->|Ya| J[CF_combined =\nCF_combined + CF_evidence\n× 1 − CF_combined]
    I -->|Tidak| D
    J --> D
    D -->|Tidak| K[Normalisasi:\nCF_final = CF_combined\n÷ CF_max_teoritis]
    K --> L([Selesai: CF_final])
```

**Gambar 2.** Diagram alur inferensi Certainty Factor untuk satu tipe kecerdasan.

#### 2.2.4 Normalisasi Skor

Untuk memastikan skor CF mencerminkan dominasi relatif antar tipe kecerdasan — bukan nilai
absolut yang cenderung mendekati 1.0 akibat akumulasi CF — dilakukan normalisasi terhadap
skor maksimum teoritis. Skor maksimum teoritis dihitung dengan mengasumsikan seluruh jawaban
Likert bernilai 5 (CF_user = 1.0 untuk semua rule). Normalisasi dilakukan menggunakan
Persamaan (3).

*CF_normalized* = *CF_actual* ÷ *CF_max*   (3)

di mana *CF_actual* adalah skor CF aktual hasil inferensi dan *CF_max* adalah skor CF maksimum
teoritis untuk tipe kecerdasan yang bersangkutan. Hasil normalisasi berada dalam rentang
[0.0, 1.0] dan diurutkan dari nilai tertinggi ke terendah untuk menentukan tipe kecerdasan
dominan.

#### 2.2.5 Penentuan Kecerdasan Dominan

Tiga tipe kecerdasan dengan skor CF tertinggi (*top-3*) ditetapkan sebagai kecerdasan dominan
mahasiswa. Hasil ini kemudian digunakan sebagai input utama untuk modul analisis teks berbasis
AI pada tahap selanjutnya.

---

> **Catatan penulisan:**
> - Persamaan (1), (2), (3) perlu diformat ulang di Word menggunakan Microsoft Equation Editor
>   atau MathType agar variabel tampil dalam format *italic* sesuai aturan ELITS.
> - Diagram Mermaid (Gambar 1 dan 2) perlu di-export ke PNG/SVG menggunakan
>   [Mermaid Live Editor](https://mermaid.live) sebelum dimasukkan ke dokumen Word.
> - Referensi jurnal pada bagian 2.1.1 perlu dilengkapi dengan sitasi IEEE formal.
> - Bagian 2.3 (Modul AI/GPT Engine) dan 2.4 (Antarmuka Pengguna) dapat ditambahkan
>   sesuai kebutuhan artikel.
