# Knowledge Base — Indikator Kecerdasan Majemuk (Konsolidasi + Nilai CF)

Basis pengetahuan ini mengkonsolidasi indikator dari 5 jurnal referensi menjadi rule-rule
yang siap digunakan oleh CF Engine. Indikator yang semantically sama digabung menjadi satu
rule dengan nilai CF berdasarkan tingkat konsensus antar jurnal.

---

## Konvensi Nilai CF

| Muncul di | Nilai CF |
|-----------|----------|
| 3+ jurnal | 0.8      |
| 2 jurnal  | 0.6      |
| 1 jurnal  | 0.4      |

Formula kombinasi CF (sequential):
```
| Tcombined = CF1 + CF2 × (1 − CF1)
```

---

## Peta Tipe Kecerdasan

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

## TK01 — Linguistik

> Catatan: Indikator Jurnal 1 (anak usia dini) tidak digunakan karena tidak relevan untuk mahasiswa.

| Kode Rule | Pernyataan Kuesioner (Skala Likert 1–5)              | Sumber Jurnal          | CF  |
| -----------| ------------------------------------------------------| ------------------------| -----|
| TK01-R01  | Saya suka membaca buku atau artikel                  | J2_C2, J3_P60, J5_P5   | 0.8 |
| TK01-R02  | Saya suka bercerita atau berbicara kepada orang lain | J2_C1, J5_P7           | 0.6 |
| TK01-R03  | Saya mudah mengarang atau menulis cerita/puisi       | J3_P06, J5_P3          | 0.6 |
| TK01-R04  | Saya suka mempelajari kata-kata atau bahasa baru     | J3_P52, J5_P6, J4_C006 | 0.8 |
| TK01-R05  | Saya mudah memahami dan mengingat kata-kata baru     | J5_P8, J4_C005         | 0.6 |
| TK01-R06  | Saya suka diskusi atau debat                         | J3_P33                 | 0.4 |
| TK01-R07  | Saya memperhatikan cara orang lain menggunakan kata  | J3_P08                 | 0.4 |
| TK01-R08  | Saya suka teka-teki kata atau permainan bahasa       | J3_P09, J4_C006        | 0.6 |
| TK01-R09  | Saya mudah mengingat kutipan atau lirik              | J3_P23                 | 0.4 |
| TK01-R10  | Saya menyukai pelajaran bahasa                       | J3_P31, J5_P1, J5_P4   | 0.8 |

---

## TK02 — Logis-Matematis

> Catatan: Indikator Jurnal 1 (anak usia dini) tidak digunakan karena tidak relevan untuk mahasiswa.

| Kode Rule | Pernyataan Kuesioner (Skala Likert 1–5)             | Sumber Jurnal          | CF  |
| -----------| -----------------------------------------------------| ------------------------| -----|
| TK02-R01  | Saya suka matematika atau berhitung                 | J2_C6, J3_P54, J5_P9   | 0.8 |
| TK02-R02  | Saya menyukai pelajaran sains atau IPA              | J5_P10, J5_P16         | 0.6 |
| TK02-R03  | Saya suka permainan logika atau strategi            | J2_C5, J3_P11, J4_C003 | 0.8 |
| TK02-R04  | Saya mudah melakukan perhitungan di kepala          | J3_P29, J3_P49, J5_P15 | 0.8 |
| TK02-R05  | Saya mudah mengingat angka atau statistik           | J3_P40, J5_P11         | 0.6 |
| TK02-R06  | Saya suka sesuatu yang sistematis dan teratur       | J3_P20, J3_P10         | 0.6 |
| TK02-R07  | Saya sering mengajukan pertanyaan sebab-akibat      | J4_C004                | 0.4 |
| TK02-R08  | Saya senang bekerja dengan data atau angka          | J5_P12                 | 0.4 |
| TK02-R09  | Saya tertarik mempelajari komputer atau pemrograman | J5_P13                 | 0.4 |
| TK02-R10  | Saya berpikir dengan mempertimbangkan konsekuensi   | J3_P32                 | 0.4 |

---

## TK03 — Kinestetik

> Catatan: Indikator Jurnal 1 (anak usia dini) tidak digunakan karena tidak relevan untuk mahasiswa.

| Kode Rule | Pernyataan Kuesioner (Skala Likert 1–5)              | Sumber Jurnal              | CF   |
|-----------|------------------------------------------------------|----------------------------|------|
| TK03-R01  | Saya menyukai olahraga atau aktivitas fisik          | J2_C28, J3_P15, J5_P28     | 0.8  |
| TK03-R02  | Saya aktif bergerak dan mudah bosan jika diam        | J2_C26, J4_C013, J5_P25    | 0.8  |
| TK03-R03  | Saya memiliki keterampilan atau prestasi di olahraga | J4_C014, J5_P26, J5_P27    | 0.8  |
| TK03-R04  | Saya belajar lebih baik dengan mencoba langsung      | J3_P47                     | 0.4  |
| TK03-R05  | Saya pandai membuat sesuatu dengan tangan            | J3_P38, J3_P45             | 0.6  |
| TK03-R06  | Saya suka aktivitas di luar ruangan                  | J5_P30                     | 0.4  |
| TK03-R07  | Saya memiliki koordinasi tubuh yang baik             | J3_P07, J4_C015            | 0.6  |
| TK03-R08  | Saya lebih suka berpartisipasi olahraga daripada menonton | J5_P31                | 0.4  |
| TK03-R09  | Saya suka menirukan gerakan atau tarian              | J2_C27                     | 0.4  |
| TK03-R10  | Saya lebih banyak bergerak saat belajar              | J5_P29                     | 0.4  |

---

## TK04 — Visual-Spasial

> Catatan: Indikator Jurnal 1 (anak usia dini) tidak digunakan karena tidak relevan untuk mahasiswa.

| Kode Rule | Pernyataan Kuesioner (Skala Likert 1–5)              | Sumber Jurnal              | CF   |
|-----------|------------------------------------------------------|----------------------------|------|
| TK04-R01  | Saya suka menggambar atau melukis                    | J2_C10, J4_C011, J5_P18    | 0.8  |
| TK04-R02  | Saya mudah membaca peta atau navigasi                | J2_C7, J3_P61, J5_P17      | 0.8  |
| TK04-R03  | Saya lebih mudah belajar dengan gambar atau diagram  | J2_C9, J3_P68, J5_P20      | 0.8  |
| TK04-R04  | Saya suka membuat sketsa saat berpikir               | J3_P26, J5_P21             | 0.6  |
| TK04-R05  | Saya mudah membayangkan objek dari berbagai sudut    | J3_P44, J3_P48             | 0.6  |
| TK04-R06  | Saya mudah mengingat lokasi atau tempat              | J3_P24, J3_P67, J5_P24     | 0.8  |
| TK04-R07  | Saya mudah memahami grafik dan bagan                 | J3_P21, J5_P22             | 0.6  |
| TK04-R08  | Saya suka seni visual atau desain                    | J3_P59                     | 0.4  |
| TK04-R09  | Saya suka permainan tiga dimensi atau puzzle spasial | J2_C8                      | 0.4  |
| TK04-R10  | Saya mudah mengenali bentuk dan ruang                | J5_P23                     | 0.4  |

---

## TK05 — Musikal

| Kode Rule | Pernyataan Kuesioner (Skala Likert 1–5)              | Sumber Jurnal              | CF   |
|-----------|------------------------------------------------------|----------------------------|------|
| TK05-R01  | Saya suka mendengarkan musik                         | J1_P22, J2_C13, J3_P25     | 0.8  |
| TK05-R02  | Saya bisa memainkan alat musik                       | J1_P24, J3_P02, J5_P40     | 0.8  |
| TK05-R03  | Saya suka bernyanyi                                  | J2_C11, J3_P66, J5_P39     | 0.8  |
| TK05-R04  | Saya mudah mengingat dan mengenali lagu              | J4_C010, J5_P33, J5_P38    | 0.8  |
| TK05-R05  | Saya mudah memahami irama atau melodi                | J2_C12, J4_C009, J5_P34    | 0.8  |
| TK05-R06  | Saya sering menyanyikan lagu dalam pikiran           | J3_P04, J5_P36             | 0.6  |
| TK05-R07  | Musik sangat memengaruhi suasana hati saya           | J3_P13, J3_P18             | 0.6  |
| TK05-R08  | Saya dapat mendeteksi nada yang tidak tepat          | J5_P35                     | 0.4  |
| TK05-R09  | Saya suka mengikuti irama saat beraktivitas          | J5_P37                     | 0.4  |
| TK05-R10  | Saya mengenali suara tanpa harus melihat sumbernya   | J3_P30                     | 0.4  |

---

## TK06 — Intrapersonal

| Kode Rule | Pernyataan Kuesioner (Skala Likert 1–5)              | Sumber Jurnal              | CF   |
|-----------|------------------------------------------------------|----------------------------|------|
| TK06-R01  | Saya mengenali kelebihan dan kekurangan diri sendiri | J3_P28, J5_P51, J5_P56     | 0.8  |
| TK06-R02  | Saya memiliki rencana dan tujuan hidup yang jelas    | J3_P41, J5_P50, J5_P53     | 0.8  |
| TK06-R03  | Saya suka menyendiri untuk berpikir atau refleksi    | J2_C19, J3_P69, J5_P54     | 0.8  |
| TK06-R04  | Saya memiliki rasa percaya diri yang kuat            | J1_P29, J5_P49             | 0.6  |
| TK06-R05  | Saya mandiri dan tidak mudah terpengaruh orang lain  | J2_C20, J4_C020            | 0.6  |
| TK06-R06  | Saya suka melakukan refleksi diri                    | J5_P55                     | 0.4  |
| TK06-R07  | Saya tahu perasaan dan emosi diri sendiri            | J3_P55                     | 0.4  |
| TK06-R08  | Saya tertarik pada tes kepribadian atau psikologi    | J3_P16                     | 0.4  |
| TK06-R09  | Saya suka berpikir sebelum bertindak                 | J5_P52                     | 0.4  |
| TK06-R10  | Saya menulis jurnal atau diary untuk refleksi        | J3_P57                     | 0.4  |

---

## TK07 — Interpersonal

| Kode Rule | Pernyataan Kuesioner (Skala Likert 1–5)              | Sumber Jurnal              | CF   |
|-----------|------------------------------------------------------|----------------------------|------|
| TK07-R01  | Saya mudah bergaul dan berkenalan dengan orang baru  | J2_C18, J3_P46, J4_C016, J5_P44 | 0.8 |
| TK07-R02  | Saya suka membantu orang lain                        | J1_P33, J3_P36, J5_P45     | 0.8  |
| TK07-R03  | Saya memiliki kemampuan memimpin                     | J2_C16, J5_P47             | 0.6  |
| TK07-R04  | Saya peka terhadap perasaan orang lain               | J2_C17, J3_P43, J4_C017    | 0.8  |
| TK07-R05  | Saya suka memberi saran atau masukan kepada orang lain | J2_C15, J5_P42           | 0.6  |
| TK07-R06  | Saya sering menjadi tempat curhat orang lain         | J5_P46, J3_P70             | 0.6  |
| TK07-R07  | Saya mudah beradaptasi di lingkungan sosial baru     | J4_C016, J5_P48            | 0.6  |
| TK07-R08  | Saya suka kegiatan sosial atau kerja tim             | J4_C018, J5_P41, J3_P65    | 0.8  |
| TK07-R09  | Saya peka terhadap bahasa tubuh orang lain           | J3_P58                     | 0.4  |
| TK07-R10  | Saya pandai meyakinkan atau mempengaruhi orang lain  | J3_P14, J3_P27             | 0.6  |

---

## TK08 — Naturalis

> Catatan: Indikator Jurnal 1 (anak usia dini) sebagian besar tidak relevan untuk mahasiswa, hanya diambil yang relevan.

| Kode Rule | Pernyataan Kuesioner (Skala Likert 1–5)              | Sumber Jurnal              | CF   |
|-----------|------------------------------------------------------|----------------------------|------|
| TK08-R01  | Saya menyukai hewan dan suka mengamati perilakunya   | J2_C23, J4_C022, J5_P57, J5_P60 | 0.8 |
| TK08-R02  | Saya peduli terhadap lingkungan hidup                | J4_C023, J5_P62, J5_P64    | 0.8  |
| TK08-R03  | Saya suka berkebun atau merawat tanaman              | J4_C024, J5_P58            | 0.6  |
| TK08-R04  | Saya suka beraktivitas di alam terbuka               | J2_C24, J5_P63             | 0.6  |
| TK08-R05  | Saya tertarik mengamati alam dan lingkungan sekitar  | J2_C25                     | 0.4  |
| TK08-R06  | Saya senang memiliki hewan peliharaan                | J5_P59                     | 0.4  |
| TK08-R07  | Saya mampu membedakan jenis hewan atau tanaman       | J5_P61                     | 0.4  |

---

## TK09 — Eksistensial / Spiritual

> Catatan: Indikator Jurnal 1 (anak usia dini) diambil yang relevan untuk mahasiswa.

| Kode Rule | Pernyataan Kuesioner (Skala Likert 1–5)              | Sumber Jurnal              | CF   |
|-----------|------------------------------------------------------|----------------------------|------|
| TK09-R01  | Saya sering memikirkan makna dan tujuan kehidupan    | J2_C29, J4_C027, J5_P69    | 0.8  |
| TK09-R02  | Saya mengutamakan nilai agama atau keyakinan dalam hidup | J1_P41, J4_C025, J5_P68 | 0.8 |
| TK09-R03  | Saya taat beribadah dan aktif dalam kegiatan keagamaan | J4_C026, J1_P43          | 0.6  |
| TK09-R04  | Saya suka membaca filsafat atau buku tentang makna hidup | J5_P70, J5_P67          | 0.6  |
| TK09-R05  | Saya memiliki minat pada praktik spiritual atau meditasi | J3_P12, J5_P66, J5_P72  | 0.8  |
| TK09-R06  | Saya suka bertanya tentang hakikat atau keberadaan sesuatu | J2_C30, J2_C31         | 0.6  |
| TK09-R07  | Saya tertarik mempelajari sejarah dan budaya         | J5_P65, J5_P67             | 0.6  |
| TK09-R08  | Saya memiliki kesadaran diri yang tinggi             | J5_P71                     | 0.4  |
| TK09-R09  | Saya menghormati keyakinan dan agama orang lain      | J1_P44                     | 0.4  |

---

## Ringkasan Jumlah Rule per Tipe Kecerdasan

| Kode      | Tipe Kecerdasan                                    | Jumlah Rule |
| -----------| ----------------------------------------------------| -------------|
| TK01      | Linguistik                                         | 10          |
| TK02      | Logis-Matematis                                    | 10          |
| TK03      | Kinestetik                                         | 10          |
| TK04      | Visual-Spasial                                     | 10          |
| TK05      | Musikal                                            | 10          |
| TK06      | Intrapersonal                                      | 10          |
| TK07      | Interpersonal                                      | 10          |
| TK08      | Naturalis                                          | 7           |
| TK09      | Eksistensial                                       | 9           |
| **Total** |                                                    | **86**      |

