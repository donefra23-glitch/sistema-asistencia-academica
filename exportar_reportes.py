"""
Exportador de Reportes - Sistema de Gestión Académica
Genera archivos Excel con reportes de estudiantes, asistencia y notas
"""
import pandas as pd
from database import Database
from datetime import datetime
import os

def exportar_reporte_completo(curso=None, asignatura=None, carpeta_destino='.'):
    """
    Genera un archivo Excel con reporte completo de estudiantes, inasistencias y notas
    
    Args:
        curso: Filtrar por curso específico (ej: "Sexto", "Décimo", "Once")
        asignatura: Filtrar por asignatura específica
        carpeta_destino: Carpeta donde guardar el archivo
    
    Returns:
        nombre del archivo generado
    """
    db = Database()
    
    # Obtener estudiantes
    if curso:
        estudiantes = db.obtener_estudiantes_por_curso(curso)
    else:
        estudiantes = db.obtener_todos_estudiantes()
    
    # Crear lista para el reporte
    datos_reporte = []
    
    for est in estudiantes:
        # Obtener asistencias del estudiante
        asistencias = db.obtener_asistencia_estudiante(est.id, asignatura)
        
        # Contar tipos de inasistencia
        total_asistencias = len(asistencias)
        presentes = sum(1 for a in asistencias if a.estado == 'Presente')
        ausentes = sum(1 for a in asistencias if a.estado == 'Ausente')
        tardes = sum(1 for a in asistencias if a.estado == 'Tarde')
        evasiones = sum(1 for a in asistencias if a.estado == 'Evasión')
        
        # Calcular porcentaje de asistencia
        if total_asistencias > 0:
            porcentaje_asistencia = (presentes / total_asistencias) * 100
        else:
            porcentaje_asistencia = 0
        
        # Obtener notas del estudiante
        notas = db.obtener_notas_estudiante(est.id, asignatura)
        
        # Calcular promedio
        if notas:
            promedio = sum(n.valor for n in notas) / len(notas)
            nota_maxima = max(n.valor for n in notas)
            nota_minima = min(n.valor for n in notas)
            total_notas = len(notas)
        else:
            promedio = 0
            nota_maxima = 0
            nota_minima = 0
            total_notas = 0
        
        # Agregar fila al reporte
        datos_reporte.append({
            'Curso': est.curso,
            'Nombre': est.nombre,
            'Apellido': est.apellido,
            'Documento': est.documento or 'N/A',
            'Total Registros': total_asistencias,
            'Presentes': presentes,
            'Ausentes': ausentes,
            'Tardes': tardes,
            'Evasiones': evasiones,
            '% Asistencia': round(porcentaje_asistencia, 2),
            'Total Notas': total_notas,
            'Promedio': round(promedio, 2) if promedio > 0 else 'N/A',
            'Nota Máxima': nota_maxima if nota_maxima > 0 else 'N/A',
            'Nota Mínima': nota_minima if nota_minima > 0 else 'N/A'
        })
    
    # Crear DataFrame
    df = pd.DataFrame(datos_reporte)
    
    # Generar nombre de archivo
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filtro_curso = f"_{curso}" if curso else "_TodosLosCursos"
    filtro_asig = f"_{asignatura}" if asignatura else "_TodasAsignaturas"
    nombre_archivo = f"Reporte_Estudiantes{filtro_curso}{filtro_asig}_{timestamp}.xlsx"
    
    # Construir ruta completa
    ruta_completa = os.path.join(carpeta_destino, nombre_archivo)
    
    # Guardar a Excel
    df.to_excel(ruta_completa, index=False, sheet_name='Reporte')
    
    return nombre_archivo

def exportar_detalle_asistencia(curso=None, asignatura=None, carpeta_destino='.'):
    """
    Genera un archivo Excel con el detalle completo de asistencia por estudiante
    """
    db = Database()
    
    if curso:
        estudiantes = db.obtener_estudiantes_por_curso(curso)
    else:
        estudiantes = db.obtener_todos_estudiantes()
    
    datos_detalle = []
    
    for est in estudiantes:
        asistencias = db.obtener_asistencia_estudiante(est.id, asignatura)
        
        for asist in asistencias:
            datos_detalle.append({
                'Curso': est.curso,
                'Estudiante': est.nombre_completo(),
                'Documento': est.documento or 'N/A',
                'Fecha': asist.fecha.strftime('%Y-%m-%d'),
                'Estado': asist.estado,
                'Asignatura': asist.asignatura or 'N/A',
                'Observaciones': asist.observaciones or ''
            })
    
    df = pd.DataFrame(datos_detalle)
    if not df.empty:
        df = df.sort_values(['Curso', 'Estudiante', 'Fecha'])
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filtro_curso = f"_{curso}" if curso else "_TodosLosCursos"
    filtro_asig = f"_{asignatura}" if asignatura else "_TodasAsignaturas"
    nombre_archivo = f"Detalle_Asistencia{filtro_curso}{filtro_asig}_{timestamp}.xlsx"
    
    # Construir ruta completa
    ruta_completa = os.path.join(carpeta_destino, nombre_archivo)
    
    df.to_excel(ruta_completa, index=False, sheet_name='Asistencia')
    
    return nombre_archivo

def exportar_detalle_notas(curso=None, asignatura=None, carpeta_destino='.'):
    """
    Genera un archivo Excel con el detalle completo de notas por estudiante
    """
    db = Database()
    
    if curso:
        estudiantes = db.obtener_estudiantes_por_curso(curso)
    else:
        estudiantes = db.obtener_todos_estudiantes()
    
    datos_detalle = []
    
    for est in estudiantes:
        notas = db.obtener_notas_estudiante(est.id, asignatura)
        
        for nota in notas:
            datos_detalle.append({
                'Curso': est.curso,
                'Estudiante': est.nombre_completo(),
                'Documento': est.documento or 'N/A',
                'Fecha': nota.fecha.strftime('%Y-%m-%d'),
                'Asignatura': nota.asignatura or 'N/A',
                'Descripción': nota.descripcion,
                'Nota': nota.valor,
                'Periodo': nota.periodo or 'N/A'
            })
    
    df = pd.DataFrame(datos_detalle)
    if not df.empty:
        df = df.sort_values(['Curso', 'Estudiante', 'Fecha'])
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filtro_curso = f"_{curso}" if curso else "_TodosLosCursos"
    filtro_asig = f"_{asignatura}" if asignatura else "_TodasAsignaturas"
    nombre_archivo = f"Detalle_Notas{filtro_curso}{filtro_asig}_{timestamp}.xlsx"
    
    # Construir ruta completa
    ruta_completa = os.path.join(carpeta_destino, nombre_archivo)
    
    df.to_excel(ruta_completa, index=False, sheet_name='Notas')
    
    return nombre_archivo

def exportar_todo(curso=None, asignatura=None, carpeta_destino='.'):
    """
    Genera un archivo Excel con múltiples hojas: Resumen, Asistencia y Notas
    """
    db = Database()
    
    if curso:
        estudiantes = db.obtener_estudiantes_por_curso(curso)
    else:
        estudiantes = db.obtener_todos_estudiantes()
    
    # HOJA 1: Resumen
    datos_resumen = []
    for est in estudiantes:
        asistencias = db.obtener_asistencia_estudiante(est.id, asignatura)
        total_asistencias = len(asistencias)
        presentes = sum(1 for a in asistencias if a.estado == 'Presente')
        ausentes = sum(1 for a in asistencias if a.estado == 'Ausente')
        tardes = sum(1 for a in asistencias if a.estado == 'Tarde')
        evasiones = sum(1 for a in asistencias if a.estado == 'Evasión')
        porcentaje = (presentes / total_asistencias * 100) if total_asistencias > 0 else 0
        
        notas = db.obtener_notas_estudiante(est.id, asignatura)
        promedio = (sum(n.valor for n in notas) / len(notas)) if notas else 0
        
        datos_resumen.append({
            'Curso': est.curso,
            'Nombre': est.nombre,
            'Apellido': est.apellido,
            'Documento': est.documento or 'N/A',
            'Presentes': presentes,
            'Ausentes': ausentes,
            'Tardes': tardes,
            'Evasiones': evasiones,
            '% Asistencia': round(porcentaje, 2),
            'Total Notas': len(notas),
            'Promedio': round(promedio, 2) if promedio > 0 else 'N/A'
        })
    
    # HOJA 2: Detalle Asistencia
    datos_asistencia = []
    for est in estudiantes:
        asistencias = db.obtener_asistencia_estudiante(est.id, asignatura)
        for asist in asistencias:
            datos_asistencia.append({
                'Curso': est.curso,
                'Estudiante': est.nombre_completo(),
                'Fecha': asist.fecha.strftime('%Y-%m-%d'),
                'Estado': asist.estado,
                'Asignatura': asist.asignatura or 'N/A'
            })
    
    # HOJA 3: Detalle Notas
    datos_notas = []
    for est in estudiantes:
        notas = db.obtener_notas_estudiante(est.id, asignatura)
        for nota in notas:
            datos_notas.append({
                'Curso': est.curso,
                'Estudiante': est.nombre_completo(),
                'Fecha': nota.fecha.strftime('%Y-%m-%d'),
                'Asignatura': nota.asignatura or 'N/A',
                'Descripción': nota.descripcion,
                'Nota': nota.valor
            })
    
    # Crear DataFrames
    df_resumen = pd.DataFrame(datos_resumen)
    df_asistencia = pd.DataFrame(datos_asistencia)
    if not df_asistencia.empty:
        df_asistencia = df_asistencia.sort_values(['Curso', 'Estudiante', 'Fecha'])
    df_notas = pd.DataFrame(datos_notas)
    if not df_notas.empty:
        df_notas = df_notas.sort_values(['Curso', 'Estudiante', 'Fecha'])
    
    # Generar nombre de archivo
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filtro_curso = f"_{curso}" if curso else "_TodosLosCursos"
    filtro_asig = f"_{asignatura}" if asignatura else "_TodasAsignaturas"
    nombre_archivo = f"Reporte_Completo{filtro_curso}{filtro_asig}_{timestamp}.xlsx"
    
    # Construir ruta completa
    ruta_completa = os.path.join(carpeta_destino, nombre_archivo)
    
    # Guardar en Excel con múltiples hojas
    with pd.ExcelWriter(ruta_completa, engine='openpyxl') as writer:
        df_resumen.to_excel(writer, sheet_name='Resumen', index=False)
        df_asistencia.to_excel(writer, sheet_name='Detalle Asistencia', index=False)
        df_notas.to_excel(writer, sheet_name='Detalle Notas', index=False)
    
    return nombre_archivo

if __name__ == '__main__':
    print("=== Exportador de Reportes ===\n")
    print("Opciones:")
    print("1. Reporte completo (todas las hojas)")
    print("2. Solo resumen")
    print("3. Solo detalle de asistencia")
    print("4. Solo detalle de notas")
    
    opcion = input("\nSelecciona una opción (1-4): ")
    
    # Preguntar filtros
    print("\nFiltros (presiona Enter para omitir):")
    curso = input("Curso (Sexto/Décimo/Once): ").strip() or None
    asignatura = input("Asignatura (Matemáticas/Trigonometría/Cálculo/Estadística): ").strip() or None
    
    print("\nGenerando reporte...")
    
    try:
        if opcion == '1':
            archivo = exportar_todo(curso, asignatura)
        elif opcion == '2':
            archivo = exportar_reporte_completo(curso, asignatura)
        elif opcion == '3':
            archivo = exportar_detalle_asistencia(curso, asignatura)
        elif opcion == '4':
            archivo = exportar_detalle_notas(curso, asignatura)
        else:
            print("Opción no válida")
            exit(1)
        
        print(f"\n✅ Reporte generado: {archivo}")
    except Exception as e:
        print(f"\n❌ Error: {e}")
