"""
====================================================
OCR MODULE
Converts images into text using Tesseract OCR.
====================================================
"""

from PIL import Image
import pytesseract

# Change if your installation path differs
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_text(image: Image.Image) -> str:
    """
    Extract text from an uploaded image.
    """

    try:
        text = pytesseract.image_to_string(image)

        return text.strip()

    except Exception as e:

        return f"OCR Error: {e}"
