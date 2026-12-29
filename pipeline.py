import json
import os
from pathlib import Path
from pypdf import PdfReader
from docx import Document
from openai import OpenAI

INPUT = Path("input_docs")
OUTPUT = Path("output")
OUTPUT.mkdir(exist_ok=True)

client = OpenAI()


def extract_text(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        reader = PdfReader(str(path))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if suffix == ".docx":
        doc = Document(str(path))
        return "\n".join(p.text for p in doc.paragraphs)
    if suffix == ".txt":
        return path.read_text(encoding="utf-8")
    raise ValueError(f"Unsupported file type: {suffix}")


def analyze(text: str) -> dict:
    if not text.strip():
        raise ValueError("No readable text found. Scanned PDFs need OCR.")
    prompt = f"""
Analyze the supplied document text. Return valid JSON with:
title (string), summary (string), key_points (array of strings),
dates (array of strings), action_items (array of strings),
uncertainties (array of strings).
Do not invent missing details. Use empty arrays when absent.

DOCUMENT TEXT:
{text[:18000]}
"""
    result = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        temperature=0,
        response_format={"type": "json_object"},
        messages=[{"role": "user", "content": prompt}],
    )
    return json.loads(result.choices[0].message.content)


def main():
    for path in INPUT.iterdir():
        if path.is_file() and path.suffix.lower() in {".pdf", ".docx", ".txt"}:
            try:
                text = extract_text(path)
                data = analyze(text)
                target = OUTPUT / f"{path.stem}_insights.json"
                target.write_text(
                    json.dumps(data, indent=2, ensure_ascii=False),
                    encoding="utf-8",
                )
                print(f"Processed {path.name} -> {target}")
            except Exception as exc:
                print(f"Could not process {path.name}: {exc}")


if __name__ == "__main__":
    main()
