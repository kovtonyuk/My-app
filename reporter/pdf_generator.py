from fpdf import FPDF

def generate_pdf_report(ticker, summary, chart_path):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.multi_cell(0, 10, summary)
    if chart_path:
        pdf.image(chart_path, x=10, y=60, w=180)
    path = f"data/{ticker}_report.pdf"
    pdf.output(path)
    return path