# langchain_cv_analyzer

Analizador de CVs con LangChain. Construido sobre la plantilla
[base_langchain_python](https://github.com/mariovzc/base_langchain_python): corre en Docker,
separa prompts de codigo y organiza el trabajo en *skills* reutilizables.

Para traer mejoras de la plantilla: `git pull template main`.

Las convenciones y la guia para extenderlo estan en [CLAUDE.md](CLAUDE.md).

## Requisitos

- Docker y Docker Compose
- make

## Arranque

```bash
cp .env.example .env   # elige proveedor y modelo
make secrets           # guarda tus API keys
make build             # construye la imagen
make run               # lista las skills disponibles
make run ARGS='resumir "Me gusto la pelicula aunque es larga"'
make check             # avisa si LangChain o el modelo configurado estan desactualizados
make streamlit         # UI en http://localhost:8501
make test              # tests (no llaman a la API)
```

Otros comandos: `make help`.

## Estructura

```text
app/
  llm.py          fabrica del modelo (OpenAI o Gemini, segun .env)
  prompts/        prompts en YAML + cargador
  skills/         skills: prompt + esquema de salida + modelo
  main.py         CLI para listar y ejecutar skills
  ui.py           interfaz Streamlit sobre las skills
  checks.py       avisos de versiones (LangChain, modelo del proveedor)
  services/       opcional: esqueleto de RAG
  graphs/         opcional: esqueleto de LangGraph
  tools/          opcional: tools para agentes
tests/            pytest con un modelo falso
secrets/          API keys (ignoradas por git)
Dockerfile, docker-compose.yml, docker-entrypoint.sh, Makefile
```

## Ejemplos incluidos

| Skill     | Entrada                    | Salida                          | Muestra                               |
|-----------|----------------------------|---------------------------------|---------------------------------------|
| `resumir` | `texto`                    | objeto Pydantic (`Resumen`)     | salida estructurada, `Literal`        |
| `chat`    | `texto`, `history` opcional | texto                           | `MessagesPlaceholder` para historial  |

Copia uno de los dos como molde: `app/skills/<nombre>.py` + `app/prompts/<nombre>.yaml`.

## Verificacion de versiones

Al arrancar, el CLI consulta PyPI y el proveedor del modelo y avisa por `stderr` si hay
una version nueva de LangChain o si `LLM_MODEL` no existe. No bloquea nada.
Desactivar con `CHECK_UPDATES=0`. Ejecutar a mano con `make check`.

## Modulos opcionales

`app/services/rag.py`, `app/graphs/ejemplo.py` y `app/tools/` son esqueletos con
docstrings y `TODO`. No se importan desde ningun sitio: usalos solo cuando el proyecto
llegue a ese tema del cuaderno, y agrega sus dependencias en `pyproject.toml`.

## Secrets (API keys)

Las keys se montan como Docker secrets y el entrypoint las exporta como variables de
entorno dentro del contenedor.

| Proveedor | Archivo                      | Variable         |
|-----------|------------------------------|------------------|
| OpenAI    | `secrets/openai_api_key.txt` | `OPENAI_API_KEY` |
| Gemini    | `secrets/gemini_api_key.txt` | `GOOGLE_API_KEY` |

`make secrets` las pide por consola. Como alternativa puedes definirlas en `.env`.

## Agregar dependencias

Edita `dependencies` en `pyproject.toml` y vuelve a correr `make build`.
