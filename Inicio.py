import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="Actividad 2: Creación de DataFrames",
    page_icon="📊",
    layout="wide"
)

# Título principal
st.title("Bienvenido a la Actividad 2 🚀")

# Descripción de la actividad
st.markdown("""
En esta actividad practicarás las diferentes formas de crear y cargar DataFrames usando la librería
Pandas.

A la izquierda encontrarás un menú con diferentes páginas.  
Cada página representa un método distinto para construir o cargar un DataFrame.

### Tu misión:
Navega por cada una de las páginas y resuelve el ejercicio propuesto siguiendo las instrucciones.

Deberás escribir el código necesario en la sección indicada de cada archivo en la carpeta
`pages/` para que la aplicación en Streamlit muestre correctamente el DataFrame resultante.

¡Mucho éxito!
""")