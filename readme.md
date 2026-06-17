# Dashboard de Prospectos O-2026 📊

Este proyecto es una aplicación interactiva desarrollada con **Streamlit** para el análisis estratégico de canales de entrada y captación de contactos para el ciclo O-2026.

## Características Principales

- **Métricas KPI:** Visualización rápida del total de prospectos, categorías, canales activos y eventos.
- **Análisis Jerárquico:** Gráfico Sunburst interactivo para explorar la relación entre grandes clasificaciones y canales detallados.
- **Distribución Visual:** Gráficos de barras que muestran la distribución por clasificación y el Top 10 de canales con mayor captación.
- **Explorador de Datos:** Tabla detallada con filtros aplicados para una revisión profunda de los registros.
- **Filtros Dinámicos:** Segmentación de datos por Gran Clasificación y Canal Detallado a través de la barra lateral.
- **Identidad Visual Personalizada:** Interfaz estilizada con fuentes de Material Symbols y CSS personalizado para una experiencia moderna.

## Estructura de Archivos

- `dashboard.py`: Archivo principal de la aplicación Streamlit.
- `requirements.txt`: Lista de dependencias de Python necesarias.
- `Contactos_O-2026.xlsx`: Fuente de datos principal (Excel).
- `clasificacion_canales.csv`: Catálogo de clasificación de canales.
- `Colores.csv`: Archivo de configuración de colores (si aplica).

## Instalación y Uso

1. **Clonar el repositorio** (o descargar los archivos).
2. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Ejecutar la aplicación:**
   ```bash
   streamlit run dashboard.py
   ```

## Tecnologías Utilizadas

- **Python 3.x**
- **Streamlit**: Framework para aplicaciones web de datos.
- **Pandas**: Manipulación y análisis de datos.
- **Plotly Express**: Generación de gráficos interactivos.
- **Openpyxl**: Motor para lectura de archivos Excel.
- **Material Symbols**: Iconografía moderna.

---
*Desarrollado para el Sistema de Análisis Estratégico O-2026 | Visual Identity v2.0*
