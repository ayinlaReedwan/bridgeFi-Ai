"""
====================================================
TEXT TO SPEECH MODULE
Converts text into speech.
====================================================
"""

import os

from gtts import gTTS


OUTPUT_DIR = "audio"

os.makedirs(
    OUTPUT_DIR,
    exist_ok=True
)


def text_to_speech(text, language="en"):

    language_map = {
        "English": "en",
        "Yoruba": "en",
        "Hausa": "en",
        "Igbo": "en"
    }

    lang = language_map.get(
        language,
        "en"
    )

    output_file = os.path.join(
        OUTPUT_DIR,
        "speech.mp3"
    )

    tts = gTTS(
        text=text,
        lang=lang
    )

    tts.save(output_file)

    return output_file
