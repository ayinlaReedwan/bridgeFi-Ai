"""
====================================================
HELPER FUNCTIONS
====================================================
"""

import pdfplumber
from PIL import Image

from utils.ocr import extract_text


def read_pdf(uploaded_file):

    text = ""

    with pdfplumber.open(uploaded_file) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:

                text += page_text + "\n"

    return text.strip()


def read_image(uploaded_file):

    image = Image.open(uploaded_file)

    return image, extract_text(image)
