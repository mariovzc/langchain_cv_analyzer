import pytest
from pydantic import ValidationError

from models.cv_model import AnalisisCV

BASE = dict(
    nombre_candidato="Ana",
    experiencia_años=5,
    habilidades_clave=["python"],
    education="Ingeniería",
    experiencia_relevante="Backend",
    fortalezas=["aprende rápido"],
    areas_mejora=["inglés"],
)


def test_porcentaje_dentro_de_rango():
    assert AnalisisCV(**BASE, porcentaje_ajuste=80).porcentaje_ajuste == 80


@pytest.mark.parametrize("valor", [-1, 101])
def test_porcentaje_fuera_de_rango(valor):
    with pytest.raises(ValidationError):
        AnalisisCV(**BASE, porcentaje_ajuste=valor)
