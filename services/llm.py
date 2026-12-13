"""Modelo de chat. Unico lugar que lo construye; modelo y temperatura salen de .env."""

import os

from langchain_openai import ChatOpenAI


def get_chat_model(model: str | None = None, temperature: float | None = None) -> ChatOpenAI:
    """Sin argumentos usa LLM_MODEL y LLM_TEMPERATURE del entorno."""
    if model is None:
        model = os.getenv("LLM_MODEL", "gpt-4o-mini")
    if temperature is None:
        temperature = float(os.getenv("LLM_TEMPERATURE", "0.2"))
    return ChatOpenAI(model=model, temperature=temperature)
