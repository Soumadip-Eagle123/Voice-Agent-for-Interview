"""
llm/ollama_client.py
====================
Layer 3: Conversational State Machine Engine — LLM interface.

Thin wrapper around the local Ollama /api/chat endpoint, targeting the
qwen3:8b model tag.
"""

from __future__ import annotations

import json
from typing import Dict, List

import requests


class OllamaChatClient:
    """Thin wrapper around the local Ollama /api/chat endpoint."""

    def __init__(
        self,
        model: str = "qwen3:8b",
        base_url: str = "http://localhost:11434",
        timeout: float = 30.0,
    ):
        self.model = model
        self.endpoint = f"{base_url.rstrip('/')}/api/chat"
        self.timeout = timeout

    def chat(self, messages: List[Dict[str, str]]) -> str:
        """
        Send the full message history to Ollama and return the assistant's
        reply text. Raises RuntimeError on connection or API failure so the
        caller can decide how to degrade gracefully.
        """
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
        }
        try:
            response = requests.post(self.endpoint, json=payload, timeout=self.timeout)
            response.raise_for_status()
        except requests.exceptions.ConnectionError as exc:
            raise RuntimeError(
                "Could not reach local Ollama server at "
                f"{self.endpoint}. Is `ollama serve` running? ({exc})"
            ) from exc
        except requests.exceptions.Timeout as exc:
            raise RuntimeError(f"Ollama request timed out: {exc}") from exc
        except requests.exceptions.HTTPError as exc:
            raise RuntimeError(f"Ollama returned an HTTP error: {exc}") from exc

        try:
            data = response.json()
            return data["message"]["content"].strip()
        except (KeyError, json.JSONDecodeError, TypeError) as exc:
            raise RuntimeError(f"Malformed Ollama response: {exc}") from exc
