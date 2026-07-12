import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración de la página
st.set_page_config(
    page_title="Dashboard de Prospectos O-2026", 
    layout="wide", 
    page_icon="📊",
    initial_sidebar_state="expanded"
)

# Integración de Material Symbols e Inyección de CSS Personalizado
st.html("assets.html")

# Helper function para métricas personalizadas
def custom_metric(label, value, icon):
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">
                <span class="material-symbols-outlined">{icon}</span> {label}
            </div>
            <div class="metric-value">{value}</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="main-title"><span class="material-symbols-outlined" style="font-size: 40px;">analytics</span> Dashboard de Prospectos 2026</div>', unsafe_allow_html=True)
st.markdown('<p style="color: #4D4D4D; margin-bottom: 2rem;">Análisis estratégico de canales de entrada y captación de contactos.</p>', unsafe_allow_html=True)
