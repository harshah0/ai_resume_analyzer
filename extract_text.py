import PyPDF2
from docx import Document
import os

def extract_from_pdf(file_path):
    """Extracts text from PDF files.""" [cite: 35]
    text = ""
    with open(file_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text() + "\n"
    return text

def extract_from_docx(file_path):
    """Extracts text from Word documents.""" [cite: 35]
    doc = Document(file_path)
    return "\n".join([paragraph.text for paragraph in doc.paragraphs])

def get_resume_text(file_path):
    """
    Determines file type and extracts text accordingly.
    Supports .pdf and .docx.
    """
    ext = os.path.splitext(file_path)[1].lower()
    
    if ext == '.pdf':
        return extract_from_pdf(file_path)
    elif ext == '.docx':
        return extract_from_docx(file_path)
    else:
        return f"Unsupported file format: {ext}"

if __name__ == "__main__":
    # Test with any format
    print(get_resume_text("Harsha_resume.pdf")[:300])