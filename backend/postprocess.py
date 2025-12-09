import re
from typing import Optional, Dict, Any

from schema import MasterFillingEnvelope

def clean_ocr_text(text: str):
    # Remove repeated "For personal use only" footer-like noise
    text = re.sub(r'F\s*or\s*p\s*er\s*so\s*na\s*l u\s*se\s*o\s*nl\s*y', '', text, flags=re.IGNORECASE)

    # Collapse multiple blank lines
    text = re.sub(r'\n{3,}', '\n\n', text)

    # Collapse multiple spaces
    text = re.sub(r'[ \t]{2,}', ' ', text)

    # Strip leading/trailing whitespace
    text = text.strip()

    return text

def detect_form_code(text: str) -> Optional[str]:
    """
    Look for Form 3X/3Y/3Z or 603/604/605 in the text.
    """
    m = re.search(r'\b(3X|3Y|3Z|603|604|605)\b', text, flags=re.IGNORECASE)
    if m:
        return m.group(1).upper()
    return None

def normalize_numbers(value: str) -> int:
    #   "3,739,604" -> 3739604
    digits = re.sub(r'[^\d]', '', value)
    return int(digits) if digits else 0

def validate_and_normalize(raw_json: Dict[str, Any]) -> MasterFillingEnvelope:
    #   Pydantic will correct types where possible
    envelope = MasterFillingEnvelope.model_validate(raw_json)
    return envelope