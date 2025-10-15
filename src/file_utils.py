import os
from reportlab.pdfgen import canvas
from docx import Document

def save_to_txt(text: str, output_path: str):
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)

def save_to_pdf(text: str, output_path: str):
    c = canvas.Canvas(output_path)
    c.setFont("Helvetica", 12)
    y = 800
    for line in text.split("\n"):
        c.drawString(50, y, line)
        y -= 15
        if y < 50:
            c.showPage()
            y = 800
    c.save()

def save_to_docx(text: str, output_path: str):
    doc = Document()
    doc.add_paragraph(text)
    doc.save(output_path)

def save_text(text: str, base_name: str, output_dir: str):
    """Save text in multiple formats."""
    txt_path = os.path.join(output_dir, f"{base_name}.txt")
    pdf_path = os.path.join(output_dir, f"{base_name}.pdf")
    docx_path = os.path.join(output_dir, f"{base_name}.docx")

    save_to_txt(text, txt_path)
    save_to_pdf(text, pdf_path)
    save_to_docx(text, docx_path)
