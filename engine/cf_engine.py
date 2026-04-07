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
    Konversi skor Likert 1-5 ke nilai CF pengguna.
    Menggunakan skala konservatif agar skor netral (3) tidak menghasilkan
    akumulasi CF yang terlalu tinggi.

    Skala: 1=0.0, 2=0.0, 3=0.1, 4=0.5, 5=1.0
    Hanya Likert 4-5 yang memberikan evidence signifikan.
    """
    score = max(1, min(5, score))
    mapping = {1: 0.0, 2: 0.0, 3: 0.1, 4: 0.5, 5: 1.0}
    return mapping[score]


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
    Jalankan inferensi CF untuk semua tipe kecerdasan, dengan normalisasi
    terhadap skor maksimum teoritis (semua Likert=5).

    Normalisasi dilakukan agar skor mencerminkan dominasi relatif antar tipe,
    bukan nilai absolut yang selalu mendekati 1.0 akibat akumulasi CF.

    Returns:
        dict {tk_code: cf_normalized} diurutkan dari tertinggi, rentang [0.0, 1.0]
    """
    # Hitung skor aktual
    raw_scores = {tk_code: calculate_cf_score(tk_code, answers) for tk_code in RULES}

    # Hitung skor maksimum teoritis (semua Likert=5 → CF_user=1.0)
    max_answers = {r["id"]: 5 for rules in RULES.values() for r in rules}
    max_scores = {tk_code: calculate_cf_score(tk_code, max_answers) for tk_code in RULES}

    # Normalisasi: skor_aktual / skor_maksimum
    normalized = {}
    for tk_code in RULES:
        max_val = max_scores[tk_code]
        if max_val > 0:
            normalized[tk_code] = round(raw_scores[tk_code] / max_val, 4)
        else:
            normalized[tk_code] = 0.0

    return dict(sorted(normalized.items(), key=lambda x: x[1], reverse=True))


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
