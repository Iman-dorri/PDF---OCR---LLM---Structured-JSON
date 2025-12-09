import json
import os
from typing import Any, Dict, Optional

from dotenv import load_dotenv
# from openai import OpenAI
## GEMINI USAGE
# from google import genai
# from google.genai import types
## Llama3.1 USAGE
import requests

load_dotenv()

## GPT-4.1-mini USAGE
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
#
def build_system_prompt() -> str:
    return """You are a parser that converts noisy OCR text from ASX filings into structured JSON.
YOU MUST output ONLY valid JSON, with no explanation text

Use exactly the following structure:

{
  "exchange": "ASX",
  "symbolCount": 1,
  "filingCount": 1,
  "filingData": [
    {
      "symbol": string or null,
      "issuer": { ... },
      "filingMeta": { ... },
      "directorInterest": object or null,
      "substantialHolder": object or null
    }
  ]
}

Rules:
- Determine formCode (3X, 3Y, 3Z, 603, 604, 605) from the document text.
- Set filingMeta.filingType as:
  - "DIRECTOR_INTEREST" for 3X/3Y/3Z
  - "SUBSTANTIAL_HOLDER" for 603/604/605
- For director filings, populate directorInterest and set substantialHolder to null.
- For substantial holder filings, populate substantialHolder and set directorInterest to null.
- If a field is missing or unclear, set it to null rather than guessing.
"""

def build_user_prompt(ocr_text: str, detected_form_code: Optional[str]) -> str:
    hint = f"Detected form code from pre-processing: {detected_form_code}\n\n" if detected_form_code else ""
    return hint + "Here is the OCR text of an ASX filing:\n\n" + ocr_text + "\n\nNow, parse this text into structured JSON."

# def extract_structured_data(ocr_text: str, detected_form_code: Optional[str] = None) -> Dict[str, Any]:
#     system_prompt = building_system_prompt()
#     user_prompt = build_user_prompt(ocr_text, detected_form_code)
#
#     response = client.chat.completions.create(
#         model="gpt-4.1-mini",
#         response_format={"type": "json_object"},
#         messages=[
#             {"role": "system", "content": system_prompt},
#             {"role": "user", "content": user_prompt}
#         ],
#         temperature=0.0,
#     )
#
#     content = response.choices[0].message.content
#     return json.loads(content)

## GEMINI USAGE
# client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
#
#
# def build_system_prompt() -> str:
#     return """You are a parser that converts noisy OCR text from ASX filings into structured JSON.
# YOU MUST output ONLY valid JSON, with no explanation text
#
# Use exactly the following structure:
#
# {
#   "exchange": "ASX",
#   "symbolCount": 1,
#   "filingCount": 1,
#   "filingData": [
#     {
#       "symbol": string or null,
#       "issuer": { ... },
#       "filingMeta": { ... },
#       "directorInterest": object or null,
#       "substantialHolder": object or null
#     }
#   ]
# }
#
# Rules:
# - Determine formCode (3X, 3Y, 3Z, 603, 604, 605) from the document text.
# - Set filingMeta.filingType as:
#   - "DIRECTOR_INTEREST" for 3X/3Y/3Z
#   - "SUBSTANTIAL_HOLDER" for 603/604/605
# - For director filings, populate directorInterest and set substantialHolder to null.
# - For substantial holder filings, populate substantialHolder and set directorInterest to null.
# - If a field is missing or unclear, set it to null rather than guessing.
# """
#
#
# def build_user_prompt(ocr_text: str, detected_form_code: Optional[str]) -> str:
#     hint = f"Detected form code from pre-processing: {detected_form_code}\n\n" if detected_form_code else ""
#     return hint + "Here is the OCR text of an ASX filing:\n\n" + ocr_text + "\n\nNow, parse this text into structured JSON."
#
#
# def extract_structured_data(ocr_text: str, detected_form_code: Optional[str] = None) -> Dict[str, Any]:
#     system_prompt = building_system_prompt()
#     user_prompt = build_user_prompt(ocr_text, detected_form_code)
#
#     config = types.GenerateContentConfig(
#         system_instruction=system_prompt,
#         temperature=0.0,
#         response_mime_type="application/json",  # JSON mode
#     )
#
#     response = client.models.generate_content(
#         model="gemini-2.5-flash",
#         contents=user_prompt,
#         config=config,
#     )
#
#     # In google-genai, JSON text will be in response.text
#     content = response.text
#     return json.loads(content)

## Llama 3.1 USAGE
def extract_with_ollama(
    ocr_text: str,
    detected_form_code: Optional[str] = None,
    model: str = "llama3.1:8b-instruct-q8_0",
) -> Dict[str, Any]:
    system_prompt = build_system_prompt()
    user_prompt = build_user_prompt(ocr_text, detected_form_code)

    payload = {
        "model": model,
        "stream": False,
        "options": {"temperature": 0},
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    }

    resp = requests.post("http://localhost:11434/api/chat", json=payload)
    resp.raise_for_status()
    data = resp.json()

    # Ollama returns something like:
    # { "message": {"role":"assistant","content":"..."} , ... }
    content = data["message"]["content"]

    # We told it to output ONLY JSON, so parse it:
    return json.loads(content)

def extract_structured_data(
    ocr_text: str,
    detected_form_code: Optional[str] = None,
    backend: str = "ollama",
) -> Dict[str, Any]:
    return extract_with_ollama(ocr_text, detected_form_code)