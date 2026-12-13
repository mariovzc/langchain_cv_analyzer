from pydantic import BaseModel, Field


class CVAnalysis(BaseModel):
    """Evaluación objetiva y basada en evidencia de un CV frente a una descripción de puesto."""

    candidate_name: str = Field(
        description=(
            "Nombre completo del candidato extraído literalmente del CV. "
            "Si no aparece, devolver 'No especificado'."
        )
    )
    years_of_experience: int = Field(
        ge=0,
        description=(
            "Años totales de experiencia laboral relevante para el puesto. "
            "Si no es posible calcularlo con certeza, devolver 0."
        ),
    )
    key_skills: list[str] = Field(
        max_length=8,
        description=(
            "Hasta 8 habilidades técnicas o competencias clave que estén "
            "explícitamente respaldadas en el CV."
        ),
    )
    education: str = Field(
        description=(
            "Nivel educativo más alto y especialización principal según el CV. "
            "Si no se menciona, devolver 'No evidenciado'."
        )
    )
    relevant_experience: str = Field(
        description=(
            "Síntesis directa en máximo 3 líneas de la experiencia más relevante para la "
            "vacante, priorizando logros medibles sobre lista de tareas."
        )
    )
    strengths: list[str] = Field(
        max_length=5,
        description=(
            "Entre 3 y 5 fortalezas principales respaldadas con hechos concretos del CV "
            "(años, métricas, tecnologías o escala)."
        ),
    )
    area_for_improvement: list[str] = Field(
        max_length=5,
        description=(
            "Entre 1 y 5 brechas críticas, requisitos del puesto no evidenciados o alertas "
            "en la trayectoria. Ser directo y sin relleno."
        ),
    )
    adjustment_percentage: int = Field(
        ge=0,
        le=100,
        description=(
            "Porcentaje de ajuste al puesto (0-100) basado estrictamente en evidencia: "
            "0-49 no cumple requisitos clave, 50-74 cumple parcialmente con brechas, "
            "75-100 alto encaje técnico y de experiencia."
        ),
    )
    interview_questions: list[str] = Field(
        max_length=3,
        description=(
            "Hasta 3 preguntas específicas diseñadas para validar en entrevista las dudas, "
            "vacíos o brechas detectadas en este CV."
        ),
    )
