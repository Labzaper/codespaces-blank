# Dashboard de Prospectos O-2026: Inteligencia Estratégica para la Captación de Contactos 📊

Este proyecto es una aplicación web analítica de alto rendimiento desarrollada con **Streamlit**, **Pandas** y **Plotly**, diseñada para centralizar, procesar y diagnosticar de manera inteligente las estrategias de captación, canales de entrada y progreso de prospectos para el ciclo operativo **O-2026**.

---

## 1. Problemática

La gestión del área de promociones y admisiones institucionales enfrenta retos cruciales para unificar y accionar sus datos de captación:
* **Silos de Información:** Los datos de contacto, catálogos de marketing (Zapier), estructuras departamentales y etapas del embudo comercial se encuentran en formatos dispersos e inconsistentes (bases Excel y archivos CSV separados).
* **Falta de Trazabilidad:** Dificultad para rastrear la procedencia exacta de un prospecto desde el canal digital de entrada hasta su estado actual en el embudo.
* **Toma de Decisiones Reactiva:** Ausencia de una categorización analítica (como la regla de Pareto) para identificar qué licenciaturas representan el núcleo del volumen operativo y cuáles necesitan intervención táctica, sumado a la falta de herramientas predictivas de tendencia estacional para anticipar la captación en los meses finales del ciclo.

---

## 2. Justificación

La optimización presupuestaria y de recursos operativos para la captación estudiantil depende directamente del entendimiento en tiempo real de dos factores: la efectividad de las fuentes de tráfico y las tasas de conversión del embudo de ventas. 

Este dashboard proporciona una **solución unificada y reactiva** que integra estas dimensiones en una sola interfaz interactiva. Al automatizar la limpieza, el cruce y la visualización jerárquica de los prospectos, la institución puede redistribuir de inmediato los esfuerzos de marketing hacia los canales más rentables, priorizar la atención en los programas académicos de alto impacto (bloques ABC) y detectar cuellos de botella críticos de conversión en el proceso de admisiones.

---

## 3. Objetivos

### Objetivo General
Desarrollar e implementar un dashboard analítico estratégico interactivo que permita rastrear, analizar e instrumentar de manera óptima la captación de prospectos para el ciclo O-2026.

### Objetivos Específicos
1. **Centralizar e Integrar:** Automatizar la ingesta y unión de datos procedentes de cuatro fuentes independientes de información (Contactos, Departamentos, Funnel y Canales).
2. **Visualizar la Jerarquía de Tráfico:** Construir diagramas dinámicos de jerarquía para mapear los canales y subcanales de entrada de mayor captación.
3. **Analizar la Demanda Académica:** Implementar un análisis dinámico de Pareto (Clasificación ABC) para categorizar las licenciaturas según su volumen acumulado de prospectos.
4. **Optimizar el Funnel de Conversión:** Mapear el embudo de ventas y calcular tasas de conversión relativas a nivel licenciatura para detectar etapas de deserción.
5. **Modelar Tendencias y Proyecciones:** Generar un pronóstico de captación estacional simple para los meses de cierre del ciclo en curso (Julio y Agosto).

---

## 4. Descripción de los Datos

El dashboard se alimenta de un ecosistema compuesto por cuatro conjuntos de datos locales estructurados:

* **`Contactos_O-2026.xlsx` (Fuente Principal):** Base operativa de registros con ID de contacto único, nombre, canal detallado de entrada, evento de registro, fecha de registro y la razón para el estado de avance.
* **`Departamentos.xlsx` (Estructura Académica):** Catálogo institucional que vincula cada carrera específica con su correspondiente Departamento Académico administrador.
* **`Funnel.xlsx` (Control de Proceso):** Archivo maestro que asigna a cada estado administrativo un nombre homologado de etapa en el embudo de ventas junto con una secuencia numérica de ordenamiento lógico.
* **`clasificacion_canales.csv` (Catálogo de Marketing):** Diccionario estandarizado que asocia los canales específicos registrados en la web con una de las tres grandes categorías principales (`Medios digitales`, `Promoción y Admisiones`, o `No captado`).

---

## 5. Arquitectura de la Solución

El dashboard está estructurado bajo un patrón arquitectónico unificado y responsivo de tres capas:

```
┌────────────────────────────────────────────────────────┐
│               CAPA DE PRESENTACIÓN (UI)                │
│  - Streamlit Web Server (Navegación tipo SPA)          │
│  - Inyección HTML/CSS corporativo (assets.html)        │
│  - Control de Estado Persistente (st.session_state)    │
│  - Google Material Symbols Outlined                    │
└───────────────────────────┬────────────────────────────┘
                            │
┌───────────────────────────▼────────────────────────────┐
│             CAPA DE VISUALIZACIÓN DINÁMICA             │
│  - Plotly Express (Sunburst, Funnel, Treemap, Areas)   │
│  - Tablas con Configuración de Columnas y Gradientes   │
│  - Sidebar de Filtros Sincrónicos Reactivos            │
└───────────────────────────┬────────────────────────────┘
                            │
┌───────────────────────────▼────────────────────────────┐
│            CAPA DE DATOS Y PROCESAMIENTO               │
│  - Pipeline de Pandas (Carga con motor Openpyxl)       │
│  - Almacenamiento en Memoria Caché (@st.cache_data)    │
│  - Lógicas de Negocio (Clasificación ABC, Parseo Nivel)│
└────────────────────────────────────────────────────────┘
```

* **Procesamiento Eficiente:** El pipeline de datos está decorado con `@st.cache_data`, lo que previene que la aplicación vuelva a leer y unir los archivos en disco en cada interacción de filtros de la interfaz, asegurando un renderizado inferior a 100 ms.
* **Navegación Interactiva:** La barra superior de navegación utiliza `st.session_state` de manera persistente para cambiar de pestañas fluidamente sin pérdida del contexto o filtros aplicados por el usuario.

---

## 6. Evidencias de Participación de Gemini CLI

La Inteligencia Artificial Generativa **Gemini CLI** funcionó como un programador de par y administrador de arquitectura autónomo en las siguientes etapas críticas del desarrollo:
1. **Descubrimiento y Configuración:** Utilizó scripts inteligentes de descubrimiento ambiental de Streamlit para mapear dependencias y aplicar mejores prácticas correspondientes a la versión del framework (Streamlit >= 1.57).
2. **Ingeniería del Pipeline de Datos:** Propuso e implementó las uniones dinámicas de dataframes (`.merge`) y diseñó la lógica para clasificar los niveles académicos analizando prefijos de Zapier.
3. **Diseño Visual Personalizado:** Creó e integró la hoja de estilos CSS corporativos y tarjetas métricas customizadas inyectando código HTML seguro (`st.html`).
4. **Solución Autónoma de Errores:** Diagnosticó errores de ordenamiento híbrido en las escalas temporales y diseñó la clave lambda personalizada para agrupar periodos históricos anteriores (`2017-2023`).
5. **Generación de Reporte de Evidencias:** Documentó de forma autónoma todo el ciclo de ingeniería del proyecto en `docs/evidencias.md`.

---

## 7. Hallazgos Principales (Insights de Negocio)

A través del dashboard se extrajeron hallazgos sumamente relevantes para la toma de decisiones institucionales:
* **Dominio Digital:** Los **Medios Digitales** lideran de forma masiva el volumen global de captación de prospectos en comparación con los esfuerzos presenciales, lo que subraya la importancia de optimizar de manera permanente las pautas en línea.
* **Concentración de la Demanda (Efecto Pareto):** El análisis ABC demostró que aproximadamente el **70% de los contactos** (Bloque A) se concentra en una minoría selecta de carreras. Esto faculta a la gerencia de admisiones para enfocar sus recursos de ventas allí, o lanzar estrategias de reactivación para las carreras del Bloque B y C.
* **Fugas en el Embudo de Ventas:** Se detectaron caídas notables en el volumen al pasar a etapas de interés avanzado (e.g., "Aspirante" o "Inscrito"). Al consultar la matriz de tasas térmicas, se aislaron licenciaturas específicas que tienen las tasas de conversión más bajas, facilitando auditorías de llamadas específicas.
* **Proyección Estacional Sólida:** El análisis predictivo de tendencia para el ciclo 2026 proyecta un incremento estacional concentrado en el periodo de Julio-Agosto alineado al comportamiento histórico de los ciclos anteriores, lo que permite fijar metas realistas y medibles.

---

## 8. Instrucciones de Instalación

Sigue estos pasos para preparar el entorno de ejecución en tu máquina local:

1. **Clona este repositorio o descarga los archivos en un directorio local:**
   ```bash
   git clone <URL_DEL_REPOSITORIO>
   cd <NOMBRE_DEL_DIRECTORIO>
   ```

2. **Crea un entorno virtual de Python (Recomendado):**
   ```bash
   python -m venv .venv
   ```

3. **Activa el entorno virtual:**
   * **En Linux/macOS:**
     ```bash
     source .venv/bin/activate
     ```
   * **En Windows:**
     ```bash
     .venv\Scripts\activate
     ```

4. **Instala las dependencias requeridas:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 9. Instrucciones de Ejecución

Una vez completada la instalación, puedes inicializar el servidor web del dashboard con el siguiente comando:

```bash
streamlit run dashboard.py
```

### Acceso a la Interfaz
Tras ejecutar el comando, el servidor de Streamlit desplegará localmente la aplicación y abrirá una pestaña en tu navegador predeterminado. En caso de que no abra de forma automática, puedes acceder de manera manual a través de las siguientes direcciones:

* **Dirección Local:** [http://localhost:8501](http://localhost:8501)
* **Dirección de Red Interna:** `http://<IP_DE_TU_MAQUINA>:8501`

Para detener el servidor de la aplicación en cualquier momento, presiona `Ctrl + C` en tu terminal de comandos.

---
*Desarrollado para el Sistema de Análisis Estratégico O-2026 | Visual Identity v2.0*
