# iroha-voice

Standalone CPU-only voice stack (**0 MiB VRAM**) extracted from [iroha-desk](https://github.com/HX-Lin/iroha-desk):
- **TTS (`TTSEngine`)**: Piper Plus Japanese ONNX (`iroha` voice) + Kokoro ONNX fallback + Japanese G2P (`ja_phonemes.py`) + idle auto-unload.
- **STT (`STTEngine`)**: Faster-Whisper CPU `int8` speech-to-text with idle auto-unload.
- **Scripts (`scripts/`)**: Optional voice dataset / ONNX conversion helper scripts.

## Quick Test
```bash
pytest -v
```
