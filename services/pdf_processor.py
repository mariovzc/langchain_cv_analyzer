from io import BytesIO

from pypdf import PdfReader


def extraer_texto_pdf(archivo_pdf) -> str:
    """Extrae el texto de un PDF subido (objeto con .read()). Devuelve 'Error: ...' si falla."""
    try:
        pdf_reader = PdfReader(BytesIO(archivo_pdf.read()))
        partes = []

        for numero_pagina, pagina in enumerate(pdf_reader.pages, 1):
            texto_pagina = (pagina.extract_text() or "").strip()
            if texto_pagina:
                partes.append(f"\n--- PÁGINA {numero_pagina} ---\n{texto_pagina}\n")

        texto_completo = "".join(partes).strip()
        if not texto_completo:
            return "Error: El PDF parece estar vacío o contener solo imágenes."
        return texto_completo

    except Exception as e:
        return f"Error al procesar el archivo PDF: {e}"
