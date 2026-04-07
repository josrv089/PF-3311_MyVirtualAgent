# PF-3311_MyVirtualAgent

# Mi Agente Virtual Amigo (Gemini + Python + Streamlit)
📌 Descripción del proyecto

Para esta tarea desarrollé un agente virtual utilizando la API de Gemini de Google, implementado en Python. La idea principal fue construir un chat que no solo responda, sino que tenga una personalidad definida. El repositorio cuenta con dos versiones, la primera es para uso unicamente en CMD (agente.py), el cual tiene solo una personalidad.
La segunda versión tiene una interfaz, constuida con Streamlit y permite seleccionar entre 3 versiones de personalidad disponibles.


El enfoque principal del proyecto fue explorar cómo, a través de prompt engineering, se puede controlar el comportamiento del modelo y hacerlo sentir más humano, cercano y útil.

Las personalidades implementadas son:

* Amigo amable → empático, claro y cercano
* Amigo honesto y directo → sin rodeos, con humor y sinceridad
* Amigo vacilón → relajado, conversacional y con humor ligero


## Estructura
PF-3311_MyVirtualAgent/
│
├── agente.py              # Versión consola
├── web_agente.py          # Interfaz web con Streamlit
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md


## Tecnologías utilizadas
- Python 
- Gemini API (Google) como motor de generación de texto
- SDK google-genai para integración con Gemini
- Streamlit: interfaz web interactiva

## Configuración de la API Key

Para utilizar la API de Gemini es necesario generar una API Key desde Google AI Studio.

Luego se debe crear un archivo .env en la raíz del proyecto. Para que esto funcione se utiliza python-dotenv para el manejo de la credencial como variable de entorno.

GEMINI_API_KEY=tu_api_key_aqui


## Instalación
Clonar el repositorio:
git clone https://github.com/josrv089/PF-3311_MyVirtualAgent.git
cd PF-3311_MyVirtualAgent


## Ejecución
🔹 Versión consola
        python agente.py

🔹 Versión Web
        python -m streamlit run web_agente.py



## Aprendizajes

Este proyecto me permitió entender mejor:

* Cómo funcionan los agentes conversacionales modernos
* La importancia del diseño del prompt (no solo el código)
* Cómo integrar APIs de IA en aplicaciones reales
* Cómo construir rápidamente interfaces web funcionales con Streamlit

También confirmé que pequeños cambios en la forma en que se le habla al modelo pueden generar diferencias grandes en la experiencia del usuario.