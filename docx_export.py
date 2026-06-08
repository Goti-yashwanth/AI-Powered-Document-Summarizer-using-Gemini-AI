from docx import Document

def export_docx(summary):

    doc = Document()

    doc.add_heading(

        "AI Summary",

        0

    )

    doc.add_paragraph(

        summary
    )

    path = "reports/generated_reports/summary.docx"

    doc.save(path)

    return path