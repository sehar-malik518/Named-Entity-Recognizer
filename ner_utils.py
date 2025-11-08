# ner_utils.py
import spacy
import fitz  # PyMuPDF
import docx
from typing import List, Tuple, Union

# Load spaCy model once
nlp = spacy.load("en_core_web_sm")


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extracts text from a PDF file using PyMuPDF (fitz).
    Returns extracted text as a single string.
    """
    text_parts = []
    try:
        with fitz.open(file_path) as pdf:
            for page in pdf:
                page_text = page.get_text("text")
                if page_text:
                    text_parts.append(page_text)
    except Exception as e:
        # In production you might want to log this exception
        return ""
    return "\n".join(text_parts).strip()


def extract_text_from_docx(file_path: str) -> str:
    """
    Extracts text from a DOCX file using python-docx.
    Returns extracted text as a single string.
    """
    paragraphs = []
    try:
        doc = docx.Document(file_path)
        for para in doc.paragraphs:
            if para.text:
                paragraphs.append(para.text)
    except Exception:
        return ""
    return "\n".join(paragraphs).strip()


def extract_text_from_txt(file_path: str) -> str:
    """
    Reads a plain text file and returns its content.
    """
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read().strip()
    except Exception:
        return ""


def detect_entities(text: str) -> Union[List[Tuple[str, str]], List[dict]]:
    """
    Runs spaCy NER on the provided text.
    Returns a list of tuples (entity_text, entity_label) or
    a list of dicts with more structure if preferred.
    If no entities are found, returns an empty list.
    """
    if not text or not text.strip():
        return []

    doc = nlp(text)
    entities = []
    for ent in doc.ents:
        entities.append((ent.text, ent.label_))
    return entities

