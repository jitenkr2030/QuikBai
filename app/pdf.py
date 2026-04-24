from fpdf import FPDF

def generate_invoice(booking_id, maid_id):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt=f"QuickBai Invoice #{booking_id}", ln=True)
    pdf.cell(200, 10, txt=f"Maid ID: {maid_id}", ln=True)

    file_name = f"invoice_{booking_id}.pdf"
    pdf.output(file_name)

    return file_name
