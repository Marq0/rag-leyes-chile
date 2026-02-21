import os
import streamlit as st
from dotenv import load_dotenv
load_dotenv()
from langchain_huggingface import HuggingFaceEmbeddings, HuggingFaceEndpoint, ChatHuggingFace
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# 1. Configuración visual de la página web
st.set_page_config(page_title="RAG Legal Chile", page_icon="⚖️")
st.title("⚖️ Asistente Legal IA: Ciberseguridad")
st.markdown("Consulta cualquier duda sobre la Ley de Ciberseguridad de Chile.")

# Así se llaman a las variables de entorno en producción
token = os.getenv("HUGGINGFACEHUB_API_TOKEN")
if not token:
    st.error("Error: No se encontró el token de Hugging Face en las variables de entorno.")
    st.stop()

os.environ["HUGGINGFACEHUB_API_TOKEN"] = token

# 2. CACHÉ (Concepto clave de ingeniería web)
# @st.cache_resource evita que la base de datos y el LLM se recarguen cada vez que el usuario escribe algo.
@st.cache_resource
def cargar_motor_rag():
    # A) Recuperar Vectores
    modelo_embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vectordb = FAISS.load_local("../db/faiss_ley_ciberseguridad", modelo_embeddings, allow_dangerous_deserialization=True)
    motor_busqueda = vectordb.as_retriever(search_kwargs={"k": 3})

    # B) Cargar LLM con el Wrapper conversacional (La solución que nos salvó antes)
    llm_base = HuggingFaceEndpoint(repo_id="HuggingFaceH4/zephyr-7b-beta", temperature=0.1, max_new_tokens=400)
    modelo_chat = ChatHuggingFace(llm=llm_base)

    # C) Ingeniería de Prompts
    prompt_legal = PromptTemplate.from_template("""
    Eres un experto legal en la Ley de Ciberseguridad de Chile.
    Responde basándote ÚNICAMENTE en este Contexto Legal:
    {context}

    Pregunta: {input}
    Respuesta profesional en español:
    """)

    def formatear_documentos(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    # D) Ensamblaje LCEL
    sistema_rag = (
        {"context": motor_busqueda | formatear_documentos, "input": RunnablePassthrough()}
        | prompt_legal
        | modelo_chat
        | StrOutputParser()
    )
    return sistema_rag

# Inicializamos el motor en segundo plano
sistema_rag_lcel = cargar_motor_rag()

# 3. GESTIÓN DE ESTADO (Memoria del Chat)
if "mensajes" not in st.session_state:
    # Mensaje de bienvenida por defecto
    st.session_state.mensajes = [{"role": "assistant", "content": "Hola. Soy tu analista legal de IA. ¿Qué deseas consultar sobre la ley hoy?"}]

# 4. RENDERIZADO VISUAL
# Dibuja todo el historial de mensajes en la pantalla
for msg in st.session_state.mensajes:
    st.chat_message(msg["role"]).write(msg["content"])

# 5. INTERACCIÓN CON EL USUARIO
pregunta_usuario = st.chat_input("Escribe tu consulta legal aquí...")

if pregunta_usuario:
    # Mostrar la pregunta del usuario inmediatamente en pantalla
    st.chat_message("user").write(pregunta_usuario)
    # Guardar en la memoria
    st.session_state.mensajes.append({"role": "user", "content": pregunta_usuario})

    # Dibuja un "Pensando..." mientras va a Hugging Face
    with st.chat_message("assistant"):
        with st.spinner("Analizando la base de datos vectorial..."):
            # Aquí es donde ocurre la magia (Llamada al RAG)
            respuesta_ia = sistema_rag_lcel.invoke(pregunta_usuario)
            st.write(respuesta_ia)

    # Guardar la respuesta de la IA en la memoria
    st.session_state.mensajes.append({"role": "assistant", "content": respuesta_ia})
