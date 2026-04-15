"""
GPT Engine — Feedback Personal via OpenRouter (LangChain)
Menggunakan hasil CF + form konteks (opsional) + teks bebas.
"""

import os
from langchain_openrouter import ChatOpenRouter
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv()

# Knowledge Base: Definisi Kecerdasan Majemuk
INTELLIGENCE_DEFINITIONS = {
    "Linguistik": "kemampuan menggunakan kata-kata secara efektif, baik lisan maupun tulisan (contoh: mahir menulis esai, senang berdebat, mudah mengingat lirik lagu)",
    "Logis-Matematis": "kemampuan berpikir logis, menganalisis pola, dan memecahkan masalah matematis (contoh: suka puzzle, mudah memahami statistik, senang eksperimen)",
    "Visual-Spasial": "kemampuan memvisualisasikan objek dan ruang dalam pikiran (contoh: pandai menggambar, mudah membaca peta, senang desain grafis)",
    "Kinestetik": "kemampuan menggunakan tubuh untuk mengekspresikan ide dan perasaan (contoh: terampil olahraga, suka menari, belajar sambil bergerak)",
    "Musikal": "kemampuan mengenali dan menciptakan pola nada, ritme, dan melodi (contoh: mudah mengingat lagu, peka terhadap suara, senang bermain alat musik)",
    "Interpersonal": "kemampuan memahami dan berinteraksi efektif dengan orang lain (contoh: mudah berempati, suka kerja tim, pandai membaca bahasa tubuh)",
    "Intrapersonal": "kemampuan memahami diri sendiri, termasuk emosi dan motivasi (contoh: suka merenung, tahu kekuatan diri, senang jurnal pribadi)",
    "Naturalis": "kemampuan mengenali dan mengklasifikasikan pola di alam (contoh: suka berkebun, peduli lingkungan, mudah membedakan spesies)",
    "Eksistensial": "kemampuan merenungkan pertanyaan filosofis tentang kehidupan (contoh: suka diskusi makna hidup, tertarik spiritualitas, berpikir abstrak)"
}

# Knowledge Base: Teknik Belajar Spesifik per Kecerdasan
LEARNING_TECHNIQUES = {
    "Linguistik": [
        "Cornell Note-Taking: sistem catatan 3 kolom (catatan utama, kata kunci, ringkasan) untuk mengorganisir informasi",
        "Peer Teaching: ajarkan materi ke teman untuk memperdalam pemahaman melalui verbalisasi",
        "Journaling: tulis refleksi belajar setiap hari untuk mengkonsolidasikan pengetahuan"
    ],
    "Logis-Matematis": [
        "Feynman Technique: jelaskan konsep kompleks dengan bahasa sederhana untuk mengidentifikasi gap pemahaman",
        "Problem-Based Learning: fokus pada pemecahan masalah nyata untuk melatih logika",
        "Chunking: pecah informasi besar jadi pola-pola kecil yang mudah diingat"
    ],
    "Visual-Spasial": [
        "Mind Mapping: visualisasi konsep dengan diagram bercabang untuk melihat hubungan antar ide",
        "Sketchnoting: kombinasi gambar dan teks dalam catatan untuk meningkatkan retensi",
        "Color Coding: gunakan warna berbeda untuk kategori informasi yang berbeda"
    ],
    "Kinestetik": [
        "Walk and Learn: belajar sambil berjalan atau bergerak untuk meningkatkan fokus",
        "Hands-on Practice: langsung praktik daripada hanya membaca teori",
        "Role Playing: perankan konsep untuk memahami secara mendalam"
    ],
    "Musikal": [
        "Background Music: gunakan musik instrumental saat belajar untuk meningkatkan konsentrasi",
        "Mnemonic Songs: ubah materi jadi lagu atau ritme untuk memudahkan hafalan",
        "Study Rhythm: buat ritme belajar yang konsisten seperti musik"
    ],
    "Interpersonal": [
        "Study Groups: belajar dalam kelompok untuk diskusi dan berbagi perspektif",
        "Peer Teaching: ajarkan dan belajar dari teman secara bergantian",
        "Collaborative Projects: kerjakan proyek bersama untuk memanfaatkan kekuatan kolektif"
    ],
    "Intrapersonal": [
        "Pomodoro Technique: belajar 25 menit fokus penuh, istirahat 5 menit, untuk menjaga energi mandiri",
        "Self-Reflection: evaluasi pemahaman diri setelah setiap sesi belajar",
        "Goal Setting: tetapkan target belajar personal yang spesifik dan terukur"
    ],
    "Naturalis": [
        "Outdoor Study: belajar di alam terbuka untuk meningkatkan fokus dan kreativitas",
        "Pattern Recognition: cari pola dan klasifikasi dalam materi seperti mengamati alam",
        "Real-world Connection: hubungkan konsep dengan fenomena alam"
    ],
    "Eksistensial": [
        "Socratic Method: ajukan pertanyaan mendalam tentang 'mengapa' di balik konsep",
        "Philosophical Journaling: tulis refleksi tentang makna dan aplikasi materi",
        "Big Picture Thinking: hubungkan detail dengan konteks dan tujuan yang lebih besar"
    ]
}

SYSTEM_PROMPT = """Kamu adalah psikolog pendidikan yang membantu mahasiswa memahami kecerdasan majemuk mereka.
Berikan feedback personal, hangat, dan konstruktif dalam Bahasa Indonesia.
Gunakan HANYA data yang diberikan. Jika konteks tersedia, personalisasi rekomendasi.

Output WAJIB 4 bagian:
1. Ringkasan profil kecerdasan — jelaskan tiap kecerdasan dominan dan kaitkan dengan deskripsi diri
2. Kekuatan utama — breakdown per kecerdasan (2 poin per kecerdasan)
3. Strategi belajar — 3 teknik spesifik dengan nama dan cara implementasi konkret
4. Pilihan karir — 4-5 karir: nama, mengapa cocok, aktivitas sehari-hari

Gunakan bahasa yang mudah dipahami mahasiswa."""


def build_prompt(dominant: list[dict], free_text: str, context: dict | None = None) -> str:
    """
    Bangun prompt dari hasil CF, teks bebas, dan konteks opsional.
    Prompt dijaga ringkas untuk menghindari timeout pada model free tier.
    """
    # Ringkasan kecerdasan dengan definisi singkat
    intel_summary_lines = []
    for d in dominant:
        nama = d['nama']
        definisi = INTELLIGENCE_DEFINITIONS.get(nama, "")
        # Ambil hanya bagian sebelum "(contoh:" agar lebih ringkas
        definisi_singkat = definisi.split("(contoh:")[0].strip()
        intel_summary_lines.append(
            f"- {nama} ({d['persentase']}%, CF={d['cf_score']}): {definisi_singkat}"
        )
    intel_summary = "\n".join(intel_summary_lines)

    # Hanya sertakan 1 teknik per kecerdasan dominan (bukan semua 3)
    techniques_lines = []
    for d in dominant:
        nama = d['nama']
        techniques = LEARNING_TECHNIQUES.get(nama, [])
        if techniques:
            # Ambil nama teknik saja (sebelum ":")
            nama_teknik = techniques[0].split(":")[0]
            techniques_lines.append(f"- {nama}: {nama_teknik}")
    techniques_hint = "\n".join(techniques_lines)

    # Konteks mahasiswa
    context_section = ""
    if context:
        context_lines = []
        if context.get("jurusan", "").strip():
            context_lines.append(f"Jurusan: {context['jurusan'].strip()}")
        if context.get("minat_karir", "").strip():
            context_lines.append(f"Minat karir: {context['minat_karir'].strip()}")
        if context.get("tantangan_belajar", "").strip():
            context_lines.append(f"Tantangan: {context['tantangan_belajar'].strip()}")
        if context_lines:
            context_section = "KONTEKS: " + " | ".join(context_lines) + "\n"

    prompt = f"""Hasil identifikasi kecerdasan majemuk mahasiswa:

KECERDASAN DOMINAN:
{intel_summary}

TEKNIK BELAJAR YANG DISARANKAN:
{techniques_hint}

{context_section}DESKRIPSI DIRI: "{free_text}"

Berikan feedback personal dalam Bahasa Indonesia dengan struktur:
1. Ringkasan profil (jelaskan tiap kecerdasan dominan + contoh nyata dari deskripsi diri)
2. Kekuatan utama (per kecerdasan, 2 poin masing-masing)
3. Strategi belajar (3 teknik spesifik dengan cara implementasi)
4. Pilihan karir (4-5 pilihan: nama, alasan cocok, aktivitas sehari-hari)"""
    return prompt


def get_gpt_feedback(
    dominant: list[dict],
    free_text: str,
    context: dict | None = None,
) -> str:
    """
    Generate feedback personal menggunakan OpenRouter.

    Args:
        dominant: list hasil get_dominant_intelligences()
        free_text: teks bebas dari pengguna
        context: dict opsional {'jurusan', 'minat_karir', 'tantangan_belajar'}

    Returns:
        string feedback dari model, atau pesan error jika gagal
    """
    model = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
    max_tokens = int(os.getenv("OPENROUTER_MAX_TOKENS", "2500"))

    llm = ChatOpenRouter(
        model=model,
        api_key=os.getenv("OPENROUTER_API_KEY"),
        temperature=float(os.getenv("OPENROUTER_TEMPERATURE", "0.7")),
        max_tokens=max_tokens,
    )

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=build_prompt(dominant, free_text, context)),
    ]

    try:
        response = llm.invoke(messages)
        return response.content
    except Exception as e:
        err_str = str(e)
        # HTTP 524 = Cloudflare timeout — model terlalu lambat/besar
        if "524" in err_str:
            return (
                "⚠️ **Feedback GPT tidak tersedia saat ini** (server timeout).\n\n"
                "Kemungkinan penyebab:\n"
                "- Model yang digunakan terlalu besar untuk request ini\n"
                "- Server OpenRouter sedang sibuk\n\n"
                "**Solusi:** Ganti `OPENROUTER_MODEL` di file `.env` ke model yang lebih ringan, "
                "contoh: `openai/gpt-4o-mini` atau `google/gemini-flash-1.5`.\n\n"
                f"_(Skor CF tetap valid di atas — hanya narasi GPT yang tidak tersedia)_"
            )
        # Error umum lainnya
        return (
            f"⚠️ **Feedback GPT tidak tersedia**: {err_str}\n\n"
            "_(Skor CF tetap valid di atas)_"
        )
