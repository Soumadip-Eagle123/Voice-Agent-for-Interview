"""
interruption/barge_in.py
=========================
Layer 4: The Interruption / Barge-in Override Matrix.

Detects barge-in / interruption events from the incoming user token
stream. In a real system this would watch for overlapping VAD
(voice-activity-detection) energy while Alex's TTS is still playing.
Here, it watches for explicit interruption markers in the text input.
"""


class BargeInMonitor:
    """Detects interruption events from user input tokens."""

    INTERRUPTION_MARKERS = (
        "[interrupt]",
        "stop interrupting please",
        "hold on, let me finish",
        "wait, i wasn't done",
        "you cut me off",
    )

    @classmethod
    def is_interruption(cls, user_input: str) -> bool:
        normalized = user_input.strip().lower()
        return any(marker in normalized for marker in cls.INTERRUPTION_MARKERS)
