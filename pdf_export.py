from fpdf import FPDF

def export_pdf(summary):

    pdf = FPDF()

    pdf.add_page()

    pdf.set_font(

        "Arial",

        size=12

    )

    pdf.multi_cell(

        0,

        10,

        summary

    )

    pdf.output(

        "reports/generated_reports/summary.pdf"
    )

    return "reports/generated_reports/summary.pdf"