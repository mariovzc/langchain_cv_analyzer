from prompts.cv_prompts import crear_sistema_prompts


def test_prompt_variables():
    prompt = crear_sistema_prompts()
    assert set(prompt.input_variables) == {"texto_cv", "descripcion_puesto"}


def test_prompt_formatea_mensajes():
    mensajes = crear_sistema_prompts().format_messages(
        texto_cv="CV de prueba", descripcion_puesto="Puesto de prueba"
    )
    assert len(mensajes) == 2
    assert "CV de prueba" in mensajes[1].content
    assert "Puesto de prueba" in mensajes[1].content
