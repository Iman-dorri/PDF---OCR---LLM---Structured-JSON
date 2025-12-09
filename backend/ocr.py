import io
from typing import List
import pdfplumber
from PIL import Image
import pytesseract

def extract_text_with_pdfplumber(path: str) -> str:
    text_chunks: List[str] = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            text_chunks.append(page_text)
    return "\n\n--- PAGE BREAK ---\n\n".join(text_chunks).strip()

def extract_text_with_ocr(path: str) -> str:
    text_chunks: List[str] = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            pil_img: Image.Image = page.to_image(resolution=300).original
            page_text = pytesseract.image_to_string(pil_img)
            text_chunks.append(page_text)
    return "\n\n--- PAGE BREAK (OCR) ---\n\n".join(text_chunks).strip()

def extract_text_from_pdf(path: str, ocr_threshold: int = 100) -> str:
    """
    Try text extraction first; if the result is too short, fall back to OCR.
    """
    text = extract_text_with_pdfplumber(path)
    if len(text) < ocr_threshold:
        text = extract_text_with_ocr(path)
    return text