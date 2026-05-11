# Artikel — Bagian HASIL DAN PEMBAHASAN: model AI Engine

> **Target jurnal:** ELITS (Diginus)
> **Bahasa:** Indonesia

---

## 3. HASIL DAN PEMBAHASAN

### 3.1 Hasil Implementasi model AI Engine

Modul AI Engine berhasil diimplementasikan untuk menghasilkan feedback personal berdasarkan hasil inferensi CF. Sistem menghasilkan output terstruktur dengan panjang rata-rata 1200 kata dalam waktu respons 7-10 detik per mahasiswa. Output terdiri dari empat bagian utama: (1) ringkasan profil kecerdasan dengan definisi dan contoh perilaku konkret, (2) breakdown kekuatan spesifik per tipe kecerdasan yang dikaitkan dengan konteks mahasiswa, (3) rekomendasi 3-5 teknik pembelajaran spesifik dengan cara implementasi, dan (4) brainstorming 5-7 pilihan karir dengan reasoning lengkap yang disesuaikan dengan minat mahasiswa.


Tabel 8 menunjukkan perbandingan antara tiga pendekatan sistem: pure CF, pure AI, dan hybrid (CF + AI) yang diimplementasikan dalam penelitian ini.

**Tabel 8.** Perbandingan pendekatan sistem pakar untuk identifikasi kecerdasan.

| Aspek | Pure CF | Pure AI | Hybrid (CF + AI) |
|-------|---------|----------|-------------------|
| Objektifitas | Tinggi | Rendah | Tinggi |
| Kontekstualitas | Rendah | Tinggi | Tinggi |
| Konsistensi | Tinggi | Rendah | Tinggi |
| Explainability | Sedang | Rendah | Tinggi |
| Kemudahan dipahami | Rendah | Tinggi | Tinggi |

Pendekatan hybrid menggabungkan keunggulan kedua metode: objektifitas dan konsistensi dari CF Engine, serta kontekstualitas dan kemudahan dipahami dari AI Engine. Sistem pure CF menghasilkan skor numerik yang objektif namun sulit diinterpretasi oleh pengguna awam. Sistem pure AI menghasilkan narasi yang mudah dipahami namun rentan terhadap halusinasi dan inkonsistensi. Pendekatan hybrid mengatasi kedua keterbatasan tersebut dengan menggunakan CF untuk pengukuran objektif dan AI dengan basis pengetahuan terstruktur untuk interpretasi kontekstual.


Implementasi model AI Engine memiliki beberapa limitasi yang perlu dipertimbangkan. Pertama, sistem bergantung pada API eksternal (OpenRouter) yang menimbulkan risiko ketersediaan layanan dan biaya operasional (~$0.001 per mahasiswa). Mitigasi dilakukan dengan error handling yang memastikan sistem tidak crash dan skor CF tetap ditampilkan meskipun AI gagal. Kedua, meskipun basis pengetahuan meningkatkan konsistensi, output AI tetap memiliki variabilitas karena sifat generatif model (temperature = 0.7). Hal ini merupakan trade-off yang disengaja untuk menghindari output yang terasa robotik. Ketiga, sistem saat ini hanya mendukung Bahasa Indonesia, membatasi penggunaan untuk konteks internasional. Keempat, sistem tidak memiliki mekanisme pembelajaran adaptif—mahasiswa dengan profil CF yang sama akan menerima feedback yang serupa tanpa mempertimbangkan interaksi sebelumnya.


---
