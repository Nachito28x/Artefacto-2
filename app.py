# app.py
import streamlit as st
import pandas as pd
from detector import escanear_ineficiencias
from main import analizar_metrica_con_ia

# Configuración de página con estética de software profesional
st.set_page_config(
    page_title="Centro de Desempeño Operacional", 
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Dataset de Simulación Estructurado como un volcado de base de datos de tareas real
def obtener_registros_defecto():
    return [
        {"id_tarea": "T1", "titulo": "Diseño de interfaces", "estado": "completado", "responsable": "Ana Gómez", "dias_sin_cambios": 0},
        {"id_tarea": "T2", "titulo": "Flujos de usuario", "estado": "en proceso", "responsable": "Ana Gómez", "dias_sin_cambios": 2},
        {"id_tarea": "T3", "titulo": "Validación de historias", "estado": "en curso", "responsable": "Sofía Rodríguez", "dias_sin_cambios": 6},
        {"id_tarea": "T4", "titulo": "Reunión de sprint", "estado": "en proceso", "responsable": "Sofía Rodríguez", "dias_sin_cambios": 1},
        {"id_tarea": "T5", "titulo": "Refactorización core", "estado": "en proceso", "responsable": "Juan Pérez", "dias_sin_cambios": 14},
        {"id_tarea": "T6", "titulo": "Fix de estilos", "estado": "en curso", "responsable": "Carlos Mendoza", "dias_sin_cambios": 8},
        {"id_tarea": "T7", "titulo": "Atención tickets", "estado": "en proceso", "responsable": "Carlos Mendoza", "dias_sin_cambios": 12}
    ]

# Inicialización de estados de navegación y almacenamiento de datos procesados
if "pantalla" not in st.session_state:
    st.session_state.pantalla = "general"
if "empleado_seleccionado" not in st.session_state:
    st.session_state.empleado_seleccionado = None
if "informes_ia" not in st.session_state:
    st.session_state.informes_ia = {}
if "vista_actual" not in st.session_state:
    st.session_state.vista_actual = "Todos"

# GARANTÍA DE CARGA: Asegura que los datos existan antes de renderizar la UI
if "datos_procesados" not in st.session_state or st.session_state.datos_procesados is None:
    st.session_state.datos_procesados = escanear_ineficiencias(obtener_registros_defecto())

# ESTILO INSPIRADO EN ASANA & HARVEST (Líneas finas, tipografía limpia, colores de control)
st.markdown("""
    <style>
    .stApp {
        background-color: #f6f8fa;
        color: #1f2328;
    }
    h1, h2, h3, h4 {
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
        color: #1f2328 !important;
        font-weight: 600 !important;
    }
    /* Estilo Harvest: Tarjetas de impacto financiero */
    .harvest-card {
        background-color: #ffffff;
        padding: 18px;
        border-radius: 6px;
        border: 1px solid #d0d7de;
        border-top: 4px solid #f06a6a; /* Alerta visual de fuga */
        margin-bottom: 16px;
    }
    .harvest-card.stable {
        border-top: 4px solid #2da44e; /* Éxito */
    }
    .harvest-label {
        font-size: 12px;
        color: #57606a;
        text-transform: uppercase;
        font-weight: 600;
        letter-spacing: 0.3px;
    }
    .harvest-value {
        font-size: 24px;
        font-weight: 700;
        color: #24292f;
        margin-top: 4px;
    }
    /* Alertas de salud del equipo basadas en detector.py */
    .badge-alert {
        background-color: #ffebe9;
        color: #cf222e;
        padding: 4px 8px;
        border-radius: 4px;
        font-size: 12px;
        font-weight: 600;
        border: 1px solid rgba(207, 34, 46, 0.15);
    }
    .badge-stable {
        background-color: #dafbe1;
        color: #1a7f37;
        padding: 4px 8px;
        border-radius: 4px;
        font-size: 12px;
        font-weight: 600;
        border: 1px solid rgba(26, 127, 55, 0.15);
    }
    /* Bloque de informe de IA corporativo */
    .box-ia { 
        background-color: #f8fafc; 
        padding: 20px; 
        border-radius: 6px; 
        border: 1px solid #e2e8f0;
        border-left: 4px solid #0284c7; 
        margin-bottom: 24px; 
        color: #334155;
        font-size: 14px;
        line-height: 1.5;
    }
    /* Botones ejecutivos firmes */
    .stButton>button {
        width: 100%;
        background-color: #ffffff !important;
        color: #24292f !important;
        border: 1px solid #d0d7de !important;
        padding: 5px 12px !important;
        border-radius: 6px !important;
        font-weight: 600 !important;
        font-size: 13px !important;
        box-shadow: 0 1px 0 rgba(27,31,36,0.04);
    }
    .stButton>button:hover {
        background-color: #f3f4f6 !important;
        border-color: #8c959f !important;
    }
    </style>
""", unsafe_allow_html=True)

# PANTALLA PRINCIPAL: TABLERO DE CONTROL OPERATIVO
if st.session_state.pantalla == "general":
    
    st.markdown("<h1 style='margin-bottom: 4px;'>Performance Control Center</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #57606a !important; font-size: 14px; margin-bottom: 24px;'>monitoreo analitico basado en desempeño</p>", unsafe_allow_html=True)
    
    # Módulo de Carga Superior Estilo Toolbar
    with st.expander("Módulo de Carga - Importar listado de tareas (CSV / Excel)", expanded=False):
        archivo_subido = st.file_uploader("Subir registros", type=["csv", "xlsx"], label_visibility="collapsed")
        if archivo_subido is not None:
            try:
                if archivo_subido.name.endswith('.csv'):
                    df_cargado = pd.read_csv(archivo_subido)
                else:
                    df_cargado = pd.read_excel(archivo_subido)
                registros = df_cargado.to_dict(orient="records")
                st.session_state.datos_procesados = escanear_ineficiencias(registros)
                st.success("Registros organizacionales actualizados y procesados.")
            except Exception as e:
                st.error(f"Error al procesar el archivo: {e}")

    res_analisis = st.session_state.datos_procesados
    df_ranking = pd.DataFrame(res_analisis["ranking_desempeno"])

    # ---------------------------------------------------------
    # INDICADORES SUPERIORES ESTILO HARVEST
    # ---------------------------------------------------------
    m_col1, m_col2, m_col3 = st.columns(3)
    with m_col1:
        st.markdown(f"""
            <div class="harvest-card">
                <div class="harvest-label">Fuga Financiera Acumulada</div>
                <div class="harvest-value" style="color: #cf222e;">${res_analisis['total_costo_ineficiencia']:,.2f} USD</div>
            </div>
        """, unsafe_allow_html=True)
    with m_col2:
        tareas_completadas = df_ranking["Tareas Completadas"].sum() if not df_ranking.empty else 0
        st.markdown(f"""
            <div class="harvest-card stable">
                <div class="harvest-label">Volumen de Cierre de Carga</div>
                <div class="harvest-value" style="color: #1a7f37;">{tareas_completadas} Objetivos Logrados</div>
            </div>
        """, unsafe_allow_html=True)
    with m_col3:
        st.markdown(f"""
            <div class="harvest-card" style="border-top: 4px solid #0969da;">
                <div class="harvest-label">Cuellos de Botella Activos (Asana)</div>
                <div class="harvest-value">{len(res_analisis['tareas_estancadas'])} Bloqueos Críticos</div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ---------------------------------------------------------
    # FILTROS DE PESTAÑA ESTILO ASANA
    # ---------------------------------------------------------
    st.markdown("<h4>Mesa de Trabajo de la Organización</h4>", unsafe_allow_html=True)
    
    f_col1, f_col2, f_col3, _ = st.columns([1, 1, 1, 5])
    with f_col1:
        if st.button("Ver Todos", key="tab_todos"): st.session_state.vista_actual = "Todos"
    with f_col2:
        if st.button("Requiere Soporte", key="tab_soporte"): st.session_state.vista_actual = "Soporte"
    with f_col3:
        if st.button("Alto Impacto", key="tab_alto"): st.session_state.vista_actual = "Alto"

    # Filtrado dinámico basado en las categorías exactas de tu detector.py
    if st.session_state.vista_actual == "Soporte" and not df_ranking.empty:
        df_filtrado = df_ranking[df_ranking["Clasificación"] == "Requiere Soporte"]
    elif st.session_state.vista_actual == "Alto" and not df_ranking.empty:
        df_filtrado = df_ranking[df_ranking["Clasificación"] == "Alto Impacto"]
    else:
        df_filtrado = df_ranking

    st.markdown("<hr style='margin: 12px 0px; border-color: #d0d7de;'>", unsafe_allow_html=True)

    # ENCABEZADOS DE LA MESA DE TRABAJO
    if not df_filtrado.empty:
        h_col1, h_col2, h_col3, h_col4, h_col5 = st.columns([2.5, 2, 1.5, 1.5, 1.5])
        h_col1.markdown("<span style='font-size:12px; font-weight:700; color:#57606a;'>COLABORADOR</span>", unsafe_allow_html=True)
        h_col2.markdown("<span style='font-size:12px; font-weight:700; color:#57606a;'>ESTADO DE DESEMPEÑO</span>", unsafe_allow_html=True)
        h_col3.markdown("<span style='font-size:12px; font-weight:700; color:#57606a;'>TAREAS (ACTIVAS/ESTANCADAS)</span>", unsafe_allow_html=True)
        h_col4.markdown("<span style='font-size:12px; font-weight:700; color:#57606a;'>VALOR DE IMPACTO</span>", unsafe_allow_html=True)
        h_col5.markdown("<span style='font-size:12px; font-weight:700; color:#57606a;'>ACCIÓN</span>", unsafe_allow_html=True)
        st.markdown("<div style='margin-bottom: 8px;'></div>", unsafe_allow_html=True)

        # RENDERIZADO DE LAS FILAS DE TRABAJO
        for idx, fila in df_filtrado.iterrows():
            # Mapeo de estilos según la clasificación limpia de tu detector
            if fila["Clasificación"] == "Alto Impacto":
                badge_html = f'<span class="badge-stable">Alto Impacto</span>'
            elif fila["Clasificación"] == "Impacto Estable":
                badge_html = f'<span class="badge-stable" style="background-color:#ddf4ff; color:#0969da; border-color:rgba(9,105,218,0.15);">Impacto Estable</span>'
            else:
                badge_html = f'<span class="badge-alert">Requiere Soporte</span>'

            # Identificación cruzada con la lista de sobrecargados de tu detector
            es_sobrecargado = any(s["empleado"] == fila["Empleado"] for s in res_analisis["empleados_sobrecargados"])
            sobrecarga_aviso = "<br><span style='color:#cf222e; font-size:11px; font-weight:600;'>Alerta: Riesgo Operativo</span>" if es_sobrecargado else ""

            r_col1, r_col2, r_col3, r_col4, r_col5 = st.columns([2.5, 2, 1.5, 1.5, 1.5])
            
            with r_col1:
                st.markdown(f"**{fila['Empleado']}**{sobrecarga_aviso}", unsafe_allow_html=True)
            
            with r_col2:
                st.markdown(f"<div style='padding-top:6px;'>{badge_html}</div>", unsafe_allow_html=True)
                
            with r_col3:
                st.markdown(f"<div style='padding-top:6px; font-size:13.5px;'>{fila['Tareas Activas']} activas / {fila['Tareas Estancadas']} fijas</div>", unsafe_allow_html=True)
                
            with r_col4:
                color_impacto = "#1a7f37" if fila["Valor de Impacto"] >= 30 else ("#0969da" if fila["Valor de Impacto"] >= 0 else "#cf222e")
                st.markdown(f"<div style='padding-top:4px; font-size:16px; font-weight:700; color:{color_impacto};'>{fila['Valor de Impacto']} pts</div>", unsafe_allow_html=True)
                
            with r_col5:
                if st.button("Auditar Desempeño", key=f"act_{idx}"):
                    st.session_state.empleado_seleccionado = fila['Empleado']
                    st.session_state.datos_empleado = fila.to_dict()
                    st.session_state.pantalla = "detalle"
                    st.session_state.informes_ia = {}
                    st.rerun()
                    
            st.markdown("<hr style='margin: 10px 0px; border-color: #e1e4e6;'>", unsafe_allow_html=True)
    else:
        st.info("No existen colaboradores bajo el filtro seleccionado actualmente.")

# PANTALLA DE DETALLE: DESGLOSE ANALÍTICO E IA INDIVIDUAL
elif st.session_state.pantalla == "detalle" and st.session_state.empleado_seleccionado:
    nombre = st.session_state.empleado_seleccionado
    emp = st.session_state.datos_empleado
    
    st.title(f"Auditoría Operacional Avanzada")
    st.markdown(f"Análisis estratégico de variables de negocio asignadas al colaborador: **{nombre}**.")
    
    if st.button("← Volver al Tablero Principal"):
        st.session_state.pantalla = "general"
        st.session_state.empleado_seleccionado = None
        st.session_state.informes_ia = {}
        st.rerun()
        
    st.markdown("<hr style='border-color: #cbd5e1;'>", unsafe_allow_html=True)
    
    # Construcción dinámica de dimensiones original basada en tu motor
    dimensiones = [
        {"nombre": "Eficiencia", "value": f"{emp['Valor de Impacto']} Puntos Ponderados", "detalles": f"Registra {emp['Tareas Estancadas']} asignaciones fijas en panel."},
        {"nombre": "Métricas Comerciales", "value": f"${emp['Costo Ineficiencia (USD)']:,.2f} USD", "detalles": "Pérdida de capital flotante calculada por demoras en entregas."},
        {"nombre": "Productividad", "value": f"{emp['Tareas Completadas']} Cerradas", "detalles": f"Flujo activo actual de {emp['Tareas Activas']} asignaciones en panel."},
        {"nombre": "Cumplimiento", "value": emp['Clasificación'], "detalles": f"Nivel calificado por el algoritmo interno como de {emp['Clasificación']}."}
    ]
    
    ui_filas = [st.columns(2), st.columns(2)]
    idx_dim = 0
    
    for fila_ui in ui_filas:
        for col in fila_ui:
            dim = dimensiones[idx_dim]
            key_ia = f"ia_{dim['nombre']}"
            
            with col:
                st.markdown(f"""
                <div class="harvest-card stable" style="border-top: 4px solid #0969da;">
                    <div class="harvest-label">{dim['nombre']}</div>
                    <div class="harvest-value">{dim['value']}</div>
                    <div style="margin-top:6px; font-size:13px; color:#57606a;">{dim['detalles']}</div>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button(f"Ejecutar Auditoría de {dim['nombre']}", key=f"btn_ia_{idx_dim}"):
                    with st.spinner("Analizando con el COO Virtual..."):
                        res_ia = analizar_metrica_con_ia(nombre, dim['nombre'], dim['value'], dim['detalles'])
                        st.session_state.informes_ia[key_ia] = res_ia
                        
                if key_ia in st.session_state.informes_ia:
                    res = st.session_state.informes_ia[key_ia]
                    if "error" in res:
                        st.error(res["error"])
                    else:
                        st.markdown(f"""
                        <div class="box-ia">
                            <strong>Análisis Operativo:</strong><br>{res['cualidades']}<br><br>
                            <strong>Riesgos Detectados:</strong><br>{res['dificultades']}<br><br>
                            <strong>Acción Estratégica Recomendada:</strong><br>{res['consejo']}
                        </div>
                        """, unsafe_allow_html=True)
            idx_dim += 1