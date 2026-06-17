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
st.markdown("""
    <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined" rel="stylesheet" />
    <style>
    /* Fondo General */
    .stApp {
        background-color: #FFFFFF;
    }
    
    /* Sidebar Customization */
    [data-testid="stSidebar"] {
        background-color: #F2F2F2;
        border-right: 1px solid #D9D9D9;
    }
    
    /* Título del Dashboard */
    .main-title {
        color: #000000;
        font-weight: 800;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
        display: flex;
        align-items: center;
        gap: 10px;
    }
    
    /* Tarjetas de Métricas */
    .metric-card {
        background-color: #F2F2F2;
        padding: 20px;
        border-radius: 12px;
        border-left: 5px solid #E4002B; /* Acento KPI Principal */
        box-shadow: 2px 2px 10px rgba(0,0,0,0.05);
        margin-bottom: 1rem;
    }
    
    .metric-label {
        color: #4D4D4D; /* KPI Secundario */
        font-size: 0.9rem;
        text-transform: uppercase;
        font-weight: 600;
        display: flex;
        align-items: center;
        gap: 5px;
    }
    
    .metric-value {
        color: #E4002B; /* KPI Principal */
        font-size: 1.8rem;
        font-weight: 700;
    }

    /* Estilo para tablas y dataframes */
    .stDataFrame {
        border: 1px solid #D9D9D9;
        border-radius: 8px;
    }

    /* Iconos Material */
    .material-symbols-outlined {
        font-size: 24px;
        vertical-align: middle;
    }
    
    /* Alertas o Énfasis */
    .info-box {
        background-color: #F2F2F2;
        border: 1px solid #A0001E;
        padding: 10px;
        border-radius: 5px;
        color: #A0001E;
    }
    </style>
    """, unsafe_allow_html=True)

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
