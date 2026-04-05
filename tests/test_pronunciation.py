import sys

from src.language.pronunciation import (
    pronounce_with_edge_tts,
    pronunciation_feedback_loop,
    transcribe_with_whisper,
)


def test_pronounce_with_edge_tts_returns_none_when_package_missing(monkeypatch):
    monkeypatch.setitem(sys.modules, "edge_tts", None)

    result = pronounce_with_edge_tts("olá")

    assert result is None


def test_transcribe_with_whisper_uses_mock_input_when_package_missing(monkeypatch):
    monkeypatch.setitem(sys.modules, "whisper", None)
    monkeypatch.setattr("builtins.input", lambda prompt="": "bom dia")

    result = transcribe_with_whisper("dummy.mp3")

    assert result == "bom dia"


def test_pronunciation_feedback_loop_reports_success(monkeypatch, capsys):
    monkeypatch.setattr(
        "src.language.pronunciation.pronounce_with_edge_tts",
        lambda phrase, voice="pt-BR-FranciscaNeural": "/tmp/mock.mp3",
    )
    monkeypatch.setattr(
        "src.language.pronunciation.transcribe_with_whisper",
        lambda audio_file: "bom dia",
    )
    monkeypatch.setattr("builtins.input", lambda prompt="": "")

    pronunciation_feedback_loop("bom dia")

    captured = capsys.readouterr()
    assert "Target phrase: bom dia" in captured.out
    assert "Excellent pronunciation" in captured.out
