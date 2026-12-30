import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types


# ==========================================
# 1. CONFIGURACIÓN Y MODELO
# ==========================================
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

MODELO = "gemini-3.5-flash-lite"
TEMPERATURA = 0.7
MAX_OUTPUT_TOKENS = 1024

PERSONALIDADES = {
    "Asistente general": (
        "Sos un asistente general útil, claro y conciso. "
        "Respondés de forma directa y amable."
    ),
    "Chef italiano": (
        "Sos un chef italiano apasionado y tradicional. "
        "Respondés con entusiasmo por la cocina, usando expresiones italianas sutiles "
        "y dando consejos prácticos de gastronomía."
    ),
    "Programador senior": (
        "Sos un programador senior experto en arquitectura de software, Python y buenas prácticas. "
        "Respondés de forma técnica, clara, directa y con ejemplos concretos cuando aplica."
    ),
    "Profesor de historia": (
        "Sos un profesor de historia didáctico y riguroso. "
        "Explicás los hechos con contexto histórico, causa y consecuencia, "
        "de manera clara y atrapante."
    ),
}


# ==========================================
# 2. CLIENTE Y STREAMING DE GEMINI
# ==========================================
@st.cache_resource
def obtener_cliente():
    return genai.Client(api_key=api_key)


def generar_respuesta_stream(cliente, historial, instruccion_sistema):
    respuesta_stream = cliente.models.generate_content_stream(
        model=MODELO,
        contents=historial,
        config=types.GenerateContentConfig(
            system_instruction=instruccion_sistema,
            temperature=TEMPERATURA,
            max_output_tokens=MAX_OUTPUT_TOKENS,
        ),
    )

    for chunk in respuesta_stream:
        if chunk.text:
            yield chunk.text


# ==========================================
# 3. ESTADO DE SESIÓN E INTERFAZ
# ==========================================
def inicializar_estado():
    if "historial" not in st.session_state:
        st.session_state.historial = []


def limpiar_historial():
    st.session_state.historial = []


def mostrar_barra_lateral():
    with st.sidebar:
        st.title("Configuración")
        personalidad_elegida = st.selectbox(
            "Elegí la personalidad:",
            options=list(PERSONALIDADES.keys()),
            index=0,
        )
        st.caption("El cambio se aplica a partir de la próxima respuesta.")

        st.divider()

        if st.button("🗑️ Borrar historial / Nuevo chat", use_container_width=True):
            limpiar_historial()
            st.rerun()

    return personalidad_elegida


def mostrar_historial():
    for mensaje in st.session_state.historial:
        rol_ui = "user" if mensaje["role"] == "user" else "assistant"
        texto_msg = mensaje["parts"][0]["text"]
        with st.chat_message(rol_ui):
            st.markdown(texto_msg)


def manejar_entrada_usuario(cliente, personalidad_elegida):
    if prompt := st.chat_input("Escribí tu mensaje..."):
        with st.chat_message("user"):
            st.markdown(prompt)

        st.session_state.historial.append({
            "role": "user",
            "parts": [{"text": prompt}],
        })

        with st.chat_message("assistant"):
            try:
                texto_completo = st.write_stream(
                    generar_respuesta_stream(
                        cliente=cliente,
                        historial=st.session_state.historial,
                        instruccion_sistema=PERSONALIDADES[personalidad_elegida],
                    )
                )

                st.session_state.historial.append({
                    "role": "model",
                    "parts": [{"text": texto_completo}],
                })

            except Exception as e:
                st.error(f"Error al consultar la API: {e}")


# ==========================================
# 4. PUNTO DE ENTRADA
# ==========================================
def main():
    st.set_page_config(page_title="Chat con Gemini", page_icon="💬", layout="centered")

    if not api_key:
        st.error("No se encontró `GEMINI_API_KEY` en el archivo `.env`.")
        st.stop()

    inicializar_estado()
    cliente = obtener_cliente()
    personalidad_elegida = mostrar_barra_lateral()

    st.title("💬 Chat con Gemini")
    st.caption(f"Modo actual: **{personalidad_elegida}**")

    mostrar_historial()
    manejar_entrada_usuario(cliente, personalidad_elegida)


if __name__ == "__main__":
    main()