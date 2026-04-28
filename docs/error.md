# Artikel — Bagian METHOD: Modul Analisis Teks Berbasis GPT (Versi Ringkas)

> **Target jurnal:** ELITS (Diginus)
> **Bahasa:** Indonesia
> **Catatan:** Diagram Mermaid perlu di-export ke gambar (PNG/SVG) sebelum dimasukkan ke Word.

---

## 2.3 Modul Analisis Teks Berbasis GPT

### 2.3.1 Tujuan dan Arsitektur

Modul analisis teks berbasis GPT (*GPT Engine*) berfungsi mengubah hasil kuantitatif dari mesin inferensi CF menjadi narasi personal yang mudah dipahami mahasiswa. Modul ini mengintegrasikan model kecerdasan buatan generatif (GPT-4o-mini) dengan basis pengetahuan terstruktur untuk menghasilkan feedback yang kontekstual namun tetap konsisten.

Arsitektur sistem terdiri dari empat tahap: (1) penerimaan input (skor CF top-3, konteks mahasiswa, deskripsi diri), (2) pengayaan data dengan basis pengetahuan, (3) pembangunan prompt terstruktur, dan (4) generasi feedback melalui model GPT. Alur proses ditunjukkan pada Gambar 3.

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

### 2.3.2 Basis Pengetahuan Terstruktur

Untuk mengurangi risiko halusinasi dan memastikan konsistensi output, sistem menggunakan basis pengetahuan terstruktur yang terdiri dari: (1) definisi formal kesembilan tipe kecerdasan majemuk sesuai teori Gardner, dan (2) 27 teknik pembelajaran yang dipetakan ke masing-masing tipe kecerdasan (3 teknik per tipe). Basis pengetahuan ini di-inject ke dalam prompt untuk memastikan model GPT menggunakan interpretasi yang konsisten. Tabel 5 menunjukkan distribusi teknik belajar per tipe kecerdasan.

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

### 2.3.3 Konfigurasi Model dan Output

Sistem menggunakan model GPT-4o-mini dengan konfigurasi temperature 0.7 untuk menyeimbangkan kreativitas dan konsistensi, serta max tokens 2500 untuk menghasilkan feedback lengkap (~1200 kata). Konfigurasi lengkap ditunjukkan pada Tabel 6.

**Tabel 6.** Konfigurasi model GPT untuk feedback personal.

| Parameter | Nilai | Justifikasi |
|-----------|-------|-------------|
| Model | gpt-4o-mini | Cost-effective dengan kualitas output tinggi |
| Temperature | 0.7 | Balance antara kreativitas dan konsistensi |
| Max Tokens | 2500 | Cukup untuk feedback lengkap (~1200 kata) |
| Top-p | 1.0 | Sampling penuh untuk variasi natural |

Output yang dihasilkan berupa teks terstruktur dengan empat bagian: (1) ringkasan profil kecerdasan dengan definisi dan contoh perilaku konkret, (2) breakdown kekuatan spesifik per tipe kecerdasan yang dikaitkan dengan konteks mahasiswa, (3) rekomendasi 3-5 teknik pembelajaran dari basis pengetahuan dengan cara implementasi, dan (4) brainstorming 5-7 pilihan karir dengan reasoning lengkap yang disesuaikan dengan minat mahasiswa.
