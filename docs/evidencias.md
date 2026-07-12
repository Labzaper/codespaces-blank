# Documento de Evidencias: Desarrollo del Dashboard de Prospectos O-2026 📊

Este documento presenta una compilación técnica exhaustiva del proceso de ingeniería, decisiones de diseño, retos técnicos, soluciones implementadas y el impacto de la Inteligencia Artificial Generativa en el desarrollo del **Dashboard de Prospectos O-2026**.

---

## 1. Diseño de la Arquitectura del Dashboard

El dashboard se diseñó siguiendo un patrón arquitectónico monolítico-reactivo integrado, ideal para prototipado rápido y visualización de datos de alto rendimiento con **Streamlit**. La estructura de la arquitectura se subdivide en tres capas lógicas fundamentales:

```
┌────────────────────────────────────────────────────────┐
│               CAPA DE PRESENTACIÓN (UI)                │
│  - Streamlit Web Server                                │
│  - CSS Personalizado e Inyección de HTML (assets.html) │
│  - Navegación Reactiva (st.session_state)             │
│  - Iconografía de Material Symbols Outlined            │
└───────────────────────────┬────────────────────────────┘
                            │
┌───────────────────────────▼────────────────────────────┐
│             CAPA DE VISUALIZACIÓN DINÁMICA             │
│  - Plotly Express (Sunburst, Funnel, Treemap, etc.)    │
│  - Tablas Dinámicas de Pandas con Gradientes           │
│  - Filtros Sincrónicos Interactivos en la Barra Lateral│
└───────────────────────────┬────────────────────────────┘
                            │
┌───────────────────────────▼────────────────────────────┐
│            CAPA DE DATOS Y PROCESAMIENTO               │
│  - Motor Pandas con Openpyxl                           │
│  - Mecanismo de Caché (@st.cache_data)                 │
│  - Joins de Orígenes de Datos (Excel, CSV)             │
│  - Clasificación y Lógica de Transformación de Negocio │
└────────────────────────────────────────────────────────┘
```

### Detalle de las Capas

1. **Capa de Datos y Procesamiento:**
   - **Orígenes de Datos Múltiples:** La aplicación unifica información dispersa proveniente de archivos Excel y CSV:
     - `Contactos_O-2026.xlsx`: Contiene la base de datos operativa de contactos.
     - `Departamentos.xlsx`: Mapea los programas de interés con sus respectivos departamentos institucionales.
     - `Funnel.xlsx`: Define la jerarquía y ordenamiento de las etapas del embudo de conversión.
     - `clasificacion_canales.csv`: Catálogo estandarizado para clasificar los canales de entrada.
   - **Caché Eficiente:** Para evitar sobrecargas de procesamiento al cambiar de filtros, la función `load_data()` se encuentra decorada con `@st.cache_data`. Esto garantiza que los archivos solo se lean del disco y se procesen cuando se detecta un cambio en la firma de los archivos fuente, reduciendo el tiempo de renderizado de segundos a milisegundos.
   - **Transformación de Negocio:** Se implementa una clasificación dinámica de nivel académico analizando prefijos de strings de las campañas de Zapier (`LIC_`, `EDU_`, `POS_`), y se construyen agrupaciones temporales personalizadas para unificar datos históricos del periodo `2017-2023`.

2. **Capa de Visualización Dinámica:**
   - Utiliza **Plotly Express** para la renderización de gráficos vectoriales interactivos y responsivos.
   - Utiliza un sistema centralizado de filtros mutuos. Los filtros aplicados en el sidebar (Periodo, Trimestre, Mes, Gran Clasificación, Canal Detallado, Departamento y Licenciatura) se propagan reactivamente a través de un dataframe filtrado común (`df_filtered`) que alimenta a todos los gráficos simultáneamente.

3. **Capa de Presentación y Estilos (UI):**
   - **Inyección de Identidad Corporativa:** Mediante el uso de `st.html("assets.html")`, se inyectan clases de CSS personalizadas que anulan los estilos predeterminados de Streamlit, logrando un diseño pulido, limpio y profesional alineado a la paleta de colores institucional (Rojo `#E4002B`, Gris Claro `#F2F2F2`, Carbón `#4D4D4D` y Blanco `#FFFFFF`).
   - **Navegación Fluida:** Se implementó una barra de pestañas moderna en la parte superior que lee y escribe en `st.session_state.active_tab`, evitando recargas totales de página innecesarias y proporcionando una experiencia tipo Single Page Application (SPA).

---

## 2. Creación de las Visualizaciones Incluidas

El dashboard cuenta con un amplio repertorio de visualizaciones estratégicas distribuidas en cinco pestañas temáticas:

### A. Clasificación Jerárquica (Gráfico Sunburst)
- **Propósito:** Mostrar visualmente cómo se subdividen las grandes clasificaciones de captación en canales específicos.
- **Creación:** Se generó agrupando los datos por `Canal` (Gran Clasificación) y `Canal de entrada` (Subcanal). Plotly Express construye un gráfico circular concéntrico interactivo que permite hacer clic en el nivel interno para "profundizar" (*drill-down*) y aislar subcanales de forma fluida. Se aplica un mapeo cromático explícito para consistencia visual.

### B. Análisis Detallado (Gráficos de Barra)
- **Distribución por Clasificación:** Gráfico de barras verticales que cuantifica el total de prospectos únicos por gran canal.
- **Top 10 Canales Detallados:** Gráfico de barras horizontales de color neutro (Gris Carbón) ordenado de mayor a menor captación, lo que permite enfocar la atención en las fuentes de tráfico más efectivas de forma inmediata.
- **Distribución por Nivel Académico:** Muestra el rendimiento de las categorías académicas (Licenciatura, Posgrado, Educación Continua, Otros) con una codificación de color exclusiva para cada nivel.

### C. Análisis Temporal (Líneas, Áreas y Proyecciones)
- **Línea de Tiempo Histórica:** Gráfico de línea con marcadores que traza la captación histórica total a lo largo de los periodos (`2017-2023`, `2024`, `2025`, `2026`).
- **Evolución por Departamento y Licenciatura:** Un gráfico de área apilada facetado verticalmente (`facet_col='Departamento'`), que ilustra de manera paralela cómo evoluciona la demanda de cada carrera dentro de sus respectivas áreas académicas.
- **Tendencia y Pronóstico 2026:** Para el ciclo en curso (2026), se segmentan los meses reales transcurridos (Enero a Junio) y se calcula una proyección matemática simple (media móvil de captación) para modelar la estimación de captación de los meses de Julio y Agosto, representados con una línea de color diferenciado.

### D. Análisis por Departamento (Treemap y Tablas ABC)
- **Treemap de Programas:** Organiza de manera visual la jerarquía institucional. El tamaño y color de las tarjetas reflejan el volumen de prospectos por Departamento y Carrera de manera proporcional.
- **Clasificación ABC (Análisis de Pareto):**
  - Se calcula el volumen acumulado de registros por programa para etiquetarlos en bloques: **Bloque A** (primer 70% de prospectos, de alto volumen), **Bloque B** (siguiente 20%) y **Bloque C** (10% final, larga cola).
  - Incluye un filtro interactivo que permite aislar programas por su bloque de rendimiento.
  - La visualización de la tabla de detalle utiliza las capacidades avanzadas de Streamlit (`ProgressColumn` para graficar el total en barras horizontales integradas).
- **Rendimiento ABC por Departamento:** Gráfico de barras agrupadas que compara cómo impactan los bloques A, B y C dentro de cada área de la organización.

### E. Funnel de Conversión (Embudo de Ventas)
- **Gráfico de Embudo (Funnel Chart):** Representa el volumen de prospectos en cada etapa del proceso de inscripción, ordenado inversamente según un campo de control numérico extraído de `Funnel.xlsx`.
- **Pivot Table Térmica de Conversión:** Tabla de porcentajes de conversión por carrera y etapa, estilizada con un gradiente de color rojo (`Reds`) que resalta de forma instantánea qué programas tienen mejores tasas de avance de aspirantes.

---

## 3. Retos Técnicos y Soluciones Implementadas

Durante el proceso de desarrollo y refinamiento del dashboard, surgieron diversos desafíos técnicos que se abordaron con soluciones robustas:

| Reto Técnico / Error Presentado | Causa Raíz | Solución Implementada |
| :--- | :--- | :--- |
| **Error en ordenación de periodos temporales** | La mezcla de periodos en formato texto (`2017-2023`) con años numéricos (`2024`, `2025`, `2026`) causaba un fallo de ordenación alfabética natural (por ejemplo, colocando "2017-2023" después de "2024"). | Se implementó una clave de ordenamiento personalizada utilizando expresiones lambda para forzar a que el periodo unificado histórico reciba la prioridad cronológica menor:<br>`key=lambda x: 2023 if x == '2017-2023' else int(x)` |
| **Pérdida de estado en navegación superior** | Streamlit reejecuta todo el script ante eventos de interfaz (como clics en botones), lo que causaba que la pestaña activa se reiniciara a la pestaña predeterminada. | Se integró el objeto central de memoria `st.session_state` para persistir la clave `active_tab`. Los botones de navegación modifican este estado, y se inyecta una barra de acento roja (`#E4002B`) debajo del botón activo para simular un menú nativo. |
| **Rendimiento degradado por múltiples merges** | Realizar múltiples uniones secuenciales en Pandas (`.merge`) con bases de datos pesadas de Excel y catálogos en cada recarga de página ralentizaba el dashboard. | Se envolvió todo el pipeline de extracción y transformación de datos en una función con el decorador `@st.cache_data`. El procesamiento pesado ocurre solo una vez al iniciar la aplicación o cuando cambian los datos del disco. |
| **Valores nulos en columnas clave para filtros** | La presencia de datos vacíos en campos como `Canal de entrada` y `Campaña zapier` provocaba excepciones lógicas en operaciones de cadenas o filtros vacíos en la UI. | Se aplicaron limpiezas sistemáticas en la lectura de datos con `.fillna('No capturado')`, `.str.strip()` para eliminar espacios invisibles y estructuras defensivas `try-except` para evitar caídas catastróficas. |

---

## 4. Proceso de Refinamiento de Componentes

La evolución de la interfaz gráfica y los componentes interactivos se basó en los principios de consistencia, jerarquía y retroalimentación interactiva:

1. **Evolución del Estilo Visual:**
   - Se descartó el diseño predeterminado de Streamlit (que utiliza colores genéricos e interfaces planas) para dar paso a una inyección limpia de hojas de estilo CSS.
   - Las tarjetas de métricas por defecto de Streamlit (`st.metric`) se rediseñaron por completo. Se crearon contenedores HTML personalizados (`metric-card`) con bordes izquierdos gruesos en color rojo (`#E4002B`), fuentes tipográficas consistentes y sombras sutiles que aportan profundidad visual.

2. **Integración de Iconografía Contextual:**
   - Se inyectó la librería **Material Symbols Outlined** de Google. Esto permitió que cada métrica clave y sección del dashboard contara con un icono semánticamente relevante (por ejemplo, `groups` para prospectos, `hub` para canales y `event_available` para eventos), enriqueciendo la usabilidad y legibilidad de la interfaz.

3. **Uso de Tablas y Visualizaciones Avanzadas:**
   - En lugar de presentar tablas de datos planas, se refinó la visualización de los datos tabulares mediante el uso de `st.dataframe` configurado con `ProgressColumn` para representar volúmenes relativos.
   - Las tasas del embudo de conversión se estilizaron programáticamente con gradientes de color térmicos dinámicos, permitiendo a los tomadores de decisiones captar anomalías o éxitos de conversión en un segundo de visualización.

---

## 5. Participación de la Inteligencia Artificial Generativa (Gemini)

La Inteligencia Artificial Generativa, personificada por **Gemini**, actuó como un copiloto de desarrollo y consultor de arquitectura a lo largo del ciclo de vida del proyecto. Su rol incluyó:

* **Soporte Arquitectónico Activo (Streamlit Skill):** Al activar la habilidad especializada `developing-with-streamlit`, Gemini descubrió e interpretó la configuración de la versión instalada localmente de Streamlit, asegurando que las funciones y características utilizadas (como `st.html` o la estructura de caché) correspondieran exactamente a las mejores prácticas de la versión del framework.
* **Diseño del Pipeline de Datos:** Gemini ayudó a formular la lógica secuencial en Pandas para procesar las bases de datos de Excel y el catálogo CSV, estructurando combinaciones de bases (`merge`) óptimas y proponiendo transformaciones eficientes como el agrupamiento temporal `2017-2023`.
* **Desarrollo Rápido de Estilos e Interfaz (UI/UX):** Proporcionó la estructura exacta de inyección HTML/CSS en `assets.html` para anular la estética por defecto de Streamlit, diseñando los componentes de tarjetas de métricas KPI modernas y la barra de navegación interactiva.
* **Depuración Eficiente de Errores Complejos:** Diagnosticó de manera proactiva las inconsistencias surgidas en la ordenación híbrida de periodos temporales (mezclas de texto y números) y propuso funciones lambda elegantes para ordenar correctamente el eje temporal de los gráficos.
* **Mantenimiento y Documentación de Entorno:** Automatizó la generación de archivos del repositorio, tales como el archivo de requerimientos `requirements.txt` y la documentación general de instalación y arranque en `readme.md`.

---

## 6. Reflexión sobre la Utilidad de Gemini en la Creación de este Reporte

La elaboración de este reporte técnico de evidencias es un testimonio directo de la utilidad y eficiencia de la Inteligencia Artificial Generativa en el flujo de trabajo moderno de desarrollo de software:

* **Consolidación de Contexto Instantánea:** Gemini es capaz de procesar el código completo de la aplicación, las hojas de estilo y los metadatos del entorno para estructurar un documento técnico profundo, omitiendo la necesidad de resúmenes manuales propensos a olvidos.
* **Rigurosidad Técnica y Estilo:** Garantiza que el lenguaje técnico empleado sea preciso y alineado con los estándares de la ingeniería de software profesional, estructurando el documento en secciones jerárquicas y tablas comparativas de fácil lectura.
* **Ahorro Sustancial de Tiempo:** Redactar un documento técnico de esta profundidad tomaría horas de trabajo manual. Gemini lo genera en segundos, permitiendo al equipo de ingeniería concentrarse en la optimización de código y análisis de negocio, acelerando de forma exponencial el tiempo de entrega (*Time to Market*) de la solución informática.
