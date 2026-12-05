from io import BytesIO
from pathlib import Path
import pandas as pd
from pypdf import PdfReader
from docx import Document


MAX_CHARS = 45000


def extract_document_text(uploaded_file):
    """Extract readable text from PDF, DOCX, TXT or CSV Streamlit uploads."""
    if uploaded_file is None:
        raise ValueError("Choose a document first.")
    name = uploaded_file.name
    suffix = Path(name).suffix.lower()
    raw = uploaded_file.getvalue()
    if not raw:
        raise ValueError("The uploaded file is empty.")
    if suffix == ".pdf":
        reader = PdfReader(BytesIO(raw))
        pages = [page.extract_text() or "" for page in reader.pages]
        text = "\n\n".join(f"[Page {i+1}]\n{content}" for i, content in enumerate(pages))
    elif suffix == ".docx":
        doc = Document(BytesIO(raw))
        text = "\n".join(p.text for p in doc.paragraphs if p.text.strip())
        for table in doc.tables:
            for row in table.rows:
                text += "\n" + " | ".join(cell.text for cell in row.cells)
    elif suffix == ".txt":
        text = raw.decode("utf-8", errors="replace")
    elif suffix == ".csv":
        frame = pd.read_csv(BytesIO(raw)).fillna("")
        text = frame.to_string(index=False)
    else:
        raise ValueError("Unsupported format. Upload PDF, DOCX, TXT or CSV.")
    text = text.strip()
    if not text:
        raise ValueError("No extractable text was found. The document may be scanned or empty.")
    return text[:MAX_CHARS]
