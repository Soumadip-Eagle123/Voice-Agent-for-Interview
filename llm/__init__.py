"""
llm
===
Conversational state machine's LLM interface layer (local Ollama/qwen3:8b).
"""

from .ollama_client import OllamaChatClient

__all__ = ["OllamaChatClient"]
