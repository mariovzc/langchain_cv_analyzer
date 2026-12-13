from io import BytesIO

from pypdf import PdfReader


def text_from_pdf(pdf_file) -> str:
    """Extrae el texto de un PDF subido (objeto con .read()). Devuelve 'Error...' si falla."""
    try:
        pdf_reader = PdfReader(BytesIO(pdf_file.read()))
        parts = []
        for page_number, page in enumerate(pdf_reader.pages, 1):
            page_text = (page.extract_text() or "").strip()
            if page_text:
                parts.append(f"\n--- PAGE {page_number} ---\n{page_text}\n")

        full_text = "".join(parts).strip()
        if not full_text:
            return "Error: El PDF esta vacio o contiene solo imagenes"
        return full_text
    except Exception as e:
        return f"Error al procesar el archivo PDF: {e}"
