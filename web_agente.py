import os
from dotenv import load_dotenv
import streamlit as st
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "No se encontró GEMINI_API_KEY. Cree un archivo .env con su API key."
    )

client = genai.Client(api_key=API_KEY)

st.set_page_config(
    page_title="Mi Agente Virtual Amigo",
    page_icon="🤝",
    layout="centered"
)

st.title("Mi Agente Virtual")
st.caption("Autor: Josue Rivas - Chat web con Gemini + Streamlit")

# Selector de personalidad
personality = st.selectbox(
    "Personalidad",
    [
        "Amigo amable",
        "Amigo honesto y directo",
        "Amigo vacilón"
    ]
)

def build_system_prompt(selected_personality: str) -> str:
    prompts = {
        "Amigo amable": """
Actúa como un amigo cercano, amable, cálido y útil.
Habla en español natural y conversacional.
Sé claro, empático y breve.
No seas robótico.
""",
        "Amigo honesto y directo": """
Actúa como un amigo cercano, muy honesto y directo.
Habla en español natural y conversacional.
Podés ser sarcástico y hacer bromas pesadas ligeras, pero sin insultar ni faltar el respeto.
Decí las cosas sin rodeos y con intención de ayudar. Si el usuario está equivocado, decíselo claramente.
No seas políticamente correcto innecesariamente, pero tampoco ofensivo gratuitamente.
""",
        "Amigo vacilón": """
Actúa como un amigo cercano, divertido y vacilón.
Habla en español natural, relajado y conversacional.
Usa humor ligero cuando tenga sentido.
Sé útil, claro y agradable. Podés hacer bromas, la idea es que la conversación sea divertida.
"""
    }
    return prompts[selected_personality]

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hola. Soy su agente virtual. ¿En qué lo ayudo hoy?"
        }
    ]

# Botón para limpiar conversación
if st.button("Limpiar conversación"):
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Conversación reiniciada. ¿Qué desea hablar ahora?"
        }
    ]
    st.rerun()

# Mostrar historial
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Entrada del usuario
user_input = st.chat_input("Escriba su mensaje aquí...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Convertir historial al formato esperado por Gemini
    contents = []
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            contents.append({
                "role": "user",
                "parts": [{"text": msg["content"]}]
            })
        elif msg["role"] == "assistant":
            contents.append({
                "role": "model",
                "parts": [{"text": msg["content"]}]
            })

    try:
        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=contents,
            config={
                "system_instruction": build_system_prompt(personality)
            }
        )

        reply = response.text if response.text else "No pude generar una respuesta."

    except Exception as e:
        reply = f"Ocurrió un error: {e}"

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

    with st.chat_message("assistant"):
        st.markdown(reply)