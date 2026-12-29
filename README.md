# T3 — Document Intelligence Pipeline

**MEGSYRA | Domain:** AI/ML & Generative AI | **Domain ID:** 26T-M2-AIML

## Aim
Extract text from PDF, DOCX, and TXT documents and use an LLM to generate structured JSON summaries, key points, dates, action items, and uncertainties.

## Architecture
`Documents → format detection → text extraction → structured LLM analysis → JSON output`

## Project Structure
```text
.
├── pipeline.py
├── input_docs/
├── output/
├── requirements.txt
├── .env.example
├── .gitignore
└── T3_document_intelligence_pipeline.pdf
```

## Setup & Run
```bash
python -m venv .venv
# Activate the virtual environment, then:
pip install -r requirements.txt
# Set OPENAI_API_KEY in your environment and place PDF, DOCX, or TXT files in input_docs/
python pipeline.py
```
Structured JSON outputs are written to `output/<filename>_insights.json`.

## Expected Results
- Text PDFs, DOCX files, and TXT files are extracted and analyzed into structured JSON.
- Unsupported file types are skipped with an error message.
- Scanned PDFs without selectable text raise an error noting OCR is required.
