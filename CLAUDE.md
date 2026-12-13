# Guia del proyecto

Analizador de CVs: sube un PDF, describe el puesto y el LLM devuelve un analisis
estructurado con porcentaje de ajuste. Lee esto antes de tocar codigo.

## Entorno

- Todo corre en Docker. No hay venv local. Usa `make <comando>`; `make help` lista todos.
- Las API keys viven en `secrets/*.txt` y se exponen como variables de entorno dentro del
  contenedor (`OPENAI_API_KEY`, `GOOGLE_API_KEY`). Nunca las pongas en codigo ni en commits.
- Modelo y temperatura se leen de `.env` (`LLM_MODEL`, `LLM_TEMPERATURE`).

## Estructura

```text
app.py                     punto de entrada: streamlit run app.py
ui/streamlit_ui.py         interfaz; solo presentacion, llama a services
services/pdf_processor.py  extrae texto del PDF (pypdf)
services/llm.py            construye el ChatOpenAI desde .env (LLM_MODEL, LLM_TEMPERATURE)
services/cv_evaluator.py   cadena prompt | modelo con salida estructurada
prompts/cv_prompts.py      prompts del reclutador (system + human)
models/cv_model.py         esquema Pydantic CVAnalysis (contrato de salida)
tests/                     pytest; no llaman a la API
```

Sigue la arquitectura del cuaderno del curso (tema 2): `models/`, `prompts/`,
`services/`, `ui/`.

## Convenciones

- La UI no construye prompts ni cadenas: llama a `evaluate_candidate` y pinta el resultado.
- Los prompts usan `ChatPromptTemplate` con roles; cambios de prompt van en `prompts/`.
- La salida del LLM siempre pasa por `CVAnalysis` (`with_structured_output`). Si agregas
  un campo, agregalo al modelo con `description` y luego a la UI.
- LangChain 1.x. `langchain.schema`, `langchain.prompts` y `LLMChain` ya no existen.
- `ruff` formatea y revisa (`make lint`, `make format`). Linea de 100 caracteres.

## Comandos

```bash
make build   # construir imagen
make run     # app en http://localhost:8501
make test    # tests
make lint    # ruff
```
