# Artikel — Bagian METHOD: Modul Analisis Teks Berbasis GPT

> **Target jurnal:** ELITS (Diginus)
> **Bahasa:** Indonesia
> **Catatan:** Diagram Mermaid perlu di-export ke gambar (PNG/SVG) sebelum dimasukkan ke Word.

---

## 2.3 Modul Analisis Teks Berbasis GPT

### 2.3.1 Arsitektur dan Alur Proses

Modul analisis teks berbasis GPT (*GPT Engine*) merupakan komponen hybrid yang mengubah hasil kuantitatif dari mesin inferensi CF menjadi narasi personal yang mudah dipahami mahasiswa. Modul ini mengintegrasikan model kecerdasan buatan generatif (GPT-4o-mini) dengan basis pengetahuan terstruktur untuk menghasilkan feedback yang kontekstual namun tetap konsisten.

Arsitektur GPT Engine dirancang dalam empat tahap utama sebagaimana ditunjukkan pada Gambar 3.

```mermaid
flowchart TD
    A([Input: Top-3 CF + Konteks]) --> B[Knowledge Base\nInjection]
    B --> C[Prompt\nEngineering]
    C --> D[GPT-4o-mini\nAPI Call]
    D --> E([Output: Feedback\nPersonal 4 Bagian])
    
    B1[INTELLIGENCE_DEFINITIONS\n9 tipe kecerdasan] -.-> B
    B2[LEARNING_TECHNIQUES\n27 teknik belajar] -.-> B
    
    C1[System Prompt:\nPeran & Struktur] -.-> C
    C2[User Prompt:\nData + Instruksi] -.-> C
    
    D1[Temperature: 0.7] -.-> D
    D2[Max Tokens: 2500] -.-> D
```

**Gambar 3.** Arsitektur modul analisis teks berbasis GPT.

Proses dimulai dengan menerima tiga input utama: (1) skor CF top-3 dominan dari mesin inferensi, (2) konteks mahasiswa (jurusan, minat karir, tantangan belajar), dan (3) teks bebas deskripsi diri. Ketiga input ini kemudian diperkaya dengan basis pengetahuan terstruktur sebelum dikirim ke model GPT.

### 2.3.2 Basis Pengetahuan Terstruktur

Untuk mengurangi risiko halusinasi dan memastikan konsistensi output, sistem menggunakan basis pengetahuan terstruktur yang terdiri dari dua komponen utama:

**1. Definisi Kecerdasan (*INTELLIGENCE_DEFINITIONS*)**

Berisi definisi formal untuk kesembilan tipe kecerdasan majemuk beserta contoh perilaku konkret. Definisi ini di-inject ke dalam prompt untuk memastikan GPT menggunakan interpretasi yang konsisten dengan teori Gardner.

**2. Teknik Belajar (*LEARNING_TECHNIQUES*)**

Berisi 27 teknik pembelajaran yang dipetakan ke masing-masing tipe kecerdasan (3 teknik per tipe). Setiap teknik dilengkapi dengan nama formal dan deskripsi implementasi. Tabel 5 menunjukkan distribusi teknik belajar per tipe kecerdasan.

**Tabel 5.** Distribusi teknik pembelajaran per tipe kecerdasan.

| Tipe Kecerdasan | Contoh Teknik Pembelajaran |
|-----------------|----------------------------|
| Linguistik | Cornell Note-Taking, Peer Teaching, Journaling |
| Logis-Matematis | Feynman Technique, Problem-Based Learning, Chunking |
| Visual-Spasial | Mind Mapping, Sketchnoting, Color Coding |
| Kinestetik | Walk and Learn, Hands-on Practice, Role Playing |
| Musikal | Background Music, Mnemonic Songs, Study Rhythm |
| Interpersonal | Study Groups, Peer Teaching, Collaborative Projects |
| Intrapersonal | Pomodoro Technique, Self-Reflection, Goal Setting |
| Naturalis | Outdoor Study, Pattern Recognition, Real-world Connection |
| Eksistensial | Socratic Method, Philosophical Journaling, Big Picture Thinking |

Basis pengetahuan ini bersifat modular dan dapat diperbarui tanpa mengubah kode program, sehingga memudahkan maintenance dan pengembangan sistem.

### 2.3.3 Prompt Engineering

Prompt dirancang dalam dua lapisan: *system prompt* dan *user prompt*.

**System Prompt** mendefinisikan peran model sebagai psikolog pendidikan dan menetapkan struktur output wajib yang terdiri dari empat bagian:
1. Ringkasan profil kecerdasan (2-3 paragraf)
2. Kekuatan utama per tipe kecerdasan dominan
3. Rekomendasi strategi belajar (3-5 teknik spesifik)
4. Brainstorming pilihan karir (5-7 opsi dengan reasoning)

**User Prompt** berisi data aktual mahasiswa yang telah diperkaya dengan basis pengetahuan. Proses pembangunan user prompt dilakukan melalui fungsi `build_prompt()` yang:
- Menyisipkan definisi kecerdasan untuk top-3 dominan
- Menyisipkan teknik belajar yang relevan
- Memformat konteks mahasiswa (jurusan, minat, tantangan)
- Menambahkan teks bebas deskripsi diri
- Memberikan instruksi eksplisit untuk menggunakan knowledge base

### 2.3.4 Konfigurasi Model

Sistem menggunakan model GPT-4o-mini melalui OpenRouter API dengan konfigurasi sebagaimana ditunjukkan pada Tabel 6.

**Tabel 6.** Konfigurasi model GPT untuk feedback personal.

| Parameter | Nilai | Justifikasi |
|-----------|-------|-------------|
| Model | gpt-4o-mini | Cost-effective dengan kualitas output tinggi |
| Temperature | 0.7 | Balance antara kreativitas dan konsistensi |
| Max Tokens | 2500 | Cukup untuk feedback lengkap (~1200 kata) |
| Top-p | 1.0 | Sampling penuh untuk variasi natural |

Nilai temperature 0.7 dipilih untuk menyeimbangkan antara variasi output (agar tidak terasa robotik) dan konsistensi (agar tetap mengikuti struktur yang ditetapkan). Max tokens 2500 memastikan feedback dapat mencakup keempat bagian secara lengkap tanpa terpotong.

### 2.3.5 Struktur Output

Output yang dihasilkan berupa teks markdown terstruktur dengan panjang rata-rata 1200 kata, terdiri dari:

**Bagian 1: Ringkasan Profil Kecerdasan**
- Definisi ketiga kecerdasan dominan
- Contoh perilaku konkret berdasarkan teks bebas mahasiswa
- Interpretasi kombinasi kecerdasan

**Bagian 2: Kekuatan Utama**
- Breakdown kekuatan spesifik per tipe kecerdasan
- Dikaitkan dengan konteks jurusan dan minat mahasiswa
- Menggunakan evidence dari jawaban kuesioner

**Bagian 3: Rekomendasi Strategi Belajar**
- 3-5 teknik pembelajaran dari basis pengetahuan
- Penjelasan cara implementasi untuk setiap teknik
- Disesuaikan dengan tantangan belajar yang dihadapi

**Bagian 4: Brainstorming Pilihan Karir**
- 5-7 opsi karir dengan reasoning lengkap
- Penjelasan kecerdasan mana yang digunakan
- Contoh aktivitas sehari-hari di karir tersebut
- Disesuaikan dengan minat karir yang dinyatakan

### 2.3.6 Keunggulan Pendekatan Hybrid

Pendekatan hybrid yang mengombinasikan mesin inferensi CF dengan modul GPT memberikan beberapa keunggulan:

1. **Objektif + Kontekstual**: Skor CF memberikan pengukuran objektif, sementara GPT memberikan interpretasi kontekstual yang personal.

2. **Konsisten + Adaptif**: Basis pengetahuan terstruktur memastikan konsistensi definisi dan rekomendasi, sementara model generatif memungkinkan adaptasi terhadap konteks unik setiap mahasiswa.

3. **Terukur + Relatable**: Output kuantitatif (persentase CF) tetap ditampilkan untuk keperluan analisis, namun dilengkapi narasi yang mudah dipahami untuk keperluan praktis.

4. **Explainable**: Setiap rekomendasi dapat ditelusuri ke sumbernya dalam basis pengetahuan, sehingga sistem tetap transparan dan dapat diaudit.

Kombinasi ini mengatasi keterbatasan sistem pakar tradisional yang outputnya sulit dipahami pengguna awam, sekaligus mengurangi risiko halusinasi yang umum terjadi pada model generatif murni.

---

> **Catatan penulisan:**
> - Diagram Mermaid (Gambar 3) perlu di-export ke PNG/SVG menggunakan [Mermaid Live Editor](https://mermaid.live) sebelum dimasukkan ke dokumen Word.
> - Tabel 5 dan 6 dapat disesuaikan formatnya sesuai template ELITS.
> - Referensi untuk model GPT-4o-mini dan OpenRouter API perlu ditambahkan di daftar pustaka.
> - Bagian 2.4 (Antarmuka Pengguna) dapat ditambahkan jika diperlukan untuk melengkapi section Method.
------- | ------------- | ---------------------------------------------- | -------------------------------------------- | ----- |