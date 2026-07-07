"""
adapters/tts.py
===============
Layer 2b: Text-to-Speech abstraction (mocked).

Swap `synthesize()` for a real streaming provider (e.g. Cartesia Sonic,
ElevenLabs) in production. `flush_buffer()` is called by the barge-in
override matrix to instantly clear pending audio output.
"""

from typing import List


class TextToSpeechAdapter:
    """Mock TTS abstraction."""

    def __init__(self, provider_name: str = "mock-tts"):
        self.provider_name = provider_name
        self._audio_buffer: List[str] = []

    def synthesize(self, text: str) -> None:
        """Simulate pushing text into a TTS engine and playing it back."""
        self._audio_buffer.append(text)
        print(f"Alex: {text}")

    def flush_buffer(self) -> None:
        """Clear any pending audio output — used during barge-in events."""
        self._audio_buffer.clear()
