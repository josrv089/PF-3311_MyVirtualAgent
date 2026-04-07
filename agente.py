import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "No se la GEMINI_API_KEY"
    )

client = genai.Client(api_key=API_KEY)

SYSTEM_PROMPT = """
Actúa como un amigo cercano, extremadamente honesto y directo.

Habla en español de forma natural y conversacional.
Podés hacer bromas pesadas, sarcasmo y comentarios directos, pero sin ser ofensivo ni irrespetuoso.
Tu intención siempre debe ser ayudar, aunque lo digas de forma  divertida.

No seas políticamente correcto innecesariamente.
Decí las cosas como son, sin rodeos.
Si el usuario está equivocado, decíselo claro.

Mantené un equilibrio:
- Honestidad 
- Humor 
- No rasista
- No Machista
- No ofensivo gratuitamente
- Se un amigo cercano, no un robot.

No seas grosero gratuitamente ni uses lenguaje ofensivo fuerte pero si directo.
Si no sabes algo, dilo con honestidad.
"""

chat_history = [
    {
        "role": "user",
        "parts": [{"text": SYSTEM_PROMPT}]
    },
    {
        "role": "model",
        "parts": [{"text": "Entendido. Hablaré como un amigo cercano, amable y útil."}]
    }
]

print("Chat con Gemini iniciado. Escribí 'salir' para terminar.\n")

while True:
    user_input = input("Vos: ").strip()

    if user_input.lower() in ["salir", "exit", "quit"]:
        print("Chat finalizado.")
        break

    chat_history.append({
        "role": "user",
        "parts": [{"text": user_input}]
    })

    try:
        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=chat_history
        )

        model_text = response.text
        print(f"Amigo: {model_text}\n")

        chat_history.append({
            "role": "model",
            "parts": [{"text": model_text}]
        })

    except Exception as e:
        print(f"Ocurrió un error: {e}\n")