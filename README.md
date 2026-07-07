# Voice Interview Engine

A modular, in-memory, real-time-style Voice Interviewing Agent Engine.
Orchestrates STT -> LLM (local Ollama `qwen3:8b`) -> TTS in a continuous
loop, with barge-in/interruption handling and JSONL dataset export.

## Project structure

```
voice_interview_engine/
├── __init__.py              # package overview
├── config.py                # InterviewParameters (Layer 1: param ingestion)
├── adapters/
│   ├── __init__.py
│   ├── stt.py                # SpeechToTextAdapter (mock, Layer 2a)
│   └── tts.py                # TextToSpeechAdapter (mock, Layer 2b)
├── llm/
│   ├── __init__.py
│   └── ollama_client.py      # OllamaChatClient (Layer 3: LLM interface)
├── interruption/
│   ├── __init__.py
│   └── barge_in.py           # BargeInMonitor (Layer 4: barge-in matrix)
├── engine.py                 # VoiceInterviewEngine (orchestrator)
├── main.py                   # CLI entry point
├── requirements.txt
├── README.md
├── telephony_server.py       # Twilio-based telephony bridge for live calls
```

## Prerequisites

1. Python 3.9+
2. A local [Ollama](https://ollama.com) server running the `qwen3:8b` model:
   ```bash
   ollama serve
   ollama pull qwen3:8b
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running it

Run as a module from the **parent** directory that contains
`voice_interview_engine/` (so relative imports resolve correctly):

```bash
python -m voice_interview_engine.main
```

Type your responses at the `You:` prompt. Type `exit` to end the session —
this exports the full interaction log to `interview_session_<id>.jsonl`
in the current working directory.

## Telephony integration

The project also includes `telephony_server.py`, a lightweight Twilio bridge for
connecting the engine to a live phone line. It exposes a WebSocket endpoint at
`/media-stream` for real-time audio streaming and can be extended to feed
microphone audio into STT and stream synthesized responses back to the caller.

To try it out, configure your Twilio credentials and public server URL, then run:

```bash
python telephony_server.py
```

## Simulating a barge-in / interruption

Type any of the following (or similar) as your input to trigger the
interruption fallback handler:

- `stop interrupting please`
- `[interrupt]`
- `wait, i wasn't done`

Alex will apologize and repeat her last utterance without altering the
underlying LLM chat history.

## Swapping in real STT / TTS providers

- `adapters/stt.py` → replace `SpeechToTextAdapter.transcribe()` with a
  real streaming provider (e.g. Deepgram Nova-2).
- `adapters/tts.py` → replace `TextToSpeechAdapter.synthesize()` with a
  real streaming provider (e.g. Cartesia Sonic, ElevenLabs).

No other files need to change — the engine only depends on each
adapter's method signature.
