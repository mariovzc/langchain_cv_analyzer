"""Interfaz Streamlit minima sobre las skills. Solo presentacion: la logica vive en app/skills.

Arranque: make streamlit  ->  http://localhost:8501
"""

import streamlit as st
from dotenv import load_dotenv

from app.skills import SKILLS, get_skill

load_dotenv()

st.set_page_config(page_title="CV Analyzer", page_icon="📄")
st.title("CV Analyzer")

with st.sidebar:
    st.header("Skill")
    name = st.selectbox(
        "Elige una skill", list(SKILLS), format_func=lambda n: f"{n}: {SKILLS[n].description}"
    )

texto = st.text_area("Texto de entrada", height=200)

if st.button("Ejecutar", type="primary", disabled=not texto.strip()):
    with st.spinner("Procesando..."):
        try:
            result = get_skill(name).run(texto=texto)
        except Exception as e:
            st.error(f"Error: {e}")
        else:
            if hasattr(result, "model_dump"):
                st.json(result.model_dump())
            else:
                st.markdown(result)
