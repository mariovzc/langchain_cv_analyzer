import os

from langchain_openai import ChatOpenAI

from models.cv_model import AnalisisCV
from prompts.cv_prompts import crear_sistema_prompts


def crear_evaluador_cv():
    """Cadena prompt | modelo con salida estructurada. Modelo y temperatura vienen de .env."""
    modelo_base = ChatOpenAI(
        model=os.getenv("LLM_MODEL", "gpt-4o-mini"),
        temperature=float(os.getenv("LLM_TEMPERATURE", "0.2")),
    )
    modelo_estructurado = modelo_base.with_structured_output(AnalisisCV)
    return crear_sistema_prompts() | modelo_estructurado


def evaluar_candidato(texto_cv: str, descripcion_puesto: str) -> AnalisisCV:
    try:
        cadena_evaluacion = crear_evaluador_cv()
        return cadena_evaluacion.invoke(
            {"texto_cv": texto_cv, "descripcion_puesto": descripcion_puesto}
        )
    except Exception as e:
        return AnalisisCV(
            nombre_candidato="Error en procesamiento.",
            experiencia_años=0,
            habilidades_clave=["Error al procesar CV"],
            education="No se puede determinar.",
            experiencia_relevante=f"Error durante el análisis: {e}",
            fortalezas=["Requiere revisión manual del CV"],
            areas_mejora=["Verificar formato y legibilidad del PDF"],
            porcentaje_ajuste=0,
        )
