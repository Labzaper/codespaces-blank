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

st.html('<div class="main-title"><span class="material-symbols-outlined" style="font-size: 40px;">analytics</span> Dashboard de Prospectos 2026</div>')
st.markdown('<p style="color: #4D4D4D; margin-bottom: 2rem;">Análisis estratégico de canales de entrada y captación de contactos.</p>', unsafe_allow_html=True)

# Carga de datos
@st.cache_data
def load_data():
    try:
        df = pd.read_excel('Contactos_O-2026.xlsx', engine='openpyxl')
        df.columns = df.columns.str.strip()
        df['Canal de entrada'] = df['Canal de entrada'].fillna('No capturado').str.strip()
        
        # Categorización de Nivel Académico
        def clasificar_nivel(campana):
            campana = str(campana).upper()
            if campana.startswith('LIC_') or 'LICENCIATURA' in campana:
                return 'Licenciatura'
            elif campana.startswith('EDU_'):
                return 'Educación contínua'
            elif campana.startswith('POS_'):
                return 'Posgrado'
            else:
                return 'Otros'
        
        df['Nivel'] = df['Campaña zapier'].apply(clasificar_nivel)
        
        # Procesamiento de fecha
        df['Fecha de registro'] = pd.to_datetime(df['Fecha de registro'])
        df['Año'] = df['Fecha de registro'].dt.year
        df['Trimestre'] = df['Fecha de registro'].dt.quarter
        df['Mes'] = df['Fecha de registro'].dt.month_name()
        
        # Crear columna de Periodo para agrupar años anteriores
        def clasificar_periodo(anio):
            if anio <= 2023:
                return '2017-2023'
            else:
                return str(anio)
        
        df['Periodo'] = df['Año'].apply(clasificar_periodo)
        
        # Merge Departamentos
        df_deptos = pd.read_excel('Departamentos.xlsx', sheet_name='Departamentos', engine='openpyxl')
        df = df.merge(df_deptos[['Licenciatura', 'Departamento']], left_on='Programa de interes 1', right_on='Licenciatura', how='left')
        df['Departamento'] = df['Departamento'].fillna('Sin Clasificación')
        
        # Merge Funnel
        df_funnel = pd.read_excel('Funnel.xlsx', engine='openpyxl')
        df = df.merge(df_funnel[['Etiquetas de fila', 'Etapa del funnel', 'Ordenamiento']], left_on='Razón para el estado', right_on='Etiquetas de fila', how='left')
        df['Etapa del funnel'] = df['Etapa del funnel'].fillna('Sin Clasificación')
        df['Ordenamiento'] = df['Ordenamiento'].fillna(0)
        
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
        
        # Filtros de Tiempo
        st.markdown("#### Filtros Temporales")
        # Ensure consistent types for sorting
        periodos = sorted(df['Periodo'].unique().tolist(), key=lambda x: 2023 if x == '2017-2023' else int(x))
        periodos_sel = st.multiselect("Periodo", periodos, default=periodos)
        
        trimestres = sorted(df['Trimestre'].unique().tolist())
        trim_sel = st.multiselect("Trimestre", trimestres, default=trimestres)
        
        meses = df['Mes'].unique().tolist()
        mes_sel = st.multiselect("Mes", meses, default=meses)
        
        # Filtros de Canal
        st.markdown("#### Filtros de Canal")
        categorias = df['Canal'].unique().tolist()
        cat_seleccionada = st.multiselect("Gran Clasificación", categorias, default=categorias)
        
        canales_disponibles = df[df['Canal'].isin(cat_seleccionada)]['Canal de entrada'].unique().tolist()
        canal_seleccionado = st.multiselect("Canal Detallado", canales_disponibles, default=canales_disponibles)
        
        # Filtros Adicionales
        st.markdown("#### Filtros Académicos")
        deptos_disp = sorted(df['Departamento'].unique().tolist())
        depto_sel = st.multiselect("Departamento", deptos_disp, default=deptos_disp)
        
        lics_disp = sorted(df['Programa de interes 1'].dropna().unique().tolist())
        lic_sel = st.multiselect("Licenciatura", lics_disp, default=lics_disp)

    # Filtrado
    df_filtered = df[
        (df['Periodo'].isin(periodos_sel)) & 
        (df['Trimestre'].isin(trim_sel)) & 
        (df['Mes'].isin(mes_sel)) & 
        (df['Canal'].isin(cat_seleccionada)) & 
        (df['Canal de entrada'].isin(canal_seleccionado)) &
        (df['Departamento'].isin(depto_sel)) &
        (df['Programa de interes 1'].isin(lic_sel))
    ]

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

    # Custom Menu Navigation
    if 'active_tab' not in st.session_state:
        st.session_state.active_tab = "Clasificación"
        
    menu_cols = st.columns(5)
    
    with menu_cols[0]:
        if st.button("🔀 Clasificación", use_container_width=True):
            st.session_state.active_tab = "Clasificación"
        if st.session_state.active_tab == "Clasificación":
            st.markdown("<div style='height: 2px; background-color: #E4002B;'></div>", unsafe_allow_html=True)
            
    with menu_cols[1]:
        if st.button("🔍 Análisis Detallado", use_container_width=True):
            st.session_state.active_tab = "Análisis Detallado"
        if st.session_state.active_tab == "Análisis Detallado":
            st.markdown("<div style='height: 2px; background-color: #E4002B;'></div>", unsafe_allow_html=True)

    with menu_cols[2]:
        if st.button("🕒 Análisis Temporal", use_container_width=True):
            st.session_state.active_tab = "Análisis Temporal"
        if st.session_state.active_tab == "Análisis Temporal":
            st.markdown("<div style='height: 2px; background-color: #E4002B;'></div>", unsafe_allow_html=True)
            
    with menu_cols[3]:
        if st.button("🏢 Análisis por Departamento", use_container_width=True):
            st.session_state.active_tab = "Análisis por Departamento"
        if st.session_state.active_tab == "Análisis por Departamento":
            st.markdown("<div style='height: 2px; background-color: #E4002B;'></div>", unsafe_allow_html=True)

    with menu_cols[4]:
        if st.button("🚩 Funnel de Conversión", use_container_width=True):
            st.session_state.active_tab = "Funnel de Conversión"
        if st.session_state.active_tab == "Funnel de Conversión":
            st.markdown("<div style='height: 2px; background-color: #E4002B;'></div>", unsafe_allow_html=True)
            
    st.markdown("<hr style='border: 1px solid #D9D9D9; margin: 0;'>", unsafe_allow_html=True)
    st.write(" ") # Spacer

    # Content based on active tab
    if st.session_state.active_tab == "Clasificación":
        st.html('<div style="background-color: #E4002B; color: white; padding: 15px; border-radius: 10px; margin-bottom: 20px; font-size: 1.5rem; font-weight: bold; text-align: center;">📊 Clasificación Jerárquica</div>')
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
                        <li>Mayor concentración: <b>{df_filtered['Canal'].mode()[0] if not df_filtered.empty else 'N/A'}</b></li>
                        <li>Total eventos únicos: {df_filtered['Evento de origen'].nunique()}</li>
                    </ul>
                </div>
            """, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("##### 📊 Correlación Estratégica: Canal vs Etapa del Funnel")
        df_corr = df_filtered.groupby(['Canal', 'Etapa del funnel']).size().reset_index(name='Cantidad')
        fig_corr = px.bar(
            df_corr, x='Canal', y='Cantidad', color='Etapa del funnel',
            template="plotly_white",
            barmode='stack',
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        st.plotly_chart(fig_corr, use_container_width=True)

    elif st.session_state.active_tab == "Análisis Detallado":
        st.html('<div style="background-color: #E4002B; color: white; padding: 15px; border-radius: 10px; margin-bottom: 20px; font-size: 1.5rem; font-weight: bold; text-align: center;">🔍 Análisis Detallado</div>')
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

        st.markdown("##### 📚 Distribución por Nivel Académico")
        resumen_nivel = df_filtered.groupby('Nivel')['(No modificar) Contacto'].nunique().reset_index()
        resumen_nivel.columns = ['Nivel', 'Prospectos']
        fig_nivel = px.bar(
            resumen_nivel, x='Nivel', y='Prospectos', 
            text='Prospectos',
            template="plotly_white",
            color='Nivel',
            color_discrete_map={
                'Licenciatura': '#2E86C1',
                'Posgrado': '#28B463',
                'Educación contínua': '#F1C40F',
                'Otros': '#CB4335'
            }
        )
        st.plotly_chart(fig_nivel, use_container_width=True)

    elif st.session_state.active_tab == "Análisis Temporal":
        st.html('<div style="background-color: #E4002B; color: white; padding: 15px; border-radius: 10px; margin-bottom: 20px; font-size: 1.5rem; font-weight: bold; text-align: center;">📈 Análisis Temporal</div>')
        st.markdown("##### 📈 Línea de Tiempo de Registro de Prospectos")
        # Aseguramos que sea por Periodo
        df_tiempo = df_filtered.groupby(['Periodo']).size().reset_index(name='Prospectos')
        
        # Ordenar cronológicamente
        orden_periodos = ['2017-2023', '2024', '2025', '2026']
        df_tiempo['Periodo'] = pd.Categorical(df_tiempo['Periodo'], categories=orden_periodos, ordered=True)
        df_tiempo = df_tiempo.sort_values('Periodo')
        
        fig_tiempo = px.line(
            df_tiempo, x='Periodo', y='Prospectos',
            template="plotly_white", markers=True,
            color_discrete_sequence=['#E4002B']
        )
        st.plotly_chart(fig_tiempo, use_container_width=True)
        
        st.markdown("##### 📅 Registro de Prospectos por Departamento y Licenciatura")
        # Agrupamos por Periodo, Departamento y Licenciatura
        df_tiempo_depto = df_filtered.groupby(['Periodo', 'Departamento', 'Programa de interes 1']).size().reset_index(name='Prospectos')
        
        fig_tiempo_depto = px.area(
            df_tiempo_depto, x='Periodo', y='Prospectos', 
            color='Programa de interes 1', facet_col='Departamento', facet_col_wrap=1,
            template="plotly_white",
            height=1200
        )
        st.plotly_chart(fig_tiempo_depto, use_container_width=True)
        
        st.markdown("##### 🔮 Tendencia y Pronóstico 2026")
        
        # Data for 2026
        df_2026 = df_filtered[df_filtered['Año'] == 2026].copy()
        meses_orden = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August']
        monthly_counts = df_2026.groupby('Mes').size().reindex(meses_orden).fillna(0)
        
        # Simple forecast based on average of first 6 months
        avg_monthly = monthly_counts.iloc[:6].mean()
        
        # Create plot data limited to August
        plot_data = pd.DataFrame({
            'Mes': meses_orden,
            'Prospectos': [
                monthly_counts['January'], monthly_counts['February'], monthly_counts['March'], 
                monthly_counts['April'], monthly_counts['May'], monthly_counts['June'],
                avg_monthly, avg_monthly
            ],
            'Tipo': ['Real']*6 + ['Pronóstico']*2
        })
        
        fig_2026 = px.line(
            plot_data, x='Mes', y='Prospectos', color='Tipo',
            markers=True, template="plotly_white",
            color_discrete_map={'Real': '#E4002B', 'Pronóstico': '#A0001E'}
        )
        # Force order of X axis
        fig_2026.update_xaxes(categoryorder='array', categoryarray=meses_orden)
        st.plotly_chart(fig_2026, use_container_width=True)

    elif st.session_state.active_tab == "Análisis por Departamento":
        st.html('<div style="background-color: #E4002B; color: white; padding: 15px; border-radius: 10px; margin-bottom: 20px; font-size: 1.5rem; font-weight: bold; text-align: center;">🏢 Análisis por Departamento</div>')
        st.markdown("##### 🏢 Prospectos por Departamento y Licenciatura")
        # Ensure we group correctly
        df_depto = df_filtered.groupby(['Departamento', 'Programa de interes 1']).size().reset_index(name='Prospectos')
        fig_depto = px.treemap(
            df_depto, path=['Departamento', 'Programa de interes 1'], values='Prospectos',
            template="plotly_white",
            color='Departamento'
        )
        st.plotly_chart(fig_depto, use_container_width=True)

        st.markdown("##### 📊 Clasificación ABC de Licenciaturas")
        
        # Calculate volumes
        lic_vol = df_filtered.groupby('Programa de interes 1')['(No modificar) Contacto'].nunique().sort_values(ascending=False).reset_index()
        total_vol = lic_vol['(No modificar) Contacto'].sum()
        lic_vol['Cumulativo'] = lic_vol['(No modificar) Contacto'].cumsum() / total_vol
        
        def get_abc(val):
            if val <= 0.7: return 'A'
            elif val <= 0.9: return 'B'
            else: return 'C'
            
        lic_vol['Clasificación'] = lic_vol['Cumulativo'].apply(get_abc)
        
        # Add filtering by ABC block
        abc_sel = st.multiselect("Filtrar por Bloque ABC", ['A', 'B', 'C'], default=['A', 'B', 'C'])
        lic_vol_filt = lic_vol[lic_vol['Clasificación'].isin(abc_sel)]
        
        # Merge back to detail
        df_table = df_filtered.merge(lic_vol_filt[['Programa de interes 1', 'Clasificación']], on='Programa de interes 1')
        
        # Display enhanced table
        st.dataframe(
            df_table.groupby(['Clasificación', 'Departamento', 'Programa de interes 1', 'Razón para el estado']).size().reset_index(name='Total'),
            column_config={
                "Clasificación": st.column_config.SelectboxColumn(options=["A", "B", "C"]),
                "Total": st.column_config.ProgressColumn(format="%d"),
            },
            use_container_width=True
        )

        st.markdown("##### 📈 Comportamiento de Bloques ABC por Departamento")
        df_abc_depto = df_table.groupby(['Departamento', 'Clasificación']).size().reset_index(name='Total')
        fig_abc_depto = px.bar(
            df_abc_depto, x='Departamento', y='Total', color='Clasificación',
            barmode='group', template="plotly_white",
            color_discrete_map={'A': '#28B463', 'B': '#F1C40F', 'C': '#CB4335'}
        )
        st.plotly_chart(fig_abc_depto, use_container_width=True)

    elif st.session_state.active_tab == "Funnel de Conversión":
        st.html('<div style="background-color: #E4002B; color: white; padding: 15px; border-radius: 10px; margin-bottom: 20px; font-size: 1.5rem; font-weight: bold; text-align: center;">🚩 Funnel de Conversión</div>')
        
        # Funnel chart
        df_funnel_plot = df_filtered.groupby(['Etapa del funnel', 'Ordenamiento']).size().reset_index(name='Prospectos')
        df_funnel_plot = df_funnel_plot.sort_values('Ordenamiento', ascending=False)
        
        fig_funnel = px.funnel(
            df_funnel_plot, x='Prospectos', y='Etapa del funnel',
            template="plotly_white",
            color_discrete_sequence=['#E4002B']
        )
        st.plotly_chart(fig_funnel, use_container_width=True)
        
        st.markdown("##### 📈 Tasas de Conversión por Licenciatura")
        # Calculate conversion rates
        conv_pivot = df_filtered.groupby(['Programa de interes 1', 'Departamento', 'Etapa del funnel']).size().unstack(fill_value=0)
        conv_rates = conv_pivot.div(conv_pivot.sum(axis=1), axis=0) * 100
        
        st.dataframe(conv_rates.sort_values(by='Aspirante', ascending=False).style.background_gradient(cmap='Reds', subset=['Aspirante']), use_container_width=True)
        
        st.markdown("##### 📝 Detalle de Conversión")
        st.dataframe(df_filtered[['(No modificar) Contacto', 'Nombre completo', 'Etapa del funnel', 'Razón para el estado']].reset_index(drop=True), use_container_width=True)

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
