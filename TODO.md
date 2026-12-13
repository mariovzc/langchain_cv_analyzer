# TODO

## Despliegue gratuito

- Opcion 1 (mas simple): Streamlit Community Cloud. Conectar el repo de GitHub, `app.py` como
  entrada, `OPENAI_API_KEY`/`LLM_MODEL`/`LLM_TEMPERATURE` en Secrets. Necesita un
  `requirements.txt` (no usa el Dockerfile).
- Opcion 2 (respeta Docker): Hugging Face Spaces con SDK Docker. Usa nuestro Dockerfile tal cual;
  solo hay que exponer el puerto 7860 (`--server.port 7860`) y poner la key en Secrets del Space.

## Futuros

### Generador de CV formato Harvard (nueva pestaña en esta misma app)

- Pendiente. Misma UI con `st.tabs`: "Analizar CV" (lo actual) y "Generar CV Harvard".
- Entrada: PDF del CV actual o el PDF exportado de LinkedIn + descripcion de la oferta.
- Salida: CV adaptado a la oferta en formato Harvard (una pagina, sin foto, secciones
  Educacion / Experiencia / Habilidades, verbos de accion, logros medibles, sin inventar datos).
- Piezas nuevas: `models/harvard_cv.py` (Pydantic con las secciones), `prompts/harvard_prompts.py`
  (reglas del formato), `services/cv_builder.py` (prompt | modelo), render a PDF/DOCX desde el
  modelo (python-docx o plantilla HTML -> PDF).
- Reusa `services/pdf_processor.py` y `services/llm.py`.
