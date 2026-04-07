"""
Tests untuk GPT Engine — Task 3
Fokus pada build_prompt() yang testable tanpa API call.
get_gpt_feedback() ditest dengan mock untuk menghindari biaya API.
"""

import pytest
from unittest.mock import patch, MagicMock
from engine.gpt_engine import build_prompt, get_gpt_feedback, SYSTEM_PROMPT


# ── Fixtures ──────────────────────────────────────────────────

@pytest.fixture
def dominant_sample():
    return [
        {"kode": "TK05", "nama": "Musikal", "cf_score": 0.952, "persentase": 95.2},
        {"kode": "TK07", "nama": "Interpersonal", "cf_score": 0.881, "persentase": 88.1},
        {"kode": "TK01", "nama": "Linguistik", "cf_score": 0.764, "persentase": 76.4},
    ]

@pytest.fixture
def free_text_sample():
    return "Saya suka bermain gitar dan mengajar teman-teman cara bermusik."

@pytest.fixture
def context_full():
    return {
        "jurusan": "Pendidikan Musik",
        "minat_karir": "Guru musik, Komposer",
        "tantangan_belajar": "Sulit fokus saat belajar teori",
    }

@pytest.fixture
def context_partial():
    return {
        "jurusan": "Teknik Informatika",
        "minat_karir": "",
        "tantangan_belajar": "",
    }

@pytest.fixture
def context_empty():
    return {"jurusan": "", "minat_karir": "", "tantangan_belajar": ""}


# ── SYSTEM_PROMPT ─────────────────────────────────────────────

class TestSystemPrompt:
    def test_not_empty(self):
        assert len(SYSTEM_PROMPT) > 0

    def test_contains_bahasa_indonesia_instruction(self):
        assert "Bahasa Indonesia" in SYSTEM_PROMPT or "Indonesia" in SYSTEM_PROMPT

    def test_contains_anti_hallucination_instruction(self):
        assert "HANYA" in SYSTEM_PROMPT or "hanya" in SYSTEM_PROMPT

    def test_contains_fallback_instruction(self):
        """Harus ada instruksi fallback saat konteks tidak tersedia."""
        assert "tidak tersedia" in SYSTEM_PROMPT.lower() or "tidak ada" in SYSTEM_PROMPT.lower()


# ── build_prompt — struktur dasar ────────────────────────────

class TestBuildPromptStructure:
    def test_contains_dominant_names(self, dominant_sample, free_text_sample):
        prompt = build_prompt(dominant_sample, free_text_sample)
        for d in dominant_sample:
            assert d["nama"] in prompt

    def test_contains_cf_scores(self, dominant_sample, free_text_sample):
        prompt = build_prompt(dominant_sample, free_text_sample)
        for d in dominant_sample:
            assert str(d["cf_score"]) in prompt

    def test_contains_percentages(self, dominant_sample, free_text_sample):
        prompt = build_prompt(dominant_sample, free_text_sample)
        for d in dominant_sample:
            assert str(d["persentase"]) in prompt

    def test_contains_free_text(self, dominant_sample, free_text_sample):
        prompt = build_prompt(dominant_sample, free_text_sample)
        assert free_text_sample in prompt

    def test_returns_string(self, dominant_sample, free_text_sample):
        prompt = build_prompt(dominant_sample, free_text_sample)
        assert isinstance(prompt, str)

    def test_non_empty(self, dominant_sample, free_text_sample):
        prompt = build_prompt(dominant_sample, free_text_sample)
        assert len(prompt) > 100


# ── build_prompt — context handling ──────────────────────────

class TestBuildPromptContext:
    def test_with_full_context_contains_jurusan(self, dominant_sample, free_text_sample, context_full):
        prompt = build_prompt(dominant_sample, free_text_sample, context_full)
        assert "Pendidikan Musik" in prompt

    def test_with_full_context_contains_minat_karir(self, dominant_sample, free_text_sample, context_full):
        prompt = build_prompt(dominant_sample, free_text_sample, context_full)
        assert "Guru musik" in prompt

    def test_with_full_context_contains_tantangan(self, dominant_sample, free_text_sample, context_full):
        prompt = build_prompt(dominant_sample, free_text_sample, context_full)
        assert "Sulit fokus" in prompt

    def test_with_none_context_shows_fallback(self, dominant_sample, free_text_sample):
        """Saat context=None, prompt harus ada keterangan 'tidak tersedia'."""
        prompt = build_prompt(dominant_sample, free_text_sample, context=None)
        assert "tidak tersedia" in prompt.lower() or "Tidak tersedia" in prompt

    def test_with_empty_context_shows_fallback(self, dominant_sample, free_text_sample, context_empty):
        """Saat semua field kosong, prompt harus ada keterangan 'tidak tersedia'."""
        prompt = build_prompt(dominant_sample, free_text_sample, context_empty)
        assert "tidak tersedia" in prompt.lower() or "Tidak tersedia" in prompt

    def test_with_partial_context_includes_filled_fields(self, dominant_sample, free_text_sample, context_partial):
        """Field yang diisi harus muncul, field kosong tidak."""
        prompt = build_prompt(dominant_sample, free_text_sample, context_partial)
        assert "Teknik Informatika" in prompt

    def test_with_partial_context_excludes_empty_fields(self, dominant_sample, free_text_sample, context_partial):
        """Field kosong tidak boleh muncul sebagai string kosong di prompt."""
        prompt = build_prompt(dominant_sample, free_text_sample, context_partial)
        # Minat karir kosong — tidak boleh ada "Minat karir: " dengan nilai kosong
        assert "Minat karir: \n" not in prompt
        assert "Minat karir:  \n" not in prompt

    def test_context_with_whitespace_only_treated_as_empty(self, dominant_sample, free_text_sample):
        """Field yang hanya berisi spasi dianggap kosong."""
        context_ws = {"jurusan": "   ", "minat_karir": "\t", "tantangan_belajar": "  "}
        prompt = build_prompt(dominant_sample, free_text_sample, context_ws)
        assert "tidak tersedia" in prompt.lower() or "Tidak tersedia" in prompt

    def test_prompt_with_context_longer_than_without(self, dominant_sample, free_text_sample, context_full):
        """Prompt dengan konteks penuh harus lebih panjang dari tanpa konteks."""
        prompt_with = build_prompt(dominant_sample, free_text_sample, context_full)
        prompt_without = build_prompt(dominant_sample, free_text_sample, None)
        assert len(prompt_with) > len(prompt_without)


# ── get_gpt_feedback — dengan mock ───────────────────────────

class TestGetGptFeedback:
    @patch("engine.gpt_engine.ChatOpenRouter")
    def test_returns_string(self, mock_llm_class, dominant_sample, free_text_sample):
        mock_llm = MagicMock()
        mock_llm.invoke.return_value = MagicMock(content="Feedback test")
        mock_llm_class.return_value = mock_llm

        result = get_gpt_feedback(dominant_sample, free_text_sample)
        assert isinstance(result, str)
        assert result == "Feedback test"

    @patch("engine.gpt_engine.ChatOpenRouter")
    def test_passes_context_to_prompt(self, mock_llm_class, dominant_sample, free_text_sample, context_full):
        """Pastikan context diteruskan ke build_prompt, bukan diabaikan."""
        mock_llm = MagicMock()
        mock_llm.invoke.return_value = MagicMock(content="Feedback dengan konteks")
        mock_llm_class.return_value = mock_llm

        get_gpt_feedback(dominant_sample, free_text_sample, context_full)

        # Ambil prompt yang dikirim ke LLM
        call_args = mock_llm.invoke.call_args[0][0]
        human_message_content = call_args[1].content  # index 1 = HumanMessage

        assert "Pendidikan Musik" in human_message_content
        assert "Guru musik" in human_message_content

    @patch("engine.gpt_engine.ChatOpenRouter")
    def test_without_context_uses_fallback_in_prompt(self, mock_llm_class, dominant_sample, free_text_sample):
        """Tanpa context, prompt harus tetap ada keterangan fallback."""
        mock_llm = MagicMock()
        mock_llm.invoke.return_value = MagicMock(content="Feedback tanpa konteks")
        mock_llm_class.return_value = mock_llm

        get_gpt_feedback(dominant_sample, free_text_sample, context=None)

        call_args = mock_llm.invoke.call_args[0][0]
        human_message_content = call_args[1].content
        assert "tidak tersedia" in human_message_content.lower() or "Tidak tersedia" in human_message_content

    @patch("engine.gpt_engine.ChatOpenRouter")
    def test_api_error_returns_error_string(self, mock_llm_class, dominant_sample, free_text_sample):
        """Error API tidak boleh crash — harus return string error."""
        mock_llm = MagicMock()
        mock_llm.invoke.side_effect = Exception("Connection timeout")
        mock_llm_class.return_value = mock_llm

        result = get_gpt_feedback(dominant_sample, free_text_sample)
        assert isinstance(result, str)
        assert "Error" in result or "error" in result

    @patch("engine.gpt_engine.ChatOpenRouter")
    def test_system_prompt_included(self, mock_llm_class, dominant_sample, free_text_sample):
        """System prompt harus selalu disertakan."""
        mock_llm = MagicMock()
        mock_llm.invoke.return_value = MagicMock(content="ok")
        mock_llm_class.return_value = mock_llm

        get_gpt_feedback(dominant_sample, free_text_sample)

        call_args = mock_llm.invoke.call_args[0][0]
        system_message_content = call_args[0].content  # index 0 = SystemMessage
        assert system_message_content == SYSTEM_PROMPT
