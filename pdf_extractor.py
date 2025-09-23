# pdf_extractor.py
import pdfplumber

def extract_lines_from_pdf(pdf_path: str):
    """Extrae las líneas de texto de un PDF."""
    lines = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                for line in text.split("\n"):
                    lines.append(line)
    return lines
