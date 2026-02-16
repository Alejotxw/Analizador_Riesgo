import streamlit as st
from openai import OpenAI
import PyPDF2
import json
import os
# from dotenv import load_dotenv # Ya no es necesario si no usas .env

# --- CONFIGURACIÓN DIRECTA ---
# RECOMENDACIÓN: Revoca esta clave en DeepSeek y genera una nueva tras probar
API_KEY_DEEPSEEK = ""

client = OpenAI(
    api_key=API_KEY_DEEPSEEK,
    base_url="https://api.deepseek.com"
)

# Configuración de la página Streamlit
st.set_page_config(page_title="Analista de Riesgo IA", page_icon="🏦")

st.title("🏦 Sistema de Evaluación de Riesgo Crediticio PYME")
st.markdown("Sube los estados financieros y el reporte de buró para obtener un análisis automático usando DeepSeek.")

# --- Funciones de soporte ---

def extraer_texto_pdf(file):
    """Extrae texto plano de un archivo PDF."""
    try:
        pdf_reader = PyPDF2.PdfReader(file)
        texto = ""
        for page in pdf_reader.pages:
            texto += page.extract_text()
        return texto
    except Exception as e:
        return f"Error leyendo PDF: {str(e)}"

def obtener_analisis_deepseek(texto_documentos):
    """Envía el contexto extraído a DeepSeek."""
    
    prompt_sistema = """
    Eres un analista de riesgo crediticio experto. Analiza el siguiente texto extraído de documentos de una PYME.
    Evalúa: Capacidad de pago, Apalancamiento y Liquidez.
    Responde estrictamente en formato JSON:
    {
      "score_riesgo": "1-10",
      "decision": "Aprobado/Rechazado/Manual",
      "justificacion": "...",
      "alertas": ["..."]
    }
    """

    try:
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": prompt_sistema},
                {"role": "user", "content": f"Datos de documentos:\n{texto_documentos}"}
            ],
            response_format={'type': 'json_object'},
            temperature=0.2
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        return {"error": str(e)}

# --- Interfaz de usuario (Streamlit) ---

with st.sidebar:
    st.header("1. Carga de Documentos")
    uploaded_file = st.file_uploader("Subir PDF (Estados Financieros/Buró)", type="pdf")
    boton_analizar = st.button("Analizar Riesgo")

if boton_analizar and uploaded_file:
    with st.spinner("Leyendo documento y analizando con DeepSeek..."):
        # 1. Extraer texto
        texto_documento = extraer_texto_pdf(uploaded_file)
        
        if not texto_documento or "Error leyendo PDF" in texto_documento:
            st.error("No se pudo extraer texto del PDF. Asegúrate de que no esté escaneado como imagen.")
        else:
            # 2. Analizar con IA
            resultado = obtener_analisis_deepseek(texto_documento)
            
            # 3. Mostrar resultados
            if "error" in resultado:
                st.error(f"Error de la API: {resultado['error']}")
            else:
                st.success("Análisis Completado")
                
                # Formato de visualización
                col1, col2 = st.columns(2)
                col1.metric("Score de Riesgo (1-10)", resultado['score_riesgo'])
                col2.metric("Decisión Sugerida", resultado['decision'])
                
                st.subheader("Resumen del Analista IA")
                st.write(resultado['justificacion'])
                
                st.subheader("Alertas:")
                for alerta in resultado['alertas']:
                    st.warning(alerta)

elif boton_analizar and not uploaded_file:
    st.error("Por favor sube un archivo PDF.")