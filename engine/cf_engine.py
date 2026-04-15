"""
CF Engine — Certainty Factor Inference (MYCIN Full Implementation)

Menggunakan Forward Chaining dengan formula kombinasi CF MYCIN lengkap
yang mendukung bukti positif DAN negatif:

  CF1≥0, CF2≥0 : CF1 + CF2*(1-CF1)
  CF1<0, CF2<0 : CF1 + CF2*(1+CF1)
  Salah satu<0 : (CF1+CF2) / (1-min(|CF1|,|CF2|))

Pemetaan Likert → CF User:
  1 (Sangat Tidak Setuju) = -1.0  ← bukti kuat menentang
  2 (Tidak Setuju)        = -0.5  ← bukti menentang
  3 (Netral)              =  0.0  ← tidak ada bukti
  4 (Setuju)              =  0.5  ← bukti mendukung
  5 (Sangat Setuju)       =  1.0  ← bukti kuat mendukung

Input : jawaban Likert 1-5 per rule
Output: skor CF per tipe kecerdasan [-1.0, 1.0], diurutkan tertinggi
"""

from engine.knowledge_base import RULES, INTELLIGENCE_TYPES


def likert_to_cf_user(score: int) -> float:
    """
    Konversi skor Likert 1-5 ke nilai CF pengguna (MYCIN).

    Skala simetris [-1.0, 1.0]:
      - Likert 1-2 → CF negatif (bukti menentang)
      - Likert 3   → CF 0.0 (benar-benar netral)
      - Likert 4-5 → CF positif (bukti mendukung)
    """
    score = max(1, min(5, score))
    mapping = {1: -1.0, 2: -0.5, 3: 0.0, 4: 0.5, 5: 1.0}
    return mapping[score]


def combine_cf(cf1: float, cf2: float) -> float:
    """
    Formula kombinasi CF MYCIN lengkap.
    Menangani tiga kasus: keduanya positif, keduanya negatif, atau campuran.
    """
    if cf1 >= 0 and cf2 >= 0:
        return cf1 + cf2 * (1 - cf1)
    elif cf1 < 0 and cf2 < 0:
        return cf1 + cf2 * (1 + cf1)
    else:
        denom = 1 - min(abs(cf1), abs(cf2))
        return (cf1 + cf2) / denom if denom != 0 else 0.0


def calculate_cf_score(tk_code: str, answers: dict[str, int]) -> float:
    """
    Hitung skor CF untuk satu tipe kecerdasan.

    Args:
        tk_code: kode tipe kecerdasan (misal "TK01")
        answers: dict {rule_id: likert_score}

    Returns:
        CF final [-1.0, 1.0]
    """
    rules = RULES.get(tk_code, [])
    cf_combined = 0.0

    for rule in rules:
        rule_id = rule["id"]
        cf_rule = rule["cf"]
        likert = answers.get(rule_id, 3)  # default 3 (netral) jika tidak dijawab

        cf_user = likert_to_cf_user(likert)
        cf_evidence = cf_rule * cf_user  # CF rule × CF user

        # Proses semua evidence, termasuk yang negatif
        if cf_evidence != 0:
            cf_combined = combine_cf(cf_combined, cf_evidence)

    return round(cf_combined, 4)


def run_inference(answers: dict[str, int]) -> dict[str, float]:
    """
    Jalankan inferensi CF untuk semua tipe kecerdasan.

    Skor dalam rentang [-1.0, 1.0]:
      +1.0 = sangat yakin kecerdasan ini dominan
       0.0 = netral / tidak ada bukti
      -1.0 = sangat yakin kecerdasan ini tidak dominan

    Returns:
        dict {tk_code: cf_score} diurutkan dari tertinggi ke terendah
    """
    scores = {tk_code: calculate_cf_score(tk_code, answers) for tk_code in RULES}
    return dict(sorted(scores.items(), key=lambda x: x[1], reverse=True))


def get_dominant_intelligences(scores: dict[str, float], top_n: int = 3) -> list[dict]:
    """
    Ambil N tipe kecerdasan dominan (skor tertinggi).

    Persentase dihitung dari rentang [-1, 1] → [0, 100]:
      persentase = (cf_score + 1) / 2 * 100

    Returns:
        list of dict dengan kode, nama, cf_score, dan persentase
    """
    result = []
    for i, (tk_code, score) in enumerate(scores.items()):
        if i >= top_n:
            break
        result.append({
            "kode": tk_code,
            "nama": INTELLIGENCE_TYPES[tk_code],
            "cf_score": score,
            # Konversi [-1,1] → [0,100] untuk tampilan UI
            "persentase": round((score + 1) / 2 * 100, 1),
        })
    return result
