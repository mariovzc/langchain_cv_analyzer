from io import BytesIO

from pypdf import PdfWriter

from services.pdf_processor import text_from_pdf


def test_pdf_sin_texto_devuelve_error():
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=200)
    buffer = BytesIO()
    writer.write(buffer)
    buffer.seek(0)
    assert text_from_pdf(buffer).startswith("Error")


def test_archivo_invalido_devuelve_error():
    assert text_from_pdf(BytesIO(b"no soy un pdf")).startswith("Error")
