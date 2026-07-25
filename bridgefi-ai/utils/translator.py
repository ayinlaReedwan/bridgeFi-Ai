"""
====================================================
TRANSLATION MODULE
Uses Gemma for translation.
====================================================
"""

from utils.gemma import ask_raw
from utils.prompts import translation_prompt


def translate(text, language):

    prompt = translation_prompt(
        text,
        language
    )

    return ask_raw(prompt)
