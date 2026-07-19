"""
Aplicación Flask - Sistema de Gestión y Análisis Académico
DataAdvisor: Convierte datos educativos en información útil
"""
from flask import Flask, render_template, request, jsonify, redirect, url_for, send_file
from datetime import datetime, timedelta
import json
from database import Database
from analytics import AnaliticasAcademicas
from import_excel import importar_estudiantes_desde_excel
from exportar_reportes import exportar_todo, exportar_reporte_completo, exportar_detalle_asistencia, exportar_detalle_notas
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'tu-clave-secreta-aqui'

# Obtener la ruta base de la aplicación
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app.config['UPLOAD_FOLDER'] = os.path.join(BASE_DIR, 'uploads')
app.config['REPORTES_FOLDER'] = os.path.join(BASE_DIR, 'reportes')

# Asegurar que existen las carpetas necesarias
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['REPORTES_FOLDER'], exist_ok=True)

# Inicializar base de datos
db = Database()
analytics = AnaliticasAcademicas(db)

# ===== RUTAS PRINCIPALES =====

@app.route('/')
def index():
    """Dashboard principal con KPIs y visualizaciones"""
    kpis = analytics.kpis_generales()
    cursos = db.obtener_cursos_unicos()
    en_riesgo = analytics.estudiantes_en_riesgo()
    
    return render_template('index.html', 
                         kpis=kpis, 
                         cursos=cursos,
                         estudiantes_riesgo=len(en_riesgo))

# ===== ESTUDIANTES =====

@app.route('/estudiantes')
def estudiantes():
    """Lista de estudiantes con filtros"""
    curso_filtro = request.args.get('curso', None)
    
    if curso_filtro:
        estudiantes_list = db.obtener_estudiantes_por_curso(curso_filtro)
    else:
        estudiantes_list = db.obtener_todos_estudiantes()
    
    cursos = db.obtener_cursos_unicos()
    
    return render_template('estudiantes.html', 
                         estudiantes=estudiantes_list, 
                         cursos=cursos,
                         curso_actual=curso_filtro)

@app.route('/estudiante/<int:id>')
def estudiante_detalle(id):
    """Vista detallada de un estudiante con análisis completo"""
    analisis = analytics.analisis_estudiante(id)
    
    if not analisis:
        return "Estudiante no encontrado", 404
    
    # Obtener historial de asistencia y notas
    asistencias = db.obtener_asistencia_estudiante(id)
    notas = db.obtener_notas_estudiante(id)
    
    return render_template('estudiante_detalle.html', 
                         analisis=analisis,
                         asistencias=asistencias,
                         notas=notas)

@app.route('/estudiante/crear', methods=['POST'])
def estudiante_crear():
    """Crear nuevo estudiante"""
    data = request.get_json()
    
    estudiante_id = db.crear_estudiante(
        data['nombre'],
        data['apellido'],
        data['curso'],
        data.get('documento')
    )
    
    return jsonify({'exito': True, 'id': estudiante_id})

@app.route('/estudiante/<int:id>/actualizar', methods=['POST'])
def estudiante_actualizar(id):
    """Actualizar datos de estudiante"""
    data = request.get_json()
    
    db.actualizar_estudiante(
        id,
        data['nombre'],
        data['apellido'],
        data['curso'],
        data.get('documento')
    )
    
    return jsonify({'exito': True})

@app.route('/estudiante/<int:id>/eliminar', methods=['POST'])
def estudiante_eliminar(id):
    """Eliminar estudiante"""
    db.eliminar_estudiante(id)
    return jsonify({'exito': True})

# ===== ASISTENCIA =====

@app.route('/asistencia')
def asistencia():
    """Página de registro de asistencia"""
    fecha = request.args.get('fecha', datetime.now().strftime('%Y-%m-%d'))
    curso = request.args.get('curso', None)
    
    if curso:
        estudiantes_list = db.obtener_estudiantes_por_curso(curso)
    else:
        estudiantes_list = db.obtener_todos_estudiantes()
    
    # Obtener asistencia existente para la fecha
    asistencia_fecha = db.obtener_asistencia_por_fecha(fecha)
    asistencia_dict = {a.estudiante_id: a.estado for a in asistencia_fecha}
    
    cursos = db.obtener_cursos_unicos()
    asignaturas = db.obtener_asignaturas_asistencia()
    
    return render_template('asistencia.html',
                         estudiantes=estudiantes_list,
                         cursos=cursos,
                         fecha=fecha,
                         curso_actual=curso,
                         asistencia_actual=asistencia_dict,
                         asignaturas=asignaturas)

@app.route('/asistencia/registrar', methods=['POST'])
def asistencia_registrar():
    """Registrar o actualizar asistencia"""
    data = request.get_json()
    
    asistencia_id = db.registrar_asistencia(
        data['estudiante_id'],
        data['fecha'],
        data['estado'],
        data.get('observaciones')
    )
    
    return jsonify({'exito': True, 'id': asistencia_id})

@app.route('/asistencia/masiva', methods=['POST'])
def asistencia_masiva():
    """Registrar asistencia para múltiples estudiantes"""
    data = request.get_json()
    fecha = data['fecha']
    asignatura = data.get('asignatura')
    registros = data['registros']  # Lista de {estudiante_id, estado}
    
    resultados = []
    for registro in registros:
        try:
            asistencia_id = db.registrar_asistencia(
                registro['estudiante_id'],
                fecha,
                registro['estado'],
                asignatura,
                registro.get('observaciones')
            )
            resultados.append({'estudiante_id': registro['estudiante_id'], 'exito': True})
        except Exception as e:
            resultados.append({'estudiante_id': registro['estudiante_id'], 'exito': False, 'error': str(e)})
    
    return jsonify({'exito': True, 'resultados': resultados})

# ===== NOTAS =====

@app.route('/notas')
def notas():
    """Página de registro de notas"""
    curso = request.args.get('curso', None)
    
    if curso:
        estudiantes_list = db.obtener_estudiantes_por_curso(curso)
    else:
        estudiantes_list = db.obtener_todos_estudiantes()
    
    cursos = db.obtener_cursos_unicos()
    asignaturas = db.obtener_asignaturas_notas()
    
    return render_template('notas.html',
                         estudiantes=estudiantes_list,
                         cursos=cursos,
                         curso_actual=curso,
                         asignaturas=asignaturas)

@app.route('/notas/registrar', methods=['POST'])
def notas_registrar():
    """Registrar nueva nota"""
    data = request.get_json()
    
    nota_id = db.registrar_nota(
        data['estudiante_id'],
        data['fecha'],
        data['valor'],
        data['descripcion'],
        data.get('asignatura'),
        data.get('periodo')
    )
    
    return jsonify({'exito': True, 'id': nota_id})

@app.route('/notas/<int:id>/actualizar', methods=['POST'])
def notas_actualizar(id):
    """Actualizar nota existente"""
    data = request.get_json()
    
    db.actualizar_nota(
        id,
        data['valor'],
        data['descripcion'],
        data.get('asignatura'),
        data.get('periodo')
    )
    
    return jsonify({'exito': True})

@app.route('/notas/<int:id>/eliminar', methods=['POST'])
def notas_eliminar(id):
    """Eliminar nota"""
    db.eliminar_nota(id)
    return jsonify({'exito': True})

# ===== ANÁLISIS Y REPORTES =====

@app.route('/analytics/dashboard')
def analytics_dashboard():
    """Dashboard analítico con visualizaciones"""
    reporte = analytics.reporte_ejecutivo()
    return render_template('analytics_dashboard.html', reporte=reporte)

@app.route('/analytics/cursos')
def analytics_cursos():
    """Análisis comparativo por curso"""
    analisis = analytics.analisis_por_curso()
    return render_template('analytics_cursos.html', analisis=analisis)

@app.route('/analytics/riesgo')
def analytics_riesgo():
    """Estudiantes en riesgo que requieren atención"""
    en_riesgo = analytics.estudiantes_en_riesgo()
    return render_template('analytics_riesgo.html', estudiantes=en_riesgo)

# ===== API JSON =====

@app.route('/api/kpis')
def api_kpis():
    """API: KPIs generales"""
    return jsonify(analytics.kpis_generales())

@app.route('/api/tendencias')
def api_tendencias():
    """API: Tendencias de asistencia"""
    dias = request.args.get('dias', 30, type=int)
    return jsonify(analytics.tendencias_asistencia(dias))

@app.route('/api/estudiante/<int:id>/analisis')
def api_estudiante_analisis(id):
    """API: Análisis completo de estudiante"""
    analisis = analytics.analisis_estudiante(id)
    return jsonify(analisis) if analisis else ('No encontrado', 404)

@app.route('/api/reporte-ejecutivo')
def api_reporte_ejecutivo():
    """API: Reporte ejecutivo completo"""
    return jsonify(analytics.reporte_ejecutivo())

# ===== IMPORTACIÓN =====

@app.route('/importar')
def importar():
    """Página de importación desde Excel"""
    return render_template('importar.html')

@app.route('/importar/excel', methods=['POST'])
def importar_excel():
    """Procesar archivo Excel"""
    if 'archivo' not in request.files:
        return jsonify({'exito': False, 'error': 'No se envió ningún archivo'})
    
    archivo = request.files['archivo']
    
    if archivo.filename == '':
        return jsonify({'exito': False, 'error': 'Archivo sin nombre'})
    
    if archivo and (archivo.filename.endswith('.xlsx') or archivo.filename.endswith('.xls')):
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], archivo.filename)
        archivo.save(filepath)
        
        resultado = importar_estudiantes_desde_excel(filepath)
        
        # Limpiar archivo temporal
        os.remove(filepath)
        
        return jsonify(resultado)
    
    return jsonify({'exito': False, 'error': 'Formato de archivo no válido'})

# ===== HISTORIAL Y CORRECCIONES =====

@app.route('/historial')
def historial():
    """Página de historial con edición y eliminación"""
    # Obtener todas las notas con información del estudiante
    notas_list = []
    for nota in db.obtener_todas_notas():
        estudiante = db.obtener_estudiante(nota.estudiante_id)
        nota.estudiante = estudiante
        notas_list.append(nota)
    
    # Obtener asistencia reciente con información del estudiante
    asistencias_list = []
    fecha_inicio = (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d')
    fecha_fin = datetime.now().strftime('%Y-%m-%d')
    for asist in db.obtener_asistencia_rango(fecha_inicio, fecha_fin):
        estudiante = db.obtener_estudiante(asist.estudiante_id)
        asist.estudiante = estudiante
        asistencias_list.append(asist)
    
    cursos = db.obtener_cursos_unicos()
    
    return render_template('historial.html', 
                         notas=notas_list,
                         asistencias=asistencias_list,
                         cursos=cursos)

# ===== EXPORTAR REPORTES =====

@app.route('/exportar')
def exportar():
    """Página de exportación de reportes"""
    cursos = db.obtener_cursos_unicos()
    asignaturas = ['Matemáticas', 'Trigonometría', 'Cálculo', 'Estadística']
    return render_template('exportar.html', cursos=cursos, asignaturas=asignaturas)

@app.route('/exportar/reporte', methods=['POST'])
def exportar_reporte():
    """Generar y descargar reporte en Excel"""
    data = request.get_json()
    tipo = data.get('tipo', 'completo')
    curso = data.get('curso') if data.get('curso') else None
    asignatura = data.get('asignatura') if data.get('asignatura') else None
    
    try:
        # Generar el archivo en la carpeta de reportes
        carpeta_reportes = app.config['REPORTES_FOLDER']
        
        if tipo == 'completo':
            archivo = exportar_todo(curso, asignatura, carpeta_reportes)
        elif tipo == 'resumen':
            archivo = exportar_reporte_completo(curso, asignatura, carpeta_reportes)
        elif tipo == 'asistencia':
            archivo = exportar_detalle_asistencia(curso, asignatura, carpeta_reportes)
        elif tipo == 'notas':
            archivo = exportar_detalle_notas(curso, asignatura, carpeta_reportes)
        else:
            return jsonify({'exito': False, 'error': 'Tipo de reporte no válido'})
        
        # Construir ruta completa y verificar que existe
        ruta_archivo = os.path.join(carpeta_reportes, archivo)
        
        # DIAGNÓSTICO
        print("=" * 80)
        print("ARCHIVO:", ruta_archivo)
        print("EXISTE:", os.path.exists(ruta_archivo))
        if os.path.exists(ruta_archivo):
            print("TAMAÑO:", os.path.getsize(ruta_archivo))
        print("=" * 80)
        
        if not os.path.exists(ruta_archivo):
            return jsonify({'exito': False, 'error': f'Archivo no encontrado: {archivo}'})
        
        # Enviar el archivo directamente
        return send_file(ruta_archivo, as_attachment=True, download_name=archivo, mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    except Exception as e:
        return jsonify({'exito': False, 'error': str(e)})

@app.route('/descargar/<nombre_archivo>')
def descargar_archivo(nombre_archivo):
    """Descargar archivo generado"""
    try:
        # Construir la ruta completa del archivo
        ruta_archivo = os.path.join(app.config['REPORTES_FOLDER'], nombre_archivo)
        
        # Verificar que el archivo existe
        if not os.path.exists(ruta_archivo):
            return f"Error: Archivo no encontrado", 404
        
        # Enviar el archivo
        return send_file(ruta_archivo, as_attachment=True, download_name=nombre_archivo)
    except Exception as e:
        return f"Error al descargar: {e}", 404

# ===== EJECUTAR APLICACIÓN =====

if __name__ == '__main__':
    print("=" * 60)
    print("Sistema de Gestión y Análisis Académico - DataAdvisor")
    print("=" * 60)
    print("\nServidor iniciado. Accede desde:")
    print("  - PC: http://localhost:5000")
    print("  - Celular (misma red WiFi): http://<IP-de-tu-PC>:5000")
    print("\nPresiona Ctrl+C para detener el servidor")
    print("=" * 60)
    
    # host='0.0.0.0' permite acceso desde otros dispositivos en la red
    app.run(host='0.0.0.0', port=5000, debug=True)
