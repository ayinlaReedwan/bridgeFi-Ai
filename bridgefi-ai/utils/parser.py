"""
====================================================
PARSER MODULE
Converts Gemma JSON response into a Python dictionary.
====================================================
"""

import json


def parse_analysis(response):

    try:

        data = json.loads(response)

        return {
            "summary": data.get("summary", ""),
            "simple_explanation": data.get("simple_explanation", ""),
            "key_points": data.get("key_points", []),
            "risk_flags": data.get("risk_flags", [])
        }

    except Exception:

        return {
            "summary": "",
            "simple_explanation": "Unable to parse Gemma response.",
            "key_points": []
        }
