"""
voice_interview_engine
=======================

A modular, in-memory, real-time-style Voice Interviewing Agent Engine.

Package layout:
    config.py                   -> InterviewParameters (identity/param ingestion)
    adapters/stt.py              -> SpeechToTextAdapter (mock STT hook)
    adapters/tts.py               -> TextToSpeechAdapter (mock TTS hook)
    llm/ollama_client.py          -> OllamaChatClient (local qwen3:8b via Ollama)
    interruption/barge_in.py      -> BargeInMonitor (barge-in detection)
    engine.py                    -> VoiceInterviewEngine (orchestrator/state machine)
    main.py                      -> CLI entry point
"""

__version__ = "1.0.0"
