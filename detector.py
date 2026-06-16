# detector.py

def escanear_ineficiencias(lista_registros):
    """
    Analiza en profundidad los registros para calificar el impacto operativo,
    el desperdicio financiero individual y alertas de bloqueo del talento.
    """
    COSTO_DIA_PERDIDO = 50.0  # USD por día estancado
    
    tareas_estancadas = []
    conteo_carga_empleados = {}
    empleados_sobrecargados = []
    metricas_empleados = {}
    total_costo_ineficiencia = 0.0

    for registro in lista_registros:
        id_tarea = registro.get("id_tarea", "N/A")
        titulo = registro.get("titulo", "Sin título")
        estado = registro.get("estado", "Desconocido").strip().lower()
        responsable = registro.get("responsable", "Sin asignar").strip()
        
        try:
            dias_sin_cambios = int(registro.get("dias_sin_cambios", 0))
        except (ValueError, TypeError):
            dias_sin_cambios = 0

        if responsable == "Sin asignar" or not responsable:
            continue

        if responsable not in metricas_empleados:
            metricas_empleados[responsable] = {
                "completadas": 0,
                "activas": 0,
                "estancadas": 0,
                "dias_totales_estancamiento": 0,
                "costo_perdido_acumulado": 0.0
            }

        # Detección de Cuellos de Botella
        if estado in ["en proceso", "en curso"] and dias_sin_cambios >= 5:
            costo_tarea = dias_sin_cambios * COSTO_DIA_PERDIDO
            tareas_estancadas.append({
                "id": id_tarea,
                "titulo": titulo,
                "responsable": responsable,
                "dias": dias_sin_cambios,
                "costo_estimado": costo_tarea
            })
            metricas_empleados[responsable]["estancadas"] += 1
            metricas_empleados[responsable]["dias_totales_estancamiento"] += dias_sin_cambios
            metricas_empleados[responsable]["costo_perdido_acumulado"] += costo_tarea
            total_costo_ineficiencia += costo_tarea

        # Conteo de Carga Activa
        if estado in ["en proceso", "pendiente", "abierto", "en curso"]:
            conteo_carga_empleados[responsable] = conteo_carga_empleados.get(responsable, 0) + 1
            metricas_empleados[responsable]["activas"] += 1

        # Conteo de Completadas
        if estado in ["completado", "resuelto", "finalizado", "hecho", "completada"]:
            metricas_empleados[responsable]["completadas"] += 1

    # Clasificación de alertas de sobrecarga / burnout
    for empleado, cantidad_tareas in conteo_carga_empleados.items():
        if cantidad_tareas >= 4:
            empleados_sobrecargados.append({
                "empleado": empleado,
                "tareas_activas": cantidad_tareas,
                "motivo": "Exceso de tareas simultáneas en proceso (Riesgo de Burnout)."
            })
        elif metricas_empleados[empleado]["dias_totales_estancamiento"] > 12:
            empleados_sobrecargados.append({
                "empleado": empleado,
                "tareas_activas": cantidad_tareas,
                "motivo": "Procrastinación o Bloqueo Crítico con tareas pesadas."
            })

    # Creación del ranking ejecutivo estilizado sin emojis
    ranking_desempeno = []
    for empleado, datos in metricas_empleados.items():
        puntos_base = (datos["completadas"] * 10) - (datos["dias_totales_estancamiento"] * 1.5)
        puntos_finales = round(max(-100, min(100, puntos_base)), 1)
        
        if puntos_finales >= 30:
            nivel = "Alto Impacto"
        elif puntos_finales >= 0:
            nivel = "Impacto Estable"
        else:
            nivel = "Requiere Soporte"

        ranking_desempeno.append({
            "Empleado": empleado,
            "Tareas Completadas": datos["completadas"],
            "Tareas Activas": datos["activas"],
            "Tareas Estancadas": datos["estancadas"],
            "Días Estancados": datos["dias_totales_estancamiento"],
            "Costo Ineficiencia (USD)": datos["costo_perdido_acumulado"],
            "Valor de Impacto": puntos_finales,
            "Clasificación": nivel
        })

    return {
        "ranking_desempeno": sorted(ranking_desempeno, key=lambda x: x["Valor de Impacto"], reverse=True),
        "tareas_estancadas": tareas_estancadas,
        "empleados_sobrecargados": empleados_sobrecargados,
        "total_costo_ineficiencia": total_costo_ineficiencia
    }