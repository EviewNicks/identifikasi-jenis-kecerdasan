"""
GPT Engine — Feedback Personal via OpenRouter (LangChain)
Menggunakan hasil CF + form konteks (opsional) + teks bebas.
"""

import os
from langchain_openrouter import ChatOpenRouter
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = """Kamu adalah psikolog pendidikan yang membantu mahasiswa memahami potensi kecerdasan majemuk mereka.
Berikan feedback yang personal, hangat, dan konstruktif dalam Bahasa Indonesia.
Gunakan HANYA data yang diberikan — jangan menambahkan asumsi di luar data.
Jika konteks mahasiswa (jurusan, minat karir, tantangan belajar) tersedia, gunakan untuk mempersonalisasi rekomendasi.
Jika konteks tidak tersedia, berikan rekomendasi umum berdasarkan profil kecerdasan saja.
Struktur output:
1. Ringkasan profil kecerdasan (2-3 kalimat)
2. Kekuatan utama berdasarkan kecerdasan dominan (3-4 poin)
3. Rekomendasi strategi belajar (2-3 poin)
4. Saran pilihan karir yang sesuai (3-5 pilihan)
Gunakan bahasa yang mudah dipahami mahasiswa, hindari jargon psikologi yang berat."""


def build_prompt(dominant: list[dict], free_text: str, context: dict | None = None) -> str:
    """
    Bangun prompt dari hasil CF, teks bebas, dan konteks opsional.

    Args:
        dominant: list hasil get_dominant_intelligences()
        free_text: teks bebas deskripsi diri pengguna
        context: dict opsional dengan key 'jurusan', 'minat_karir', 'tantangan_belajar'
                 Jika None atau semua field kosong, bagian konteks dilewati.

    Returns:
        string prompt siap kirim ke GPT
    """
    intel_summary = "\n".join(
        [f"- {d['nama']}: {d['persentase']}% (CF={d['cf_score']})" for d in dominant]
    )

    # Bangun bagian konteks hanya jika ada data yang diisi
    context_section = ""
    if context:
        context_lines = []
        if context.get("jurusan", "").strip():
            context_lines.append(f"- Jurusan/Prodi: {context['jurusan'].strip()}")
        if context.get("minat_karir", "").strip():
            context_lines.append(f"- Minat karir: {context['minat_karir'].strip()}")
        if context.get("tantangan_belajar", "").strip():
            context_lines.append(f"- Tantangan belajar: {context['tantangan_belajar'].strip()}")

        if context_lines:
            context_section = "\nKONTEKS MAHASISWA (gunakan untuk mempersonalisasi rekomendasi):\n"
            context_section += "\n".join(context_lines) + "\n"
        else:
            context_section = "\nKONTEKS MAHASISWA: Tidak tersedia — berikan rekomendasi umum.\n"
    else:
        context_section = "\nKONTEKS MAHASISWA: Tidak tersedia — berikan rekomendasi umum.\n"

    prompt = f"""Berikut adalah hasil identifikasi kecerdasan majemuk mahasiswa:

KECERDASAN DOMINAN (dari sistem pakar Certainty Factor):
{intel_summary}
{context_section}
DESKRIPSI DIRI MAHASISWA (teks bebas):
"{free_text}"

Berikan feedback personal yang komprehensif berdasarkan data di atas."""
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
    llm = ChatOpenRouter(
        model=os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini"),
        api_key=os.getenv("OPENROUTER_API_KEY"),
        temperature=float(os.getenv("OPENROUTER_TEMPERATURE", "0.7")),
        max_tokens=int(os.getenv("OPENROUTER_MAX_TOKENS", "1500")),
    )

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=build_prompt(dominant, free_text, context)),
    ]

    try:
        response = llm.invoke(messages)
        return response.content
    except Exception as e:
        return f"[Error mengambil feedback GPT: {str(e)}]"
