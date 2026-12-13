import pytest
from pydantic import ValidationError

from models.cv_model import CVAnalysis
from services.cv_evaluator import error_analysis

BASE = dict(
    candidate_name="Ana",
    years_of_experience=5,
    key_skills=["python"],
    education="Ingeniería",
    relevant_experience="Backend",
    strengths=["aprende rápido"],
    area_for_improvement=["inglés"],
    interview_questions=["¿Qué proyectos lideró?"],
)


def test_porcentaje_dentro_de_rango():
    assert CVAnalysis(**BASE, adjustment_percentage=80).adjustment_percentage == 80


@pytest.mark.parametrize("valor", [-1, 101])
def test_porcentaje_fuera_de_rango(valor):
    with pytest.raises(ValidationError):
        CVAnalysis(**BASE, adjustment_percentage=valor)


def test_error_analysis_es_un_modelo_valido():
    resultado = error_analysis(RuntimeError("API caida"))
    assert isinstance(resultado, CVAnalysis)
    assert resultado.adjustment_percentage == 0
    assert "API caida" in resultado.education
