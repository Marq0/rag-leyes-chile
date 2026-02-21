# ⚖️ Asistente Legal IA: Ley de Ciberseguridad de Chile

Aplicación web full-stack impulsada por Inteligencia Artificial que permite consultar e interpretar la Ley de Ciberseguridad de Chile utilizando la arquitectura RAG (Generación Aumentada por Recuperación).



## 🚀 Características Principales
* **Cero Alucinaciones:** El modelo responde estrictamente basado en el texto legal vectorizado.
* **Interfaz Interactiva:** Chatbot construido con Streamlit para consultas en lenguaje natural.
* **Procesamiento de Lenguaje Natural (NLP):** Uso de modelos Open Source avanzados (Mistral/Zephyr) a través de la infraestructura de Hugging Face.

## 🛠️ Stack Tecnológico
* **Orquestación:** LangChain (LCEL)
* **Bases de Datos Vectoriales:** FAISS (Meta)
* **Modelos de Embeddings:** `all-MiniLM-L6-v2`
* **Modelos Generativos (LLM):** `Zephyr-7B` / `Mistral-7B`
* **Frontend:** Streamlit

## ⚙️ Desafíos de Ingeniería Resueltos
Durante el desarrollo, se implementó una arquitectura modular resiliente capaz de:
* Sortear *Breaking Changes* y caídas de API en la infraestructura de terceros mediante el uso del protocolo universal de OpenAI (`ChatOpenAI` wrapper) hacia endpoints de Hugging Face.
* Optimizar el manejo de memoria en la interfaz web utilizando `@st.cache_resource` para evitar la recarga redundante de la base de datos vectorial en cada iteración del usuario.

## 💻 Instalación Local
1. Clonar el repositorio: `git clone https://github.com/Marq0/rag-leyes-chile.git`
2. Crear entorno virtual: `python -m venv venv`
3. Instalar dependencias: `pip install -r requirements.txt`
4. Configurar variable de entorno: `HUGGINGFACEHUB_API_TOKEN`
5. Ejecutar la aplicación: `streamlit run app_legal.py`