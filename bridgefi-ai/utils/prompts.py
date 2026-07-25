"""
====================================================
ALL GEMMA PROMPTS
====================================================
"""


def analysis_prompt(document):

    return f"""
You are BridgeFi AI.

Analyze the financial document below.

Return ONLY valid JSON.

Schema:

{{
    "summary":"...",
    "simple_explanation":"...",
    "key_points":[
        "...",
        "...",
        "...",
        "..."
    ],
     "risk_flags":[
        "...",
        "...",
        "...",
        "..."
    ]
}}

Document:

{document}
"""


def translation_prompt(text, language):

    return f"""
Translate the following into {language}.

Return ONLY the translated text.

{text}
"""


def chat_prompt(document, question):

    return f"""
You are BridgeFi AI.

Answer ONLY using the document below.

If the answer is unavailable say:

"I couldn't find that information in this document."

Document:

{document}

Question:

{question}
"""
