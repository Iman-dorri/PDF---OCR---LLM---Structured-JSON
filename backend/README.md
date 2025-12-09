📄 ASX Filing Extraction Pipeline
PDF → OCR → LLM → Structured JSON

This project is an end-to-end prototype for parsing ASX Director Interest Notices (Forms 3X/3Y/3Z) and Substantial Holder Notices (Forms 603/604/605) from PDF documents (including scanned PDFs).
It converts any ASX filing PDF into a clean, typed, machine-readable JSON object.

This pipeline was built as part of a technical assessment for OreStocks.

🚀 Features
✔ Extract text from PDF (supports both digital & scanned PDFs)

Uses pdfplumber

Falls back to Tesseract OCR when needed

✔ Clean & normalize OCR text

Removes noise

Collapses whitespace

Fixes page break artifacts

✔ LLM-powered structured extraction

Supports three different LLM backends:

Backend	Status	Notes
Ollama + Llama3.1 (local)	✅	Default backend
OpenAI GPT-4.x	Optional	Strict JSON mode
Google Gemini 2.5	Optional	JSON MIME mode

You can swap models without changing the pipeline.

✔ JSON output validated with Pydantic

Ensures predictable schema

Missing fields become null

Can be extended to fully match OreStocks’ schema definitions

🧱 Project Structure
backend/
  main.py                # Pipeline runner
  ocr.py                 # PDF → text (OCR-aware)
  llm_client.py          # LLM integrations (Ollama/OpenAI/Gemini)
  postprocess.py         # OCR cleanup + normalization
  schema.py              # Pydantic data models
  Source_PDF/            # Example PDFs
    03024905.pdf         # Appendix 3Y test file
README.md

🔄 Pipeline Flow
PDF → OCR → cleaned text → detect form → LLM extraction → JSON schema validation → final JSON

1️⃣ OCR Extraction

Try pdfplumber first

If text is too short → Tesseract OCR

2️⃣ Text Cleaning

Remove ASX footers (“For personal use only”)

Normalize whitespace

Remove OCR noise

3️⃣ Filing Type Detection

Regex detection for:

3X / 3Y / 3Z → Director Interest

603 / 604 / 605 → Substantial Holder

4️⃣ LLM Processing

LLM receives:

The cleaned OCR text

A strict system prompt describing required JSON

A hint about the detected form code

5️⃣ JSON Validation

Using Pydantic to produce a consistent envelope:

{
  "exchange": "ASX",
  "symbolCount": 1,
  "filingCount": 1,
  "filingData": [ ... ]
}

6️⃣ Final Output

Printed to terminal and ready for downstream processing.

⚙️ Setup
1. Clone the repo
git clone <your_repo_url>
cd orestocks

2. Install dependencies
pip install -r requirements.txt


Or manually:

pip install pdfplumber pytesseract pillow pydantic requests python-dotenv

Install Tesseract (for OCR)

Ubuntu / Debian

sudo apt-get install tesseract-ocr


macOS

brew install tesseract

🔑 Environment Variables

Create a .env file in the project root:

OPENAI_API_KEY=your_key_here
GEMINI_API_KEY=your_key_here


These are optional unless using OpenAI or Gemini.

🧪 Running the Pipeline
Using Llama 3.1 via Ollama (default):
python backend/main.py backend/Source_PDF/03024905.pdf --backend ollama


Requirements:

Ollama must be running (ollama serve)

The model must be pulled:

ollama pull llama3.1:8b-instruct-q8_0

Using OpenAI GPT-4.1, if enabled:
python backend/main.py backend/Source_PDF/03024905.pdf --backend openai

Using Google Gemini 2.5, if enabled:
python backend/main.py backend/Source_PDF/03024905.pdf --backend gemini


(You must uncomment the corresponding sections in llm_client.py to enable them.)

📘 Example Output (Llama 3.1)

Running:

python backend/main.py backend/Source_PDF/03024905.pdf --backend ollama


Produces:

{
  "exchange": "ASX",
  "symbolCount": 1,
  "filingCount": 1,
  "filingData": [
    {
      "symbol": "ENEGEX LIMITED",
      "issuer": {
        "name": "ENEGEX LIMITED",
        "abn": "28 160 818 986"
      },
      "filingMeta": {
        "formCode": "3Y",
        "filingType": "DIRECTOR_INTEREST"
      },
      "directorInterest": {
        "name": "David Nicholas Castleden",
        "interestType": "Indirect",
        "dateOfChange": "12 November 2025",
        "securitiesBefore": [...],
        "acquired": [...],
        "valueConsideration": "$75,000"
      },
      "substantialHolder": null
    }
  ]
}


This demonstrates that the LLM correctly parsed:

the filing type

director identity

holdings before & after

acquisition quantities

value/consideration

🧭 Future Improvements

Add mapping layer → convert LLM JSON into OreStocks' exact target schema

Add transaction-level parsing for directorInterest.transactions[]

Add better extraction rules for issuer ASX code and symbol

Add confidence scoring for each extracted field

Add batch-mode ingestion for multiple PDFs

🤝 Contributing

Contributions and improvements are welcome!
Open an issue or submit a PR.

📄 License

MIT License — free to use, modify, and distribute.