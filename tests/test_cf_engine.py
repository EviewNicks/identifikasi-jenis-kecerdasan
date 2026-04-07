"""
Tests untuk CF Engine — Task 2
Menguji semua fungsi inferensi Certainty Factor.
"""

import pytest
from engine.knowledge_base import RULES, INTELLIGENCE_TYPES
from engine.cf_engine import (
    likert_to_cf_user,
    combine_cf,
    calculate_cf_score,
    run_inference,
    get_dominant_intelligences,
)


# ── Fixtures ──────────────────────────────────────────────────

@pytest.fixture
def answers_all_max():
    """Semua rule dijawab Likert=5."""
    return {r["id"]: 5 for rules in RULES.values() for r in rules}


@pytest.fixture
def answers_all_min():
    """Semua rule dijawab Likert=1."""
    return {r["id"]: 1 for rules in RULES.values() for r in rules}


@pytest.fixture
def answers_mixed():
    """Jawaban bervariasi untuk uji umum."""
    answers = {}
    likert_cycle = [1, 2, 3, 4, 5]
    i = 0
    for rules in RULES.values():
        for r in rules:
            answers[r["id"]] = likert_cycle[i % 5]
            i += 1
    return answers


# ── likert_to_cf_user ─────────────────────────────────────────

class TestLikertToCfUser:
    @pytest.mark.parametrize("score,expected", [
        (1, 0.0),
        (2, 0.0),
        (3, 0.1),
        (4, 0.5),
        (5, 1.0),
    ])
    def test_valid_scores(self, score, expected):
        assert likert_to_cf_user(score) == pytest.approx(expected)

    def test_clamp_below(self):
        assert likert_to_cf_user(0) == 0.0

    def test_clamp_above(self):
        assert likert_to_cf_user(6) == 1.0

    def test_output_range(self):
        for score in range(1, 6):
            result = likert_to_cf_user(score)
            assert 0.0 <= result <= 1.0


# ── combine_cf ────────────────────────────────────────────────

class TestCombineCf:
    def test_zero_plus_value(self):
        assert combine_cf(0.0, 0.5) == pytest.approx(0.5)

    def test_symmetric_combination(self):
        assert combine_cf(0.5, 0.5) == pytest.approx(0.75)

    def test_one_absorbs(self):
        assert combine_cf(1.0, 0.5) == pytest.approx(1.0)

    def test_output_never_exceeds_one(self):
        assert combine_cf(0.9, 0.9) <= 1.0

    def test_output_non_negative(self):
        assert combine_cf(0.3, 0.4) >= 0.0


# ── calculate_cf_score ────────────────────────────────────────

class TestCalculateCfScore:
    def test_all_min_returns_zero(self, answers_all_min):
        for tk_code in RULES:
            assert calculate_cf_score(tk_code, answers_all_min) == 0.0

    def test_all_max_returns_near_one(self, answers_all_max):
        for tk_code in RULES:
            assert calculate_cf_score(tk_code, answers_all_max) > 0.99

    def test_output_in_range(self, answers_mixed):
        for tk_code in RULES:
            score = calculate_cf_score(tk_code, answers_mixed)
            assert 0.0 <= score <= 1.0

    def test_result_rounded_to_4_decimals(self, answers_mixed):
        score = calculate_cf_score("TK01", answers_mixed)
        assert score == round(score, 4)

    def test_missing_answer_defaults_to_zero(self):
        """Rule yang tidak ada di answers → default Likert=1 → CF_user=0."""
        score = calculate_cf_score("TK01", {})
        assert score == 0.0

    def test_invalid_tk_code_returns_zero(self, answers_mixed):
        assert calculate_cf_score("TK99", answers_mixed) == 0.0


# ── run_inference ─────────────────────────────────────────────

class TestRunInference:
    def test_returns_all_nine_tk(self, answers_mixed):
        scores = run_inference(answers_mixed)
        assert set(scores.keys()) == set(RULES.keys())

    def test_sorted_descending(self, answers_mixed):
        scores = run_inference(answers_mixed)
        values = list(scores.values())
        assert values == sorted(values, reverse=True)

    def test_deterministic(self, answers_mixed):
        assert run_inference(answers_mixed) == run_inference(answers_mixed)

    def test_all_min_all_zero(self, answers_all_min):
        scores = run_inference(answers_all_min)
        assert all(s == 0.0 for s in scores.values())

    def test_all_max_all_near_one(self, answers_all_max):
        scores = run_inference(answers_all_max)
        assert all(s > 0.99 for s in scores.values())


# ── get_dominant_intelligences ────────────────────────────────

class TestGetDominantIntelligences:
    def test_returns_correct_count(self, answers_mixed):
        scores = run_inference(answers_mixed)
        dominant = get_dominant_intelligences(scores, top_n=3)
        assert len(dominant) == 3

    def test_required_keys_present(self, answers_mixed):
        scores = run_inference(answers_mixed)
        dominant = get_dominant_intelligences(scores)
        for d in dominant:
            assert "kode" in d
            assert "nama" in d
            assert "cf_score" in d
            assert "persentase" in d

    def test_nama_matches_intelligence_types(self, answers_mixed):
        scores = run_inference(answers_mixed)
        dominant = get_dominant_intelligences(scores)
        for d in dominant:
            assert d["nama"] == INTELLIGENCE_TYPES[d["kode"]]

    def test_persentase_is_cf_score_times_100(self, answers_mixed):
        scores = run_inference(answers_mixed)
        dominant = get_dominant_intelligences(scores)
        for d in dominant:
            assert d["persentase"] == pytest.approx(d["cf_score"] * 100, rel=1e-3)

    def test_top_n_one(self, answers_mixed):
        scores = run_inference(answers_mixed)
        dominant = get_dominant_intelligences(scores, top_n=1)
        assert len(dominant) == 1

    def test_first_is_highest_score(self, answers_mixed):
        scores = run_inference(answers_mixed)
        dominant = get_dominant_intelligences(scores, top_n=3)
        assert dominant[0]["cf_score"] >= dominant[1]["cf_score"]
        assert dominant[1]["cf_score"] >= dominant[2]["cf_score"]
