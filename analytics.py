"""
Módulo de análisis de datos académicos - DataAdvisor
Analiza patrones, genera KPIs y produce recomendaciones basadas en evidencia
"""
import pandas as pd
from datetime import datetime, timedelta
from database import Database

class AnaliticasAcademicas:
    def __init__(self, db):
        self.db = db
    
    def obtener_dataframe_estudiantes(self):
        """Convierte estudiantes a DataFrame para análisis"""
        estudiantes = self.db.obtener_todos_estudiantes()
        data = [est.to_dict() for est in estudiantes]
        return pd.DataFrame(data)
    
    def obtener_dataframe_asistencia(self):
        """Convierte registros de asistencia a DataFrame"""
        conn = self.db.get_connection()
        query = '''
            SELECT a.*, e.nombre, e.apellido, e.curso
            FROM asistencia a
            JOIN estudiantes e ON a.estudiante_id = e.id
        '''
        df = pd.read_sql_query(query, conn)
        conn.close()
        df['fecha'] = pd.to_datetime(df['fecha'])
        return df
    
    def obtener_dataframe_notas(self):
        """Convierte notas a DataFrame"""
        conn = self.db.get_connection()
        query = '''
            SELECT n.*, e.nombre, e.apellido, e.curso
            FROM notas n
            JOIN estudiantes e ON n.estudiante_id = e.id
        '''
        df = pd.read_sql_query(query, conn)
        conn.close()
        df['fecha'] = pd.to_datetime(df['fecha'])
        return df
    
    # === KPIs GENERALES ===
    
    def kpis_generales(self):
        """Calcula indicadores clave del sistema"""
        estudiantes = self.db.obtener_todos_estudiantes()
        total_estudiantes = len(estudiantes)
        
        df_asistencia = self.obtener_dataframe_asistencia()
        df_notas = self.obtener_dataframe_notas()
        
        kpis = {
            'total_estudiantes': total_estudiantes,
            'total_registros_asistencia': len(df_asistencia),
            'total_notas': len(df_notas)
        }
        
        if len(df_asistencia) > 0:
            presentes = len(df_asistencia[df_asistencia['estado'] == 'Presente'])
            kpis['tasa_asistencia'] = round((presentes / len(df_asistencia)) * 100, 2)
            kpis['total_ausencias'] = len(df_asistencia[df_asistencia['estado'] == 'Ausente'])
            kpis['total_evasiones'] = len(df_asistencia[df_asistencia['estado'] == 'Evasión'])
            kpis['total_tardes'] = len(df_asistencia[df_asistencia['estado'] == 'Tarde'])
        else:
            kpis['tasa_asistencia'] = 0
            kpis['total_ausencias'] = 0
            kpis['total_evasiones'] = 0
            kpis['total_tardes'] = 0
        
        if len(df_notas) > 0:
            kpis['promedio_general_notas'] = round(df_notas['valor'].mean(), 2)
        else:
            kpis['promedio_general_notas'] = 0
        
        return kpis
    
    # === ANÁLISIS POR ESTUDIANTE ===
    
    def analisis_estudiante(self, estudiante_id):
        """Genera análisis completo de un estudiante individual"""
        estudiante = self.db.obtener_estudiante(estudiante_id)
        if not estudiante:
            return None
        
        asistencias = self.db.obtener_asistencia_estudiante(estudiante_id)
        notas = self.db.obtener_notas_estudiante(estudiante_id)
        
        analisis = {
            'estudiante': estudiante.to_dict(),
            'asistencia': self._analizar_asistencia_individual(asistencias),
            'notas': self._analizar_notas_individual(notas),
            'alertas': []
        }
        
        # Generar alertas basadas en datos
        analisis['alertas'] = self._generar_alertas_estudiante(analisis)
        
        return analisis
    
    def _analizar_asistencia_individual(self, asistencias):
        """Analiza asistencia de un estudiante"""
        total = len(asistencias)
        if total == 0:
            return {'total_registros': 0, 'tasa_asistencia': 0}
        
        estados = {'Presente': 0, 'Ausente': 0, 'Tarde': 0, 'Evasión': 0}
        for asist in asistencias:
            estados[asist.estado] += 1
        
        return {
            'total_registros': total,
            'presentes': estados['Presente'],
            'ausentes': estados['Ausente'],
            'tardes': estados['Tarde'],
            'evasiones': estados['Evasión'],
            'tasa_asistencia': round((estados['Presente'] / total) * 100, 2),
            'tasa_evasion': round((estados['Evasión'] / total) * 100, 2),
            'tasa_ausencia': round((estados['Ausente'] / total) * 100, 2)
        }
    
    def _analizar_notas_individual(self, notas):
        """Analiza notas de un estudiante"""
        if len(notas) == 0:
            return {'total_notas': 0, 'promedio': 0}
        
        valores = [nota.valor for nota in notas]
        return {
            'total_notas': len(notas),
            'promedio': round(sum(valores) / len(valores), 2),
            'nota_maxima': max(valores),
            'nota_minima': min(valores),
            'ultima_nota': notas[0].valor if len(notas) > 0 else 0
        }
    
    def _generar_alertas_estudiante(self, analisis):
        """Genera alertas automáticas basadas en patrones detectados"""
        alertas = []
        
        asist = analisis['asistencia']
        notas = analisis['notas']
        
        # Alerta por inasistencia alta
        if asist['total_registros'] > 5 and asist['tasa_asistencia'] < 70:
            alertas.append({
                'tipo': 'critico',
                'categoria': 'asistencia',
                'mensaje': f"Tasa de asistencia crítica: {asist['tasa_asistencia']}%"
            })
        elif asist['total_registros'] > 5 and asist['tasa_asistencia'] < 85:
            alertas.append({
                'tipo': 'advertencia',
                'categoria': 'asistencia',
                'mensaje': f"Tasa de asistencia baja: {asist['tasa_asistencia']}%"
            })
        
        # Alerta por evasión alta
        if asist['total_registros'] > 5 and asist['tasa_evasion'] > 15:
            alertas.append({
                'tipo': 'advertencia',
                'categoria': 'evasion',
                'mensaje': f"Alta tasa de evasión: {asist['tasa_evasion']}%"
            })
        
        # Alerta por rendimiento bajo
        if notas['total_notas'] > 2:
            if notas['promedio'] < 3.0:
                alertas.append({
                    'tipo': 'critico',
                    'categoria': 'academico',
                    'mensaje': f"Promedio académico bajo: {notas['promedio']}"
                })
            elif notas['promedio'] < 3.5:
                alertas.append({
                    'tipo': 'advertencia',
                    'categoria': 'academico',
                    'mensaje': f"Promedio académico en riesgo: {notas['promedio']}"
                })
        
        return alertas
    
    # === ANÁLISIS POR CURSO ===
    
    def analisis_por_curso(self):
        """Genera análisis comparativo por curso"""
        df_estudiantes = self.obtener_dataframe_estudiantes()
        df_asistencia = self.obtener_dataframe_asistencia()
        df_notas = self.obtener_dataframe_notas()
        
        cursos = df_estudiantes['curso'].unique()
        resultados = []
        
        for curso in cursos:
            estudiantes_curso = df_estudiantes[df_estudiantes['curso'] == curso]
            asistencia_curso = df_asistencia[df_asistencia['curso'] == curso]
            notas_curso = df_notas[df_notas['curso'] == curso]
            
            analisis_curso = {
                'curso': curso,
                'total_estudiantes': len(estudiantes_curso),
                'registros_asistencia': len(asistencia_curso),
                'registros_notas': len(notas_curso)
            }
            
            if len(asistencia_curso) > 0:
                presentes = len(asistencia_curso[asistencia_curso['estado'] == 'Presente'])
                analisis_curso['tasa_asistencia'] = round((presentes / len(asistencia_curso)) * 100, 2)
                analisis_curso['total_evasiones'] = len(asistencia_curso[asistencia_curso['estado'] == 'Evasión'])
            else:
                analisis_curso['tasa_asistencia'] = 0
                analisis_curso['total_evasiones'] = 0
            
            if len(notas_curso) > 0:
                analisis_curso['promedio_notas'] = round(notas_curso['valor'].mean(), 2)
            else:
                analisis_curso['promedio_notas'] = 0
            
            resultados.append(analisis_curso)
        
        return resultados
    
    # === TENDENCIAS TEMPORALES ===
    
    def tendencias_asistencia(self, dias=30):
        """Analiza tendencias de asistencia en los últimos N días"""
        df = self.obtener_dataframe_asistencia()
        if len(df) == 0:
            return []
        
        fecha_limite = datetime.now() - timedelta(days=dias)
        df_reciente = df[df['fecha'] >= fecha_limite]
        
        tendencias = df_reciente.groupby('fecha').agg({
            'estado': lambda x: (x == 'Presente').sum() / len(x) * 100
        }).reset_index()
        
        tendencias.columns = ['fecha', 'tasa_asistencia']
        tendencias['fecha'] = tendencias['fecha'].dt.strftime('%Y-%m-%d')
        
        return tendencias.to_dict('records')
    
    # === ESTUDIANTES EN RIESGO ===
    
    def estudiantes_en_riesgo(self):
        """Identifica estudiantes que requieren atención inmediata"""
        estudiantes = self.db.obtener_todos_estudiantes()
        en_riesgo = []
        
        for est in estudiantes:
            analisis = self.analisis_estudiante(est.id)
            if analisis and len(analisis['alertas']) > 0:
                alertas_criticas = [a for a in analisis['alertas'] if a['tipo'] == 'critico']
                if len(alertas_criticas) > 0:
                    en_riesgo.append({
                        'estudiante': est.to_dict(),
                        'alertas': alertas_criticas,
                        'asistencia': analisis['asistencia'],
                        'notas': analisis['notas']
                    })
        
        return en_riesgo
    
    # === REPORTES EJECUTIVOS ===
    
    def reporte_ejecutivo(self):
        """Genera un reporte ejecutivo completo con hallazgos clave"""
        kpis = self.kpis_generales()
        por_curso = self.analisis_por_curso()
        en_riesgo = self.estudiantes_en_riesgo()
        
        reporte = {
            'fecha_generacion': datetime.now().strftime('%Y-%m-%d %H:%M'),
            'resumen_general': kpis,
            'analisis_por_curso': por_curso,
            'estudiantes_en_riesgo': len(en_riesgo),
            'hallazgos_clave': self._generar_hallazgos(kpis, por_curso, en_riesgo),
            'recomendaciones': self._generar_recomendaciones(kpis, por_curso, en_riesgo)
        }
        
        return reporte
    
    def _generar_hallazgos(self, kpis, por_curso, en_riesgo):
        """Genera hallazgos clave basados en análisis"""
        hallazgos = []
        
        # Hallazgo de asistencia general
        if kpis['tasa_asistencia'] < 85:
            hallazgos.append(f"Tasa de asistencia general está en {kpis['tasa_asistencia']}%, por debajo del umbral recomendado de 85%")
        
        # Hallazgo de evasión
        if kpis['total_evasiones'] > kpis['total_ausencias']:
            hallazgos.append(f"Las evasiones ({kpis['total_evasiones']}) superan las ausencias ({kpis['total_ausencias']}), indicando problema de permanencia en clase")
        
        # Hallazgo por curso
        if len(por_curso) > 0:
            curso_bajo = min(por_curso, key=lambda x: x.get('tasa_asistencia', 100))
            if curso_bajo['tasa_asistencia'] < 80:
                hallazgos.append(f"El curso {curso_bajo['curso']} presenta la tasa de asistencia más baja: {curso_bajo['tasa_asistencia']}%")
        
        # Hallazgo de estudiantes en riesgo
        if len(en_riesgo) > 0:
            hallazgos.append(f"{len(en_riesgo)} estudiantes requieren atención inmediata por alertas críticas")
        
        return hallazgos
    
    def _generar_recomendaciones(self, kpis, por_curso, en_riesgo):
        """Genera recomendaciones accionables basadas en evidencia"""
        recomendaciones = []
        
        # Recomendaciones de asistencia
        if kpis['tasa_asistencia'] < 85:
            recomendaciones.append("Implementar estrategia de seguimiento a inasistencias con contacto a padres/acudientes")
        
        # Recomendaciones de evasión
        if kpis['total_evasiones'] > 5:
            recomendaciones.append("Revisar metodología de clase y dinámicas para reducir evasión. Considerar hacer clases más participativas")
        
        # Recomendaciones de rendimiento
        if kpis['promedio_general_notas'] < 3.5:
            recomendaciones.append("Diseñar plan de refuerzo académico para mejorar promedio general")
        
        # Recomendaciones individuales
        if len(en_riesgo) > 0:
            recomendaciones.append(f"Priorizar intervención individual con los {len(en_riesgo)} estudiantes en riesgo crítico")
        
        return recomendaciones
