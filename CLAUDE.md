# Guia del proyecto

Plantilla base para proyectos con LangChain. Lee esto antes de tocar codigo.

## Entorno

- Todo corre en Docker. No hay venv local. Usa `make <comando>`; `make help` lista todos.
- Las API keys viven en `secrets/*.txt` y se exponen como variables de entorno dentro del
  contenedor (`OPENAI_API_KEY`, `GOOGLE_API_KEY`). Nunca las pongas en codigo ni en commits.
- Proveedor y modelo se eligen en `.env` (`LLM_PROVIDER`, `LLM_MODEL`, `LLM_TEMPERATURE`).

## Estructura

```
app/llm.py          fabrica del modelo de chat; unico lugar que conoce a los proveedores
app/prompts/*.yaml  prompts como datos; un archivo por prompt
app/prompts/        cargador: load_prompt("nombre") -> ChatPromptTemplate
app/skills/base.py  clase Skill: prompt + esquema de salida + modelo = cadena
app/skills/<x>.py   una skill por archivo, exporta SKILL
app/skills/         registro SKILLS; toda skill nueva se agrega ahi
app/main.py         CLI: lista y ejecuta skills; avisa de versiones al arrancar
app/ui.py           interfaz Streamlit; solo presentacion, la logica vive en skills
app/checks.py       verificacion de versiones (PyPI) y del modelo (proveedor)
app/services/       OPCIONAL: esqueleto RAG (tema 3)
app/graphs/         OPCIONAL: esqueleto LangGraph (temas 4-5)
app/tools/          OPCIONAL: tools para agentes (tema 6)
tests/conftest.py   FakeChatModel para probar skills sin llamar a la API
```

## Convenciones

- **Prompts en YAML, no en strings de Python.** Asi se revisan y versionan como texto y
  cualquiera del equipo puede editarlos sin tocar codigo.
- **Modelos de chat usan `ChatPromptTemplate`** con roles (system, human, placeholder).
  No uses `PromptTemplate` de texto plano con modelos de chat.
- **Salida estructurada con Pydantic.** Si la skill devuelve datos, define un `BaseModel`
  y pasalo en `output_schema`. Usa `Literal[...]` para campos con opciones fijas.
- **Las skills no instancian modelos.** Reciben el llm por parametro o usan `get_chat_model()`.
  Eso permite cambiar de proveedor por `.env` y testear con un modelo falso.
- **Toda skill tiene test.** Usa la fixture `fake_llm` de `tests/conftest.py`; los tests
  nunca llaman a una API real.
- `ruff` formatea y revisa (`make lint`, `make format`). Linea de 100 caracteres.

## Crear una skill nueva

1. Prompt: `app/prompts/<nombre>.yaml` con `messages` (system, human, placeholder opcional).
2. Skill: copia `app/skills/resumir.py`, define el esquema Pydantic si aplica y el `SKILL`.
3. Registro: importa el modulo y agrega `SKILL` a la tupla en `app/skills/__init__.py`.
4. Test: copia `tests/test_skills.py::test_resumir_returns_schema` para la nueva skill.
5. Prueba: `make run ARGS='<nombre> "texto de prueba"'`.

## Mapa del cuaderno de trabajo (curso LangChain) al proyecto

| Tema del cuaderno                          | Donde vive aqui                                    |
|--------------------------------------------|----------------------------------------------------|
| 1. Proveedores, credenciales, LCEL         | `app/llm.py`, `.env`, `Skill.build` (prompt \| llm) |
| 2. ChatPromptTemplate, placeholders        | `app/prompts/*.yaml` + `app/prompts/__init__.py`   |
| 2. Pydantic y salida estructurada          | `output_schema` en cada skill (ej. `resumir`)      |
| 2. RunnableParallel, batch                 | `skill.build().batch([...])`; combinar en una skill |
| 3. RAG (loaders, splitters, Chroma)        | esqueleto en `app/services/rag.py`                 |
| 4. LangGraph (estado, nodos, routing)      | esqueleto en `app/graphs/ejemplo.py`               |
| 5. Memoria (MemorySaver, trim_messages)    | `history` en prompt `chat`; LangGraph para sesiones |
| 6. Tools y agentes                         | esqueleto en `app/tools/__init__.py`               |

Los esqueletos son opcionales: tienen docstring y `TODO`, no se importan desde ningun
sitio y no tienen dependencias instaladas. Completalos solo cuando haga falta.

## Versiones

- La plantilla usa **LangChain 1.x**. El cuaderno del curso esta escrito para 0.3; cuando
  un snippet del cuaderno falle aqui, la solucion se adapta en este repo, no al reves.
- Cambios 0.3 -> 1.x que afectan al cuaderno: `langchain.schema` y `langchain.prompts` ya
  no existen (usa `langchain_core.messages` / `langchain_core.prompts`); `LLMChain` fue
  retirado (usa `prompt | llm`); los agentes se crean con `langchain.agents.create_agent`
  o con LangGraph, no con `AgentExecutor`.
- `make check` (y cada arranque del CLI) avisa si hay versiones nuevas de LangChain o si
  `LLM_MODEL` ya no existe en el proveedor. Actualiza `pyproject.toml` y `make build`.

## Ideas para extender

- **Historial de chat:** agrega `- role: placeholder / variable: history` al prompt y pasa
  una lista de `HumanMessage`/`AIMessage` en `history`.
- **Herramientas (tools):** define funciones con `@tool` y usa `llm.bind_tools([...])` dentro
  de una skill; el patron de `Skill.build` admite reemplazar la cadena.
- **RAG sobre documentos propios:** carga, trocea e indexa en un vector store local (Chroma)
  en un script aparte; la skill recibe los fragmentos recuperados en una variable `contexto`.
- **Interfaz:** `app/ui.py` es Streamlit. Mantenla delgada: la UI llama a skills, no
  construye prompts ni cadenas. Arranca con `make streamlit`.
- **Evaluacion:** guarda casos de entrada/salida esperada en `tests/casos/` y compara con
  la salida de la skill; util para no romper prompts al editarlos.
