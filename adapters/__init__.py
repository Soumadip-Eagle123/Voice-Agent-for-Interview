"""
adapters
========
STT / TTS abstraction layer. These modules exist so production-grade
providers (Deepgram, Cartesia, ElevenLabs, etc.) can be hot-swapped in
without touching the conversational state machine.
"""

from .stt import SpeechToTextAdapter
from .tts import TextToSpeechAdapter

__all__ = ["SpeechToTextAdapter", "TextToSpeechAdapter"]
