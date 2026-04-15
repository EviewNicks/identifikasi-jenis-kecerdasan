"""
Sistem Pakar Hybrid — Identifikasi Kecerdasan Majemuk Mahasiswa
Metode: Certainty Factor (CF) + Analisis Teks Berbasis GPT
UI: Streamlit — Multi-Step Progressive Disclosure
"""

import random
import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from engine.knowledge_base import RULES, INTELLIGENCE_TYPES
from engine.cf_engine import run_inference, get_dominant_intelligences, likert_to_cf_user
from engine.gpt_engine import get_gpt_feedback

# ── Page config ───────────────────────────────────────────────
st.set_page_config(
    page_title="Identifikasi Kecerdasan Majemuk",
    page_icon="🧠",
    layout="wide",
)

# ── Session state init ────────────────────────────────────────
if "step" not in st.session_state:
    st.session_state.step = 0          # 0=intro, 1-5=kuesioner, 6=konteks+submit
if "answers" not in st.session_state:
    st.session_state.answers = {}
if "shuffled_rules" not in st.session_state:
    # Flatten semua rules, acak sekali, simpan urutan di session
    all_rules = []
    for tk_code, rules in RULES.items():
        for rule in rules:
            all_rules.append({"tk_code": tk_code, **rule})
    random.shuffle(all_rules)
    st.session_state.shuffled_rules = all_rules
if "result" not in st.session_state:
    st.session_state.result = None

TOTAL_STEPS = 5  # step kuesioner (1–5)
RULES_PER_STEP = len(st.session_state.shuffled_rules) // TOTAL_STEPS  # ~17

def get_step_rules(step: int) -> list[dict]:
    """Ambil slice rules untuk step tertentu (1-indexed)."""
    all_r = st.session_state.shuffled_rules
    start = (step - 1) * RULES_PER_STEP
    # Step terakhir ambil sisa semua
    end = start + RULES_PER_STEP if step < TOTAL_STEPS else len(all_r)
    return all_r[start:end]

# ── Sidebar ───────────────────────────────────────────────────
with st.sidebar:
    st.header("📋 Petunjuk")
    st.markdown("""
    **Skala 1–5:**
    - **1** = Sangat Tidak Setuju
    - **2** = Tidak Setuju
    - **3** = Netral
    - **4** = Setuju
    - **5** = Sangat Setuju

    Jawab setiap pernyataan sesuai kondisi **diri Anda yang sebenarnya**, bukan yang ideal.
    """)
    st.divider()
    if st.session_state.step > 0:
        answered = len(st.session_state.answers)
        total = len(st.session_state.shuffled_rules)
        st.caption(f"Terjawab: {answered}/{total} pernyataan")
    st.caption("CF Engine memproses jawaban secara deterministik. GPT menghasilkan feedback personal.")

# ── Header ────────────────────────────────────────────────────
st.title("🧠 Identifikasi Kecerdasan Majemuk")
st.caption("Berbasis Certainty Factor (CF) + Analisis Teks GPT | Teori Howard Gardner")

# ══════════════════════════════════════════════════════════════
# STEP 0 — Intro / Landing
# ══════════════════════════════════════════════════════════════
if st.session_state.step == 0:
    st.markdown("### Selamat datang 👋")
    st.markdown(
        "Kuesioner ini terdiri dari **86 pernyataan** yang dibagi dalam **5 bagian singkat**. "
        "Tidak ada jawaban benar atau salah — cukup pilih seberapa besar pernyataan itu menggambarkan dirimu."
    )

    col_a, col_b, col_c = st.columns(3)
    with col_a:
        st.info("⏱️ **~5–8 menit**\nWaktu pengisian")
    with col_b:
        st.info("📋 **86 pernyataan**\nDibagi 5 bagian")
    with col_c:
        st.info("🔒 **Anonim**\nData tidak disimpan")

    st.markdown("")
    if st.button("Mulai Kuesioner →", type="primary", use_container_width=True):
        st.session_state.step = 1
        st.rerun()

# ══════════════════════════════════════════════════════════════
# STEP 1–5 — Kuesioner Likert (acak, tanpa label TK)
# ══════════════════════════════════════════════════════════════
elif 1 <= st.session_state.step <= TOTAL_STEPS:
    current_step = st.session_state.step

    # Progress bar
    progress_pct = (current_step - 1) / (TOTAL_STEPS + 1)  # +1 untuk step konteks
    st.progress(progress_pct, text=f"Bagian {current_step} dari {TOTAL_STEPS + 1}")

    step_rules = get_step_rules(current_step)
    step_labels = {
        1: "🌟 Aktivitas & Kebiasaan Sehari-hari",
        2: "🧩 Cara Berpikir & Belajar",
        3: "🤝 Interaksi & Lingkungan Sosial",
        4: "🎯 Minat, Nilai & Keyakinan",
        5: "💡 Kemampuan & Ekspresi Diri",
    }

    st.subheader(step_labels.get(current_step, f"Bagian {current_step}"))
    st.caption("Geser slider sesuai seberapa besar pernyataan ini menggambarkan dirimu.")
    st.markdown("")

    # Render sliders dalam form
    with st.form(key=f"form_step_{current_step}"):
        local_answers: dict[str, int] = {}
        col1, col2 = st.columns(2)
        for i, rule in enumerate(step_rules):
            target_col = col1 if i % 2 == 0 else col2
            with target_col:
                # Ambil nilai sebelumnya jika sudah pernah diisi
                prev_val = st.session_state.answers.get(rule["id"], 1)
                local_answers[rule["id"]] = st.slider(
                    label=rule["question"],
                    min_value=1,
                    max_value=5,
                    value=prev_val,
                    key=f"slider_{rule['id']}",
                )

        st.markdown("")
        nav_col1, nav_col2 = st.columns([1, 3])
        with nav_col1:
            back = st.form_submit_button(
                "← Kembali",
                use_container_width=True,
                disabled=(current_step == 1),
            )
        with nav_col2:
            label_next = "Lanjut →" if current_step < TOTAL_STEPS else "Lanjut ke Konteks →"
            forward = st.form_submit_button(label_next, type="primary", use_container_width=True)

    if forward:
        st.session_state.answers.update(local_answers)
        st.session_state.step += 1
        st.rerun()
    if back:
        st.session_state.answers.update(local_answers)
        st.session_state.step -= 1
        st.rerun()

# ══════════════════════════════════════════════════════════════
# STEP 6 — Konteks + Teks Bebas + Submit
# ══════════════════════════════════════════════════════════════
elif st.session_state.step == 6:
    progress_pct = TOTAL_STEPS / (TOTAL_STEPS + 1)
    st.progress(progress_pct, text=f"Bagian {TOTAL_STEPS + 1} dari {TOTAL_STEPS + 1} — Hampir selesai!")

    st.subheader("📌 Sedikit tentang dirimu")
    st.caption("Bagian ini membantu sistem memberikan rekomendasi yang lebih personal. Semua field opsional kecuali deskripsi diri.")

    with st.form("form_konteks"):
        ctx_col1, ctx_col2 = st.columns(2)
        with ctx_col1:
            jurusan = st.text_input(
                "Jurusan / Program Studi *(opsional)*",
                placeholder="Contoh: Teknik Informatika, Psikologi...",
            )
            minat_karir = st.text_input(
                "Bidang Karir yang Diminati *(opsional)*",
                placeholder="Contoh: Software Engineer, Guru, Desainer...",
            )
        with ctx_col2:
            tantangan_belajar = st.text_area(
                "Tantangan Belajar Saat Ini *(opsional)*",
                placeholder="Contoh: Sulit fokus saat belajar teori...",
                height=120,
            )

        st.divider()
        st.markdown("**✍️ Deskripsi Diri** *(wajib, minimal 20 karakter)*")
        free_text = st.text_area(
            label="Ceritakan tentang dirimu: hobi, cara belajar, aktivitas yang disukai, atau impian karir.",
            height=150,
            placeholder="Contoh: Saya suka membaca dan menulis, sering memimpin diskusi, dan bermimpi menjadi jurnalis...",
            label_visibility="collapsed",
        )

        st.markdown("")
        nav_col1, nav_col2 = st.columns([1, 3])
        with nav_col1:
            back = st.form_submit_button("← Kembali", use_container_width=True)
        with nav_col2:
            submit = st.form_submit_button("🔍 Analisis Kecerdasan Saya", type="primary", use_container_width=True)

    if back:
        st.session_state.step = TOTAL_STEPS
        st.rerun()

    if submit:
        if not free_text or len(free_text.strip()) < 20:
            st.warning("⚠️ Mohon isi deskripsi diri minimal 20 karakter sebelum melanjutkan.")
            st.stop()

        context = {
            "jurusan": jurusan,
            "minat_karir": minat_karir,
            "tantangan_belajar": tantangan_belajar,
        }

        with st.spinner("⚙️ Menghitung skor Certainty Factor..."):
            scores = run_inference(st.session_state.answers)
            dominant = get_dominant_intelligences(scores, top_n=3)

        with st.spinner("💬 Menghasilkan feedback personal..."):
            feedback = get_gpt_feedback(dominant, free_text.strip(), context)

        st.session_state.result = {
            "scores": scores,
            "dominant": dominant,
            "feedback": feedback,
            "answers": dict(st.session_state.answers),
            "context": context,
            "free_text": free_text.strip(),
        }
        st.session_state.step = 7
        st.rerun()

# ══════════════════════════════════════════════════════════════
# STEP 7 — Hasil & Output
# ══════════════════════════════════════════════════════════════
elif st.session_state.step == 7:
    st.progress(1.0, text="✅ Analisis selesai!")

    r = st.session_state.result
    scores   = r["scores"]
    dominant = r["dominant"]
    feedback = r["feedback"]
    answers  = r["answers"]
    context  = r["context"]

    # ── Radar chart + Tabel skor ─────────────────────────────
    st.header("📊 Profil Kecerdasan Majemuk")
    chart_col, table_col = st.columns([1.2, 1])

    with chart_col:
        labels = [INTELLIGENCE_TYPES[k] for k in scores]
        # Konversi CF [-1,1] → persentase [0,100] untuk radar chart
        values = [round((scores[k] + 1) / 2 * 100, 1) for k in scores]
        labels_closed = labels + [labels[0]]
        values_closed = values + [values[0]]

        fig = go.Figure(data=go.Scatterpolar(
            r=values_closed,
            theta=labels_closed,
            fill="toself",
            line_color="#4F8BF9",
            fillcolor="rgba(79, 139, 249, 0.15)",
            name="Skor CF",
        ))
        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
            showlegend=False,
            height=420,
            margin=dict(t=30, b=30, l=30, r=30),
        )
        st.plotly_chart(fig, use_container_width=True)

    with table_col:
        st.subheader("Skor CF Semua Tipe")
        for tk_code, score in scores.items():
            name = INTELLIGENCE_TYPES[tk_code]
            # Konversi CF [-1,1] → persentase [0,100]
            pct = round((score + 1) / 2 * 100, 1)
            delta_color = "normal" if score > 0 else ("inverse" if score < 0 else "off")
            st.metric(
                label=name,
                value=f"{pct:.1f}%",
                delta=f"CF = {score:+.4f}",
                delta_color=delta_color,
            )

    # ── Top-3 dominan ────────────────────────────────────────
    st.divider()
    st.header("🏆 Kecerdasan Dominan")
    dom_cols = st.columns(3)
    medals = ["🥇", "🥈", "🥉"]
    for i, d in enumerate(dominant):
        with dom_cols[i]:
            st.metric(
                label=f"{medals[i]} {d['nama']}",
                value=f"{d['persentase']}%",
                delta=f"CF = {d['cf_score']}",
                delta_color="off",
            )

    # ── Narasi GPT ───────────────────────────────────────────
    st.divider()
    st.header("💬 Feedback Personal")

    has_context = any([
        context.get("jurusan", "").strip(),
        context.get("minat_karir", "").strip(),
        context.get("tantangan_belajar", "").strip(),
    ])
    if has_context:
        ctx_parts = []
        if context.get("jurusan", "").strip():
            ctx_parts.append(f"Jurusan: **{context['jurusan'].strip()}**")
        if context.get("minat_karir", "").strip():
            ctx_parts.append(f"Minat karir: **{context['minat_karir'].strip()}**")
        if context.get("tantangan_belajar", "").strip():
            ctx_parts.append(f"Tantangan: **{context['tantangan_belajar'].strip()}**")
        st.info(f"✅ Feedback dipersonalisasi — {' | '.join(ctx_parts)}")
    else:
        st.info("ℹ️ Konteks tidak diisi — feedback berdasarkan profil CF dan deskripsi diri.")

    # Tombol retry jika feedback gagal
    feedback_failed = feedback.startswith("⚠️") or feedback.startswith("[Error")
    if feedback_failed:
        st.warning("Feedback GPT gagal dimuat. Klik tombol di bawah untuk mencoba lagi.")
        if st.button("🔄 Coba Lagi Feedback GPT", type="primary"):
            with st.spinner("💬 Menghasilkan ulang feedback..."):
                new_feedback = get_gpt_feedback(dominant, r["free_text"], context)
            st.session_state.result["feedback"] = new_feedback
            st.rerun()
    else:
        st.markdown(feedback)

    # ── Explanation Facility ─────────────────────────────────
    st.divider()
    with st.expander("🔍 Explanation Facility — Detail Inferensi CF"):
        st.caption("Transparansi: bagaimana sistem menghitung skor CF untuk top-3 kecerdasan dominan.")

        for d in dominant:
            tk_code = d["kode"]
            st.markdown(f"#### {tk_code} — {d['nama']} (CF Final = {d['cf_score']})")

            rows = []
            for rule in RULES[tk_code]:
                likert = answers.get(rule["id"], 3)
                cf_user = likert_to_cf_user(likert)
                cf_evidence = round(rule["cf"] * cf_user, 4)
                rows.append({
                    "Rule ID": rule["id"],
                    "Pernyataan": rule["question"],
                    "Likert": likert,
                    "CF Rule": rule["cf"],
                    "CF User": round(cf_user, 4),
                    "CF Evidence": cf_evidence,
                    "Status": "✓ Mendukung" if cf_evidence > 0 else ("✗ Menentang" if cf_evidence < 0 else "– Netral"),
                })

            df = pd.DataFrame(rows)
            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "Pernyataan": st.column_config.TextColumn(width="large"),
                    "Status": st.column_config.TextColumn(width="medium"),
                },
            )
            st.divider()

    # ── Reset ────────────────────────────────────────────────
    st.divider()
    if st.button("🔄 Mulai Ulang", use_container_width=True):
        for key in ["step", "answers", "shuffled_rules", "result"]:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()
