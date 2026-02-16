# 🏦 Sistema Inteligente de Evaluación de Riesgo Crediticio PYME

Este proyecto es una aplicación web interactiva desarrollada con **Streamlit** que utiliza Machine Learning (Random Forest) para predecir la viabilidad de un crédito empresarial y **DeepSeek API** para generar explicaciones analíticas detalladas sobre la decisión tomada.

## 🚀 Funcionalidades

* **Predicción automática:** Clasifica solicitudes como Aprobado/Rechazado basado en un modelo de ML entrenado.
* **Análisis de IA (DeepSeek):** Genera justificaciones financieras basadas en datos del cliente.
* **Interfaz Interactiva:** Dashboard en tiempo real para ingresar datos de nuevas solicitudes.

## 🛠️ Tecnologías Utilizadas

* **Lenguaje:** Python 3.9+
* **IA/ML:** `scikit-learn` (Random Forest), `openai` (para DeepSeek API)
* **UI/Frontend:** `streamlit`
* **Datos:** `pandas`, `numpy`

## 📊 Arquitectura del Sistema

```
├── 📄 LICENSE
├── 📝 README.md
└── 🐍 app_riesgo.py
```

## 🛠️ Instalación y Configuración

1.  **Clonar el repositorio:**
    ```bash
    git clone [https://github.com/tu-usuario/tu-repositorio.git](https://github.com/tu-usuario/tu-repositorio.git)
    cd tu-repositorio
    ```

2.  **Instalar dependencias:**
    ```bash
    pip install streamlit scikit-learn pandas numpy openai
    ```

3.  **Configurar API Key:**
    Asegúrate de tener tu clave de API de DeepSeek lista para usar en el código o configurada en tu entorno.

4.  **Preparar datos:**
    Asegúrate de tener el archivo `datos_entrenamiento.csv` en la carpeta raíz del proyecto.

## 🏃‍♂️ Ejecución

Para correr la aplicación, ejecuta el siguiente comando en tu terminal:

```bash
streamlit run app_riesgo.py
