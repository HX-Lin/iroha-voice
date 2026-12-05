from pathlib import Path
from iroha_voice import STTEngine, TTSEngine, japanese_to_kokoro_phonemes, polish_pcm16_wav


def test_exports_and_phonemes() -> None:
    assert callable(japanese_to_kokoro_phonemes)
    assert callable(polish_pcm16_wav)
    ph = japanese_to_kokoro_phonemes("こんにちは")
    assert isinstance(ph, str)
    assert len(ph) > 0


def test_tts_and_stt_init(tmp_path: Path) -> None:
    tts = TTSEngine(
        genie_tts_url="http://127.0.0.1:65532",
        tmp_dir=tmp_path / "out",
    )
    stt = STTEngine(tmp_dir=tmp_path / "stt", model_size="tiny")
    assert tts.is_loaded is False
    assert stt.is_loaded is False
