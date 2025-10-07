import os
import pandas as pd
from PyPDF2 import PdfReader
import docx

def extract_text_from_pdf(file_path):
    """Extract text from a PDF file"""
    text = ""
    reader = PdfReader(file_path)
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

def extract_text_from_docx(file_path):
    """Extract text from a Word document"""
    doc = docx.Document(file_path)
    return "\n".join([para.text for para in doc.paragraphs])

def extract_text_from_excel(file_path):
    """Extract text from Excel (combine all cells)"""
    dfs = pd.read_excel(file_path, sheet_name=None)
    text = ""
    for name, df in dfs.items():
        text += df.to_string(index=False)
    return text

def extract_text_from_files(folder_path):
    """
    Extract text from all files in a folder (PDF, DOCX, XLSX)
    Returns a dictionary: {filename: text}
    """
    extracted = {}
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        if filename.lower().endswith(".pdf"):
            extracted[filename] = extract_text_from_pdf(file_path)
        elif filename.lower().endswith(".docx"):
            extracted[filename] = extract_text_from_docx(file_path)
        elif filename.lower().endswith(".xlsx"):
            extracted[filename] = extract_text_from_excel(file_path)
        else:
            print(f"⚠️ Skipping unsupported file: {filename}")
    return extracted
