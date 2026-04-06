"""
GPT Engine — Feedback Personal via OpenRouter (LangChain)
Menggunakan hasil CF + teks bebas untuk menghasilkan narasi deskriptif.
"""

import os
from langchain_openrouter import ChatOpenRouter
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = """Kamu adalah psikolog pendidikan yang membantu mahasiswa memahami potensi kecerdasan majemuk mereka.
Berikan feedback yang personal, hangat, dan konstruktif dalam Bahasa Indonesia.
Gunakan HANYA data yang diberikan — jangan menambahkan asumsi di luar data.
Struktur output:
1. Ringkasan profil kecerdasan (2-3 kalimat)
2. Kekuatan utama berdasarkan kecerdasan dominan (3-4 poin)
3. Rekomendasi strategi belajar (2-3 poin)
4. Saran pilihan karir yang sesuai (3-5 pilihan)
Gunakan bahasa yang mudah dipahami mahasiswa, hindari jargon psikologi yang berat."""


def build_prompt(dominant: list[dict], free_text: str) -> str:
    """Bangun prompt dari hasil CF dan teks bebas pengguna."""
    intel_summary = "\n".join(
        [f"- {d['nama']}: {d['persentase']}% (CF={d['cf_score']})" for d in dominant]
    )
    prompt = f"""Berikut adalah hasil identifikasi kecerdasan majemuk mahasiswa:

KECERDASAN DOMINAN (dari sistem pakar Certainty Factor):
{intel_summary}

DESKRIPSI DIRI MAHASISWA (teks bebas):
"{free_text}"

Berikan feedback personal yang komprehensif berdasarkan data di atas."""
    return prompt


def get_gpt_feedback(dominant: list[dict], free_text: str) -> str:
    """
    Generate feedback personal menggunakan OpenRouter.

    Args:
        dominant: list hasil get_dominant_intelligences()
        free_text: teks bebas dari pengguna

    Returns:
        string feedback dari model
    """
    llm = ChatOpenRouter(
        model=os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini"),
        api_key=os.getenv("OPENROUTER_API_KEY"),
        temperature=float(os.getenv("OPENROUTER_TEMPERATURE", "0.7")),
        max_tokens=int(os.getenv("OPENROUTER_MAX_TOKENS", "1500")),
    )

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=build_prompt(dominant, free_text)),
    ]

    try:
        response = llm.invoke(messages)
        return response.content
    except Exception as e:
        return f"[Error mengambil feedback GPT: {str(e)}]"
