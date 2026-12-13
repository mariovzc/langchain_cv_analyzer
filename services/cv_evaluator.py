from models.cv_model import CVAnalysis
from prompts.cv_prompts import create_system_prompts
from services.llm import get_chat_model


def create_cv_evaluator():
    """Arma la cadena de evaluación de CVs: prompt del reclutador | modelo con salida estructurada.

    Devuelve un Runnable que se invoca con {"texto_cv": ..., "descripcion_puesto": ...}
    y responde un CVAnalysis validado por Pydantic. El modelo y la temperatura salen
    de .env a través de get_chat_model().
    """
    base_model = get_chat_model()

    structured_model = base_model.with_structured_output(CVAnalysis)

    chat_prompt = create_system_prompts()

    evaluation_chain = chat_prompt | structured_model

    return evaluation_chain


def evaluate_candidate(text_cv: str, job_description: str) -> CVAnalysis:
    """Evalúa un CV contra la descripción del puesto.

    Si algo falla (API, parseo, PDF ilegible) no lanza: imprime la excepción y devuelve
    un CVAnalysis con todos los campos marcados como error, para que la UI lo muestre.
    """
    try:
        chain_evaluator = create_cv_evaluator()
        return chain_evaluator.invoke({"text_cv": text_cv, "job_description": job_description})
    except Exception as e:
        print(f"[evaluate_candidate] {type(e).__name__}: {e}")
        return error_analysis(e)


def error_analysis(error: Exception) -> CVAnalysis:
    """CVAnalysis de respaldo con el error en cada campo."""
    msg = f"ERROR: {type(error).__name__}: {error}"
    return CVAnalysis(
        candidate_name="ERROR de procesamiento",
        years_of_experience=0,
        key_skills=[msg],
        education=msg,
        relevant_experience=msg,
        strengths=[msg],
        area_for_improvement=["Revisar el PDF y la configuración de la API", msg],
        adjustment_percentage=0,
        interview_questions=[],
    )
