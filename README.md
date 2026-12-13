# langchain_cv_analyzer

Sistema de evaluación de CVs con IA. Sube un currículum en PDF, describe el puesto y
obtén un análisis estructurado: perfil, habilidades, fortalezas, áreas de mejora y
porcentaje de ajuste.

Infraestructura basada en [base_langchain_python](https://github.com/mariovzc/base_langchain_python)
(Docker, Makefile, secrets); estructura de código según el cuaderno del curso.

## Requisitos

- Docker y Docker Compose
- make

## Arranque

```bash
cp .env.example .env   # modelo y temperatura
make secrets           # guarda tu OPENAI_API_KEY
make build
make run               # http://localhost:8501
```

Otros comandos: `make help`.

## Estructura

```text
app.py        entrada (streamlit run app.py)
ui/           interfaz Streamlit
services/     extracción de PDF y evaluación con el LLM
prompts/      prompts del reclutador
models/       esquema Pydantic de salida
tests/        pytest (sin llamadas a la API)
```

## Secrets (API keys)

| Proveedor | Archivo                      | Variable         |
|-----------|------------------------------|------------------|
| OpenAI    | `secrets/openai_api_key.txt` | `OPENAI_API_KEY` |
| Gemini    | `secrets/gemini_api_key.txt` | `GOOGLE_API_KEY` |

`make secrets` las pide por consola. Los archivos están en `.gitignore`.
