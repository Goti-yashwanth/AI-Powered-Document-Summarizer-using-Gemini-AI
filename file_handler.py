import PyPDF2
from docx import Document

def read_pdf(file):

    text = ""

    pdf_reader = PyPDF2.PdfReader(file)

    for page in pdf_reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text


def read_docx(file):

    doc = Document(file)

    text = ""

    for para in doc.paragraphs:

        text += para.text + "."

    return text


def read_txt(file):

    return file.read().decode("utf-8")