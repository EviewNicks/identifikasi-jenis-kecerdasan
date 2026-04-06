"""
Sistem Pakar Hybrid — Identifikasi Kecerdasan Majemuk Mahasiswa
Metode: Certainty Factor (CF) + Analisis Teks Berbasis GPT
UI: Streamlit
"""

import streamlit as st
import plotly.graph_objects as go
from engine.knowledge_base import RULES, INTELLIGENCE_TYPES
from engine.cf_engine import run_inference, get_dominant_intelligences
from engine.gpt_engine import get_gpt_feedback

st.set_page_config(
    page_title="Identifikasi Kecerdasan Majemuk",
    page_icon="🧠",
    layout="wide",
)

st.title("🧠 Sistem Pakar Identifikasi Kecerdasan Majemuk")
st.caption("Berbasis Certainty Factor (CF) + Analisis Teks GPT | Teori Howard Gardner")

# ── Sidebar info ──────────────────────────────────────────────
with st.sidebar:
    st.header("Petunjuk Pengisian")
    st.markdown("""
    1. Isi **semua pernyataan** pada kuesioner
    2. Pilih skala **1–5** sesuai kondisi Anda:
       - 1 = Sangat Tidak Setuju
       - 2 = Tidak Setuju
       - 3 = Netral
       - 4 = Setuju
       - 5 = Sangat Setuju
    3. Isi **deskripsi diri** secara jujur
    4. Klik **Analisis** untuk melihat hasil
    """)
    st.divider()
    st.caption("Sistem ini menggunakan metode Certainty Factor untuk inferensi dan GPT untuk feedback personal.")

# ── Form kuesioner ────────────────────────────────────────────
with st.form("kuesioner"):
    answers: dict[str, int] = {}

    for tk_code, tk_name in INTELLIGENCE_TYPES.items():
        st.subheader(f"{tk_code} — {tk_name}")
        rules = RULES[tk_code]
        cols = st.columns(2)
        for i, rule in enumerate(rules):
            with cols[i % 2]:
                answers[rule["id"]] = st.slider(
                    label=rule["question"],
                    min_value=1,
                    max_value=5,
                    value=3,
                    key=rule["id"],
                )
        st.divider()

    st.subheader("📝 Deskripsi Diri")
    free_text = st.text_area(
        label="Ceritakan tentang diri Anda: hobi, kegiatan yang Anda sukai, cara belajar, dan impian karir Anda.",
        height=150,
        placeholder="Contoh: Saya suka membaca dan menulis, sering memimpin diskusi kelompok, dan bermimpi menjadi jurnalis...",
    )

    submitted = st.form_submit_button("🔍 Analisis Kecerdasan Saya", use_container_width=True)

# ── Hasil analisis ────────────────────────────────────────────
if submitted:
    if not free_text.strip():
        st.warning("Mohon isi deskripsi diri terlebih dahulu.")
        st.stop()

    with st.spinner("Menghitung skor Certainty Factor..."):
        scores = run_inference(answers)
        dominant = get_dominant_intelligences(scores, top_n=3)

    st.success("Analisis selesai!")
    st.header("📊 Hasil Identifikasi Kecerdasan")

    col1, col2 = st.columns([1, 1])

    # Radar chart
    with col1:
        st.subheader("Profil Kecerdasan (Radar)")
        labels = [INTELLIGENCE_TYPES[k] for k in scores]
        values = [scores[k] * 100 for k in scores]

        fig = go.Figure(data=go.Scatterpolar(
            r=values + [values[0]],
            theta=labels + [labels[0]],
            fill="toself",
            line_color="#4F8BF9",
            fillcolor="rgba(79, 139, 249, 0.2)",
        ))
        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
            showlegend=False,
            height=400,
        )
        st.plotly_chart(fig, use_container_width=True)

    # Skor CF tabel
    with col2:
        st.subheader("Skor CF per Kecerdasan")
        for tk_code, score in scores.items():
            name = INTELLIGENCE_TYPES[tk_code]
            pct = score * 100
            st.metric(label=name, value=f"{pct:.1f}%", delta=f"CF = {score:.4f}")

    # Kecerdasan dominan
    st.subheader("🏆 Kecerdasan Dominan")
    dom_cols = st.columns(3)
    for i, d in enumerate(dominant):
        with dom_cols[i]:
            st.metric(
                label=f"#{i+1} {d['nama']}",
                value=f"{d['persentase']}%",
                delta=f"CF = {d['cf_score']}",
            )

    # GPT feedback
    st.subheader("💬 Feedback Personal (GPT)")
    with st.spinner("Menghasilkan feedback personal..."):
        feedback = get_gpt_feedback(dominant, free_text)
    st.markdown(feedback)

    # Explanation facility
    with st.expander("🔍 Lihat Detail Inferensi CF"):
        st.caption("Transparansi: bagaimana sistem menghitung skor CF Anda")
        for tk_code in list(scores.keys())[:3]:
            st.markdown(f"**{INTELLIGENCE_TYPES[tk_code]}** (CF = {scores[tk_code]:.4f})")
            for rule in RULES[tk_code]:
                likert = answers.get(rule["id"], 1)
                cf_user = likert / 5 * 0.8  # approx
                cf_ev = round(rule["cf"] * cf_user, 4)
                st.caption(f"  • {rule['question']} → Likert={likert}, CF_rule={rule['cf']}, CF_evidence≈{cf_ev}")
