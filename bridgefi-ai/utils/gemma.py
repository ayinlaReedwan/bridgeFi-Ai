"""
====================================================
GEMMA MODULE
Handles communication with Ollama.
====================================================
"""

import json
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "gemma4-local"


def ask_gemma(prompt: str):

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "think": False,
        "format": "json"
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=600
    )

    response.raise_for_status()

    data = response.json()

    return data["response"]


def ask_raw(prompt: str):
    """
    Returns plain text.
    Used for chat and translation.
    """

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "think": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=600
    )

    response.raise_for_status()

    data = response.json()

    return data["response"]
