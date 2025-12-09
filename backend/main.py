import argparse
import json
from ocr import extract_text_from_pdf
from postprocess import clean_ocr_text, detect_form_code, validate_and_normalize
from llm_client import extract_structured_data

def run_pipline(pdf_path: str, backend: str = "ollama") -> None:
    #   1) PDF -> text
    raw_text = extract_text_from_pdf(pdf_path)

    #   2) Clean text
    cleaned_text = clean_ocr_text(raw_text)

    #   3) Detect from code (hint)
    form_code = detect_form_code(cleaned_text)

    #   4) LLM -> raw JSON
    ## GPT-4.1-mini & GEMINI USAGE
    # llm_json = extract_structured_data(cleaned_text, form_code)
    llm_json = extract_structured_data(cleaned_text, form_code, backend=backend)

    #   5) Validate & normalize
    envelope = validate_and_normalize(llm_json)

    #   6) Print as JSON (ready as final output)
    print("RAW LLM JSON:")
    print(json.dumps(llm_json, indent=2))
    print("Final LLM JSON:")
    print(envelope.model_dump_json(indent=2))
## GPT-4.1-mini & GEMINI USAGE
# if __name__ == "__main__":
#     parser = argparse.ArgumentParser(description="ASX filing PDF and output structured JSON.")
#     parser.add_argument("pdf_path", help="Path to the PDF file to process")
#     args = parser.parse_args()
#
#     run_pipline(args.pdf_path)

## Llama3.1 USAGE
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="ASX filing PDF → structured JSON")
    parser.add_argument("pdf_path", help="Path to ASX PDF")
    parser.add_argument(
        "--backend",
        choices=["ollama"],
        default="ollama",
    )
    args = parser.parse_args()

    run_pipline(args.pdf_path, backend=args.backend)
