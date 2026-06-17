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

# Carga de datos
@st.cache_data
def load_data():
    try:
        df = pd.read_excel('Contactos_O-2026.xlsx', engine='openpyxl')
        df.columns = df.columns.str.strip()
        df['Canal de entrada'] = df['Canal de entrada'].fillna('No capturado').str.strip()
        df_cat = pd.read_csv('clasificacion_canales.csv')
        df_cat['Subcanal'] = df_cat['Subcanal'].str.strip()
        df = df.merge(df_cat, left_on='Canal de entrada', right_on='Subcanal', how='left')
        df['Canal'] = df['Canal'].fillna('No captado')
        return df
    except Exception as e:
        st.error(f"Error al cargar los datos: {e}")
        return None

df = load_data()

if df is not None:
    # Sidebar
    with st.sidebar:
        st.markdown('<h3><span class="material-symbols-outlined">filter_list</span> Filtros</h3>', unsafe_allow_html=True)
        categorias = df['Canal'].unique().tolist()
        cat_seleccionada = st.multiselect("Gran Clasificación", categorias, default=categorias)
        
        canales_disponibles = df[df['Canal'].isin(cat_seleccionada)]['Canal de entrada'].unique().tolist()
        canal_seleccionado = st.multiselect("Canal Detallado", canales_disponibles, default=canales_disponibles)

    # Filtrado
    df_filtered = df[(df['Canal'].isin(cat_seleccionada)) & (df['Canal de entrada'].isin(canal_seleccionado))]

    # Métricas en layout moderno
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        total_p = df_filtered['(No modificar) Contacto'].nunique()
        custom_metric("Total Prospectos", f"{total_p:,}", "groups")
    with m2:
        num_cat = df_filtered['Canal'].nunique()
        custom_metric("Categorías", num_cat, "category")
    with m3:
        num_canales = df_filtered['Canal de entrada'].nunique()
        custom_metric("Canales Activos", num_canales, "hub")
    with m4:
        num_eventos = df_filtered['Evento de origen'].nunique()
        custom_metric("Eventos", num_eventos, "event_available")

    # Contenedor principal con tabs para una navegación limpia
    tab1, tab2 = st.tabs(["[ Clasificación Jerárquica ]", "[ Análisis Detallado ]"])

    with tab1:
        col_sun, col_info = st.columns([2, 1])
        
        with col_sun:
            df_sunburst = df_filtered.groupby(['Canal', 'Canal de entrada']).size().reset_index(name='Cantidad')
            fig_sun = px.sunburst(
                df_sunburst, 
                path=['Canal', 'Canal de entrada'], 
                values='Cantidad',
                color='Canal',
                color_discrete_map={
                    'Medios digitales': '#2E86C1',
                    'Promoción y Admisiones': '#28B463',
                    'No captado': '#CB4335'
                },
                height=500
            )
            fig_sun.update_layout(margin=dict(t=0, l=0, r=0, b=0))
            st.plotly_chart(fig_sun, use_container_width=True)
        
        with col_info:
            st.markdown(f"""
                <div style="background-color: #F2F2F2; padding: 20px; border-radius: 10px; border: 1px solid #D9D9D9;">
                    <h4 style="color: #000000; margin-top:0;"><span class="material-symbols-outlined">info</span> Guía Rápida</h4>
                    <p style="color: #4D4D4D; font-size: 0.9rem;">
                        El gráfico de la izquierda muestra la jerarquía de los canales. 
                        <b>Haz clic</b> en una categoría para profundizar.
                    </p>
                    <hr style="border-top: 1px solid #D9D9D9;">
                    <p style="color: #A0001E; font-weight: 600;">Resumen del Segmento:</p>
                    <ul style="color: #4D4D4D; font-size: 0.85rem;">
                        <li>Mayor concentración: <b>{df_filtered['Canal'].mode()[0]}</b></li>
                        <li>Total eventos únicos: {df_filtered['Evento de origen'].nunique()}</li>
                    </ul>
                </div>
            """, unsafe_allow_html=True)

    with tab2:
        col_left, col_right = st.columns(2)
        
        with col_left:
            st.markdown("##### 📊 Distribución por Clasificación")
            resumen_cat = df_filtered.groupby('Canal')['(No modificar) Contacto'].nunique().reset_index()
            resumen_cat.columns = ['Clasificación', 'Prospectos']
            fig_cat = px.bar(
                resumen_cat, x='Clasificación', y='Prospectos', 
                color='Clasificación', text='Prospectos',
                color_discrete_map={
                    'Medios digitales': '#2E86C1',
                    'Promoción y Admisiones': '#28B463',
                    'No captado': '#CB4335'
                },
                template="plotly_white"
            )
            st.plotly_chart(fig_cat, use_container_width=True)

        with col_right:
            st.markdown("##### 🔎 Top 10 Canales Detallados")
            resumen_canal = df_filtered.groupby('Canal de entrada')['(No modificar) Contacto'].nunique().reset_index()
            resumen_canal.columns = ['Canal', 'Prospectos']
            resumen_canal = resumen_canal.sort_values(by='Prospectos', ascending=False).head(10)
            fig_canal = px.bar(
                resumen_canal, y='Canal', x='Prospectos', 
                orientation='h', text='Prospectos',
                template="plotly_white",
                color_discrete_sequence=['#4D4D4D']
            )
            fig_canal.update_layout(yaxis={'categoryorder':'total ascending'})
            st.plotly_chart(fig_canal, use_container_width=True)

    st.markdown("### <span class='material-symbols-outlined'>list_alt</span> Explorador de Datos", unsafe_allow_html=True)
    detalle_df = df_filtered[['(No modificar) Contacto', 'Nombre completo', 'Canal', 'Canal de entrada', 'Evento de origen']]
    detalle_df.columns = ['ID Contacto', 'Nombre Completo', 'Clasificación', 'Canal Detallado', 'Evento de Registro']
    st.dataframe(detalle_df, use_container_width=True, hide_index=True)

else:
    st.error("Error al inicializar el dashboard. Verifica los archivos de datos.")

st.markdown("---")
st.markdown(
    '<p style="text-align: center; color: #D9D9D9; font-size: 0.8rem;">Sistema de Análisis Estratégico O-2026 | Visual Identity v2.0</p>', 
    unsafe_allow_html=True
)
