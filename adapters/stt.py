"""
adapters/stt.py
===============
Layer 2a: Speech-to-Text abstraction (mocked).

Swap `transcribe()` for a real streaming provider (e.g. Deepgram Nova-2)
in production. The rest of the engine only depends on this method's
signature, so no refactor is needed elsewhere in the state machine.
"""


class SpeechToTextAdapter:
    """Mock STT abstraction."""

    def __init__(self, provider_name: str = "mock-stt"):
        self.provider_name = provider_name

    def transcribe(self, raw_audio_or_text: str) -> str:
        """
        Simulated STT pass-through. Since we don't have a real audio
        stream in this terminal harness, `raw_audio_or_text` IS the text
        a real STT engine would have produced.
        """
        return raw_audio_or_text.strip()
