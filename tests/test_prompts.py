from prompts.cv_prompts import create_system_prompts


def test_prompt_variables():
    prompt = create_system_prompts()
    assert set(prompt.input_variables) == {"text_cv", "job_description"}


def test_prompt_formatea_mensajes():
    mensajes = create_system_prompts().format_messages(
        text_cv="CV de prueba", job_description="Puesto de prueba"
    )
    assert len(mensajes) == 2
    assert "CV de prueba" in mensajes[1].content
    assert "Puesto de prueba" in mensajes[1].content
