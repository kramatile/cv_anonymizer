import fitz
from openai import OpenAI
import json
from dotenv import load_dotenv
import os
import re
import unicodedata


def remove_junk(text):
    return "".join(char for char in text if char.isprintable() or char == '\n')

def clean_basic_whitespace(text):
    text = re.sub(r'\n+', '\n', text)
    text = re.sub(r' +', ' ', text)
    text = "\n".join([line.strip() for line in text.split('\n') if line.strip()])
    return text


def escape_latex(text):
    """Helper to prevent LaTeX compilation errors"""
    chars = {
        "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
        "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}"
    }
    return "".join(chars.get(c, c) for c in text)

def extract_clean_blocks(file):
    text = ""
    with fitz.open(stream=file.read(), filetype="pdf") as doc:
        for page in doc:
            blocks = page.get_text("blocks")
            blocks.sort(key=lambda b: (b[1], b[0]))
            for b in blocks:
                if b[4].strip():  
                    text += b[4] + "\n"
    return text

def get_final_clean_text(file):
    raw_text = extract_clean_blocks(file)

    clean_text = unicodedata.normalize("NFKC", raw_text)

    clean_text = re.sub(r'[^\x20-\x7E\n]', '', clean_text)
    clean_text = re.sub(r' +', ' ', clean_text)
    clean_text = re.sub(r'\n\s*\n', '\n', clean_text)
    clean_text = clean_basic_whitespace(clean_text)
    return clean_text.strip()

def extract_text_from_pdf(file):
    text = ""
    with fitz.open(stream=file.read(), filetype="pdf") as doc:
        for page in doc:
            text += page.get_text()
    return text


