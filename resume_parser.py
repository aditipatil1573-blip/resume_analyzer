import PyPDF2
from docx import Document

def read_pdf(file):
    text = ""

    pdf_reader = PyPDF2.PdfReader(file)

    for page in pdf_reader.pages:
        text += page.extract_text()

    return text

def read_docx(file):
    doc = Document(file)

    text = "\n".join([p.text for p in doc.paragraphs])

    return text