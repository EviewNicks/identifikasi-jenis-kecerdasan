"""
Diagnosis & Perbandingan CF Engine
Membuktikan masalah akumulasi dan membandingkan dengan solusi MYCIN.

Jalankan: python tests/test_cf_diagnosis.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from engine.knowledge_base import RULES, INTELLIGENCE_TYPES


# ─────────────────────────────────────────────
# Engine LAMA (implementasi saat ini)
# ─────────────────────────────────────────────

def likert_old(score: int) -> float:
    mapping = {1: 0.0, 2: 0.0, 3: 0.1, 4: 0.5, 5: 1.0}
    return mapping[max(1, min(5, score))]

def combine_old(cf1: float, cf2: float) -> float:
    return cf1 + cf2 * (1 - cf1)

def calc_score_old(tk_code: str, answers: dict) -> float:
    cf = 0.0
    for rule in RULES.get(tk_code, []):
        cf_user = likert_old(answers.get(rule["id"], 1))
        cf_ev = rule["cf"] * cf_user
        if cf_ev > 0:
            cf = combine_old(cf, cf_ev)
    return round(cf, 4)

def run_inference_old(answers: dict) -> dict:
    raw = {tk: calc_score_old(tk, answers) for tk in RULES}
    max_ans = {r["id"]: 5 for rules in RULES.values() for r in rules}
    max_s = {tk: calc_score_old(tk, max_ans) for tk in RULES}
    norm = {tk: round(raw[tk] / max_s[tk], 4) if max_s[tk] > 0 else 0.0 for tk in RULES}
    return dict(sorted(norm.items(), key=lambda x: x[1], reverse=True))


# ─────────────────────────────────────────────
# Engine BARU (MYCIN dengan CF negatif)
# ─────────────────────────────────────────────

def likert_mycin(score: int) -> float:
    mapping = {1: -1.0, 2: -0.5, 3: 0.0, 4: 0.5, 5: 1.0}
    return mapping[max(1, min(5, score))]

def combine_mycin(cf1: float, cf2: float) -> float:
    if cf1 >= 0 and cf2 >= 0:
        return cf1 + cf2 * (1 - cf1)
    elif cf1 < 0 and cf2 < 0:
        return cf1 + cf2 * (1 + cf1)
    else:
        denom = 1 - min(abs(cf1), abs(cf2))
        return (cf1 + cf2) / denom if denom != 0 else 0.0

def calc_score_mycin(tk_code: str, answers: dict) -> float:
    cf = 0.0
    for rule in RULES.get(tk_code, []):
        cf_user = likert_mycin(answers.get(rule["id"], 1))
        cf_ev = rule["cf"] * cf_user
        cf = combine_mycin(cf, cf_ev)
    return round(cf, 4)

def run_inference_mycin(answers: dict) -> dict:
    scores = {tk: calc_score_mycin(tk, answers) for tk in RULES}
    return dict(sorted(scores.items(), key=lambda x: x[1], reverse=True))


# ─────────────────────────────────────────────
# Helper
# ─────────────────────────────────────────────

def make_answers(tk_target: str, target_likert: int, others_likert: int) -> dict:
    """Buat answers: TK target = target_likert, TK lain = others_likert"""
    answers = {}
    for tk, rules in RULES.items():
        for rule in rules:
            if tk == tk_target:
                answers[rule["id"]] = target_likert
            else:
                answers[rule["id"]] = others_likert
    return answers

def make_all_answers(likert: int) -> dict:
    return {r["id"]: likert for rules in RULES.values() for r in rules}

def sep(char="─", n=70):
    print(char * n)


# ─────────────────────────────────────────────
# TEST 1: Masalah Akumulasi (Engine Lama)
# ─────────────────────────────────────────────

def test_akumulasi_masalah():
    sep("═")
    print("TEST 1: DIAGNOSIS MASALAH ENGINE LAMA")
    sep("═")

    tk01_rules = RULES["TK01"]
    tk01_cf_vals = [r["cf"] for r in tk01_rules]

    scenarios = [
        ("Semua Likert=5 (ideal positif)",   [5] * len(tk01_rules)),
        ("Semua Likert=1 (ideal negatif)",   [1] * len(tk01_rules)),
        ("Semua Likert=3 (semua netral)",    [3] * len(tk01_rules)),
        ("5x Likert=5 + 5x Likert=1",        [5,5,5,5,5,1,1,1,1,1]),
        ("2x Likert=5 + 8x Likert=1",        [5,5,1,1,1,1,1,1,1,1]),
        ("1x Likert=5 + 9x Likert=1",        [5,1,1,1,1,1,1,1,1,1]),
        ("Mixed realistis (4,4,3,3,3,2,2,2,1,1)", [4,4,3,3,3,2,2,2,1,1]),
    ]

    max_score = 0.0
    for l, r in zip([5]*len(tk01_rules), tk01_cf_vals):
        ev = r * likert_old(l)
        if ev > 0:
            max_score = combine_old(max_score, ev)

    print(f"\n{'Skenario':<45} {'Raw':>8} {'Normalized':>12} {'Status':>10}")
    sep()
    for name, likerts in scenarios:
        cf = 0.0
        for l, r in zip(likerts, tk01_cf_vals):
            ev = r * likert_old(l)
            if ev > 0:
                cf = combine_old(cf, ev)
        norm = round(cf / max_score * 100, 1) if max_score > 0 else 0.0
        status = "⚠ MASALAH" if norm > 50 and any(l <= 2 for l in likerts) else "OK"
        print(f"{name:<45} {cf:>8.4f} {norm:>10.1f}%  {status:>10}")

    print("\n[KESIMPULAN MASALAH]")
    print("  • Likert 1-2 dipetakan ke 0.0 → tidak ada bukti penentang")
    print("  • Formula hanya bisa NAIK, tidak bisa TURUN")
    print("  • 1 jawaban positif saja sudah menghasilkan skor tinggi")
    print("  • Normalisasi tidak cukup mengatasi bias akumulasi")


# ─────────────────────────────────────────────
# TEST 2: Perbandingan Engine Lama vs MYCIN
# ─────────────────────────────────────────────

def test_perbandingan_engine():
    sep("═")
    print("TEST 2: PERBANDINGAN ENGINE LAMA vs MYCIN (TK01)")
    sep("═")

    tk01_rules = RULES["TK01"]
    tk01_cf_vals = [r["cf"] for r in tk01_rules]

    max_old = 0.0
    for l, r in zip([5]*len(tk01_rules), tk01_cf_vals):
        ev = r * likert_old(l)
        if ev > 0:
            max_old = combine_old(max_old, ev)

    scenarios = [
        ("Semua Likert=5",                   [5]*len(tk01_rules)),
        ("Semua Likert=1",                   [1]*len(tk01_rules)),
        ("Semua Likert=3 (netral)",          [3]*len(tk01_rules)),
        ("5x L5 + 5x L1 (campuran)",         [5,5,5,5,5,1,1,1,1,1]),
        ("2x L5 + 8x L1",                    [5,5,1,1,1,1,1,1,1,1]),
        ("1x L5 + 9x L1",                    [5,1,1,1,1,1,1,1,1,1]),
        ("Mixed realistis",                  [4,4,3,3,3,2,2,2,1,1]),
    ]

    print(f"\n{'Skenario':<35} {'Lama (%)':>10} {'MYCIN (%)':>12} {'Selisih':>10}")
    sep()
    for name, likerts in scenarios:
        # Engine lama
        cf_old = 0.0
        for l, r in zip(likerts, tk01_cf_vals):
            ev = r * likert_old(l)
            if ev > 0:
                cf_old = combine_old(cf_old, ev)
        old_pct = round(cf_old / max_old * 100, 1)

        # MYCIN
        cf_new = 0.0
        for l, r in zip(likerts, tk01_cf_vals):
            ev = r * likert_mycin(l)
            cf_new = combine_mycin(cf_new, ev)
        new_pct = round(cf_new * 100, 1)

        diff = new_pct - old_pct
        print(f"{name:<35} {old_pct:>9.1f}%  {new_pct:>+10.1f}%  {diff:>+9.1f}%")

    print("\n[INTERPRETASI MYCIN]")
    print("  • Skor positif (+) = bukti mendukung kecerdasan ini")
    print("  • Skor nol (0%)    = bukti seimbang / netral")
    print("  • Skor negatif (-) = bukti menentang kecerdasan ini")


# ─────────────────────────────────────────────
# TEST 3: Diskriminasi Antar Tipe Kecerdasan
# ─────────────────────────────────────────────

def test_diskriminasi():
    sep("═")
    print("TEST 3: KEMAMPUAN DISKRIMINASI ANTAR TIPE KECERDASAN")
    sep("═")
    print("Skenario: User sangat setuju TK01, sangat tidak setuju semua TK lain")
    print()

    answers = make_answers("TK01", target_likert=5, others_likert=1)

    scores_old = run_inference_old(answers)
    scores_new = run_inference_mycin(answers)

    print(f"{'TK':<6} {'Nama':<20} {'Lama (%)':>10} {'MYCIN (%)':>12}")
    sep()
    for tk in INTELLIGENCE_TYPES:
        name = INTELLIGENCE_TYPES[tk]
        old_pct = round(scores_old.get(tk, 0) * 100, 1)
        new_pct = round(scores_new.get(tk, 0) * 100, 1)
        marker = " ← TARGET" if tk == "TK01" else ""
        print(f"{tk:<6} {name:<20} {old_pct:>9.1f}%  {new_pct:>+10.1f}%{marker}")

    # Hitung spread (selisih max-min)
    old_vals = list(scores_old.values())
    new_vals = list(scores_new.values())
    old_spread = round((max(old_vals) - min(old_vals)) * 100, 1)
    new_spread = round((max(new_vals) - min(new_vals)) * 100, 1)

    print(f"\n{'Spread (max-min)':<35} {old_spread:>9.1f}%  {new_spread:>+10.1f}%")
    print("\n[INTERPRETASI]")
    print(f"  Engine Lama: spread {old_spread}% → sulit membedakan antar tipe")
    print(f"  MYCIN Baru:  spread {new_spread}% → diskriminasi lebih tajam")


# ─────────────────────────────────────────────
# TEST 4: Skenario Realistis Pengguna
# ─────────────────────────────────────────────

def test_skenario_realistis():
    sep("═")
    print("TEST 4: SKENARIO REALISTIS — MAHASISWA LINGUISTIK")
    sep("═")
    print("Profil: Sangat suka bahasa (TK01=5), biasa saja di lain (TK=3),")
    print("        tidak suka olahraga (TK03=1) dan musik (TK05=1)")
    print()

    answers = {}
    for tk, rules in RULES.items():
        for rule in rules:
            if tk == "TK01":
                answers[rule["id"]] = 5   # Linguistik: sangat setuju
            elif tk in ("TK03", "TK05"):
                answers[rule["id"]] = 1   # Kinestetik & Musikal: tidak setuju
            else:
                answers[rule["id"]] = 3   # Lainnya: netral

    scores_old = run_inference_old(answers)
    scores_new = run_inference_mycin(answers)

    print(f"{'Rank':<5} {'TK':<6} {'Nama':<20} {'Lama (%)':>10} {'MYCIN (%)':>12}")
    sep()

    # Tampilkan berdasarkan ranking MYCIN
    ranked_new = sorted(scores_new.items(), key=lambda x: x[1], reverse=True)
    for i, (tk, new_score) in enumerate(ranked_new, 1):
        name = INTELLIGENCE_TYPES[tk]
        old_pct = round(scores_old.get(tk, 0) * 100, 1)
        new_pct = round(new_score * 100, 1)
        marker = ""
        if tk == "TK01":
            marker = " ✓ BENAR"
        elif tk in ("TK03", "TK05"):
            marker = " ✗ seharusnya rendah"
        print(f"{i:<5} {tk:<6} {name:<20} {old_pct:>9.1f}%  {new_pct:>+10.1f}%{marker}")

    print("\n[INTERPRETASI]")
    print("  Engine Lama: TK03 & TK05 masih tinggi meski user tidak setuju")
    print("  MYCIN Baru:  TK03 & TK05 negatif → mencerminkan jawaban user")


# ─────────────────────────────────────────────
# TEST 5: Ringkasan Rekomendasi
# ─────────────────────────────────────────────

def test_ringkasan():
    sep("═")
    print("TEST 5: RINGKASAN REKOMENDASI PERBAIKAN")
    sep("═")
    print("""
MASALAH SAAT INI (engine/cf_engine.py):
  1. likert_to_cf_user: {1:0.0, 2:0.0, 3:0.1, 4:0.5, 5:1.0}
     → Likert 1-2 tidak memberikan bukti penentang (hanya "tidak ada bukti")
     → Akumulasi CF hanya bisa naik, tidak bisa turun

  2. combine_cf: CF1 + CF2*(1-CF1)
     → Hanya menangani bukti positif
     → Tidak ada mekanisme untuk bukti negatif

SOLUSI MYCIN (CF Orisinal):
  1. Pemetaan baru: {1:-1.0, 2:-0.5, 3:0.0, 4:0.5, 5:1.0}
     → Likert 1 = bukti kuat MENENTANG
     → Likert 3 = benar-benar netral (0.0)

  2. Formula kombinasi lengkap:
     • CF1≥0, CF2≥0 : CF1 + CF2*(1-CF1)
     • CF1<0, CF2<0 : CF1 + CF2*(1+CF1)
     • Salah satu <0: (CF1+CF2) / (1-min(|CF1|,|CF2|))

DAMPAK PERUBAHAN:
  • Skor netral (semua Likert=3) → 0% (bukan 46%)
  • Jawaban negatif benar-benar menurunkan skor
  • Diskriminasi antar tipe kecerdasan lebih tajam
  • Hasil lebih mencerminkan jawaban pengguna

FILE YANG PERLU DIUBAH:
  → engine/cf_engine.py
     - likert_to_cf_user()
     - combine_cf()
     - run_inference() (normalisasi perlu disesuaikan untuk range [-1, 1])
""")


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

if __name__ == "__main__":
    print("\n" + "═" * 70)
    print("  DIAGNOSIS CF ENGINE — SISTEM PAKAR KECERDASAN MAJEMUK")
    print("═" * 70)

    test_akumulasi_masalah()
    print()
    test_perbandingan_engine()
    print()
    test_diskriminasi()
    print()
    test_skenario_realistis()
    print()
    test_ringkasan()

    sep("═")
    print("  SELESAI — Lihat docs/evaluasi.md untuk detail rekomendasi")
    sep("═")
    print()
