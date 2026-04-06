"""
CF Engine — Certainty Factor Inference
Menggunakan Forward Chaining dengan formula kombinasi CF standar:
  CF_combined = CF1 + CF2 * (1 - CF1)

Input: jawaban Likert 1-5 per rule
Output: skor CF per tipe kecerdasan (0.0 - 1.0)
"""

from engine.knowledge_base import RULES, INTELLIGENCE_TYPES


def likert_to_cf_user(score: int) -> float:
    """
    Konversi skor Likert 1-5 ke nilai CF pengguna (MB - Measure of Belief).
    Skala: 1=sangat tidak setuju, 5=sangat setuju
    """
    mapping = {1: 0.0, 2: 0.2, 3: 0.4, 4: 0.6, 5: 0.8}
    return mapping.get(score, 0.0)


def combine_cf(cf1: float, cf2: float) -> float:
    """Formula kombinasi CF standar."""
    return cf1 + cf2 * (1 - cf1)


def calculate_cf_score(tk_code: str, answers: dict[str, int]) -> float:
    """
    Hitung skor CF untuk satu tipe kecerdasan.

    Args:
        tk_code: kode tipe kecerdasan (misal "TK01")
        answers: dict {rule_id: likert_score}

    Returns:
        CF final (0.0 - 1.0)
    """
    rules = RULES.get(tk_code, [])
    cf_combined = 0.0

    for rule in rules:
        rule_id = rule["id"]
        cf_rule = rule["cf"]
        likert = answers.get(rule_id, 1)  # default 1 jika tidak dijawab

        cf_user = likert_to_cf_user(likert)
        cf_evidence = cf_rule * cf_user  # CF rule × CF user

        if cf_evidence > 0:
            cf_combined = combine_cf(cf_combined, cf_evidence)

    return round(cf_combined, 4)


def run_inference(answers: dict[str, int]) -> dict[str, float]:
    """
    Jalankan inferensi CF untuk semua tipe kecerdasan.

    Args:
        answers: dict {rule_id: likert_score} untuk semua rule

    Returns:
        dict {tk_code: cf_score} diurutkan dari tertinggi
    """
    scores = {}
    for tk_code in RULES:
        scores[tk_code] = calculate_cf_score(tk_code, answers)

    return dict(sorted(scores.items(), key=lambda x: x[1], reverse=True))


def get_dominant_intelligences(scores: dict[str, float], top_n: int = 3) -> list[dict]:
    """
    Ambil N tipe kecerdasan dominan.

    Returns:
        list of dict dengan kode, nama, dan skor CF
    """
    result = []
    for i, (tk_code, score) in enumerate(scores.items()):
        if i >= top_n:
            break
        result.append({
            "kode": tk_code,
            "nama": INTELLIGENCE_TYPES[tk_code],
            "cf_score": score,
            "persentase": round(score * 100, 1),
        })
    return result
