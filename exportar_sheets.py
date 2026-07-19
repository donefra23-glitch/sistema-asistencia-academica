"""
Script para exportar datos a Excel y subirlos a Google Drive/OneDrive
Útil para acceso móvil rápido desde Google Sheets
"""
import pandas as pd
from database import Database
from datetime import datetime

def exportar_a_excel():
    """Exporta toda la información a archivos Excel"""
    db = Database()
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    
    print("📊 Exportando datos del sistema...")
    
    # 1. Exportar estudiantes
    estudiantes = db.obtener_todos_estudiantes()
    if len(estudiantes) > 0:
        df_est = pd.DataFrame([e.to_dict() for e in estudiantes])
        archivo_est = f'export_estudiantes_{timestamp}.xlsx'
        df_est.to_excel(archivo_est, index=False)
        print(f"✓ Estudiantes exportados: {archivo_est}")
    else:
        print("⚠ No hay estudiantes para exportar")
    
    # 2. Exportar asistencia con detalles
    conn = db.get_connection()
    query_asist = '''
        SELECT 
            e.nombre || ' ' || e.apellido as estudiante,
            e.curso,
            a.fecha,
            a.estado,
            a.observaciones
        FROM asistencia a
        JOIN estudiantes e ON a.estudiante_id = e.id
        ORDER BY a.fecha DESC, e.curso, e.apellido
    '''
    df_asist = pd.read_sql_query(query_asist, conn)
    
    if len(df_asist) > 0:
        archivo_asist = f'export_asistencia_{timestamp}.xlsx'
        df_asist.to_excel(archivo_asist, index=False)
        print(f"✓ Asistencia exportada: {archivo_asist}")
    else:
        print("⚠ No hay registros de asistencia para exportar")
    
    # 3. Exportar notas con detalles
    query_notas = '''
        SELECT 
            e.nombre || ' ' || e.apellido as estudiante,
            e.curso,
            n.fecha,
            n.valor,
            n.descripcion,
            n.periodo
        FROM notas n
        JOIN estudiantes e ON n.estudiante_id = e.id
        ORDER BY n.fecha DESC, e.curso, e.apellido
    '''
    df_notas = pd.read_sql_query(query_notas, conn)
    
    if len(df_notas) > 0:
        archivo_notas = f'export_notas_{timestamp}.xlsx'
        df_notas.to_excel(archivo_notas, index=False)
        print(f"✓ Notas exportadas: {archivo_notas}")
    else:
        print("⚠ No hay notas para exportar")
    
    # 4. Exportar resumen analítico
    from analytics import AnaliticasAcademicas
    analytics = AnaliticasAcademicas(db)
    
    # KPIs generales
    kpis = analytics.kpis_generales()
    df_kpis = pd.DataFrame([kpis])
    
    # Análisis por curso
    por_curso = analytics.analisis_por_curso()
    df_cursos = pd.DataFrame(por_curso) if len(por_curso) > 0 else pd.DataFrame()
    
    # Estudiantes en riesgo
    en_riesgo = analytics.estudiantes_en_riesgo()
    if len(en_riesgo) > 0:
        riesgo_data = []
        for item in en_riesgo:
            riesgo_data.append({
                'estudiante': item['estudiante']['nombre_completo'],
                'curso': item['estudiante']['curso'],
                'tasa_asistencia': item['asistencia']['tasa_asistencia'],
                'promedio': item['notas']['promedio'],
                'alertas': len(item['alertas'])
            })
        df_riesgo = pd.DataFrame(riesgo_data)
    else:
        df_riesgo = pd.DataFrame()
    
    # Guardar resumen en un archivo con múltiples hojas
    archivo_resumen = f'export_resumen_{timestamp}.xlsx'
    with pd.ExcelWriter(archivo_resumen, engine='openpyxl') as writer:
        df_kpis.to_excel(writer, sheet_name='KPIs Generales', index=False)
        if len(df_cursos) > 0:
            df_cursos.to_excel(writer, sheet_name='Por Curso', index=False)
        if len(df_riesgo) > 0:
            df_riesgo.to_excel(writer, sheet_name='En Riesgo', index=False)
    
    print(f"✓ Resumen analítico exportado: {archivo_resumen}")
    
    conn.close()
    
    print("\n" + "="*60)
    print("✅ Exportación completada")
    print("="*60)
    print("\n📱 PRÓXIMOS PASOS:")
    print("\n1. Sube estos archivos a Google Drive o OneDrive")
    print("2. Ábrelos con Google Sheets o Excel Online desde tu celular")
    print("3. Puedes ver y analizar los datos desde cualquier lugar")
    print("\n⚠️ NOTA: Los archivos exportados son una COPIA.")
    print("   Para actualizar, ejecuta este script nuevamente.")
    print("\n💡 TIP: Para acceso completo al sistema desde el celular,")
    print("   usa la guía DESPLIEGUE_NUBE.md para publicar en internet.")
    print("="*60)


if __name__ == '__main__':
    exportar_a_excel()
