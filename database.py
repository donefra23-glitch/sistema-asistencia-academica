"""
Gestor de base de datos SQLite para el sistema académico
"""
import sqlite3
from datetime import datetime
from models import Estudiante, Asistencia, Nota

class Database:
    def __init__(self, db_path='database.db'):
        self.db_path = db_path
        self.init_db()
    
    def get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def init_db(self):
        """Inicializa las tablas de la base de datos"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Tabla de estudiantes
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS estudiantes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                apellido TEXT NOT NULL,
                curso TEXT NOT NULL,
                documento TEXT
            )
        ''')
        
        # Tabla de asistencia - Ahora con asignatura
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS asistencia (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                estudiante_id INTEGER NOT NULL,
                fecha DATE NOT NULL,
                estado TEXT NOT NULL CHECK(estado IN ('Presente', 'Ausente', 'Tarde', 'Evasión')),
                asignatura TEXT,
                observaciones TEXT,
                FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id)
            )
        ''')
        
        # Agregar columna asignatura si no existe (para bases de datos existentes)
        try:
            cursor.execute('ALTER TABLE asistencia ADD COLUMN asignatura TEXT')
        except sqlite3.OperationalError:
            pass  # La columna ya existe
        
        # Tabla de notas - Ahora con asignatura
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS notas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                estudiante_id INTEGER NOT NULL,
                fecha DATE NOT NULL,
                valor REAL NOT NULL,
                descripcion TEXT NOT NULL,
                asignatura TEXT,
                periodo TEXT,
                FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id)
            )
        ''')
        
        # Agregar columna asignatura si no existe (para bases de datos existentes)
        try:
            cursor.execute('ALTER TABLE notas ADD COLUMN asignatura TEXT')
        except sqlite3.OperationalError:
            pass  # La columna ya existe
        
        conn.commit()
        conn.close()
    
    # === ESTUDIANTES ===
    
    def crear_estudiante(self, nombre, apellido, curso, documento=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO estudiantes (nombre, apellido, curso, documento) VALUES (?, ?, ?, ?)',
            (nombre, apellido, curso, documento)
        )
        conn.commit()
        estudiante_id = cursor.lastrowid
        conn.close()
        return estudiante_id
    
    def obtener_estudiante(self, estudiante_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM estudiantes WHERE id = ?', (estudiante_id,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return Estudiante(row['id'], row['nombre'], row['apellido'], row['curso'], row['documento'])
        return None
    
    def obtener_todos_estudiantes(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM estudiantes ORDER BY curso, apellido, nombre')
        rows = cursor.fetchall()
        conn.close()
        
        return [Estudiante(row['id'], row['nombre'], row['apellido'], row['curso'], row['documento']) 
                for row in rows]
    
    def obtener_estudiantes_por_curso(self, curso):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM estudiantes WHERE curso = ? ORDER BY apellido, nombre', (curso,))
        rows = cursor.fetchall()
        conn.close()
        
        return [Estudiante(row['id'], row['nombre'], row['apellido'], row['curso'], row['documento']) 
                for row in rows]
    
    def obtener_cursos_unicos(self):
        """Obtiene lista de cursos únicos"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT DISTINCT curso FROM estudiantes ORDER BY curso')
        rows = cursor.fetchall()
        conn.close()
        return [row['curso'] for row in rows]
    
    def actualizar_estudiante(self, estudiante_id, nombre, apellido, curso, documento=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'UPDATE estudiantes SET nombre=?, apellido=?, curso=?, documento=? WHERE id=?',
            (nombre, apellido, curso, documento, estudiante_id)
        )
        conn.commit()
        conn.close()
    
    def eliminar_estudiante(self, estudiante_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM estudiantes WHERE id=?', (estudiante_id,))
        conn.commit()
        conn.close()
    
    # === ASISTENCIA ===
    
    def registrar_asistencia(self, estudiante_id, fecha, estado, asignatura=None, observaciones=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO asistencia (estudiante_id, fecha, estado, asignatura, observaciones) VALUES (?, ?, ?, ?, ?)',
            (estudiante_id, fecha, estado, asignatura, observaciones)
        )
        conn.commit()
        asistencia_id = cursor.lastrowid
        conn.close()
        return asistencia_id
    
    def obtener_asistencia_estudiante(self, estudiante_id, asignatura=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if asignatura:
            cursor.execute(
                'SELECT * FROM asistencia WHERE estudiante_id = ? AND asignatura = ? ORDER BY fecha DESC',
                (estudiante_id, asignatura)
            )
        else:
            cursor.execute(
                'SELECT * FROM asistencia WHERE estudiante_id = ? ORDER BY fecha DESC',
                (estudiante_id,)
            )
        
        rows = cursor.fetchall()
        conn.close()
        
        result = []
        for row in rows:
            asig = row['asignatura'] if 'asignatura' in row.keys() else None
            result.append(Asistencia(row['id'], row['estudiante_id'], row['fecha'], row['estado'], asig, row['observaciones']))
        return result
    
    def obtener_asistencia_por_fecha(self, fecha, asignatura=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if asignatura:
            cursor.execute(
                'SELECT * FROM asistencia WHERE fecha = ? AND asignatura = ?',
                (fecha, asignatura)
            )
        else:
            cursor.execute('SELECT * FROM asistencia WHERE fecha = ?', (fecha,))
        
        rows = cursor.fetchall()
        conn.close()
        
        result = []
        for row in rows:
            asig = row['asignatura'] if 'asignatura' in row.keys() else None
            result.append(Asistencia(row['id'], row['estudiante_id'], row['fecha'], row['estado'], asig, row['observaciones']))
        return result
    
    def obtener_asistencia_rango(self, fecha_inicio, fecha_fin, asignatura=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if asignatura:
            cursor.execute(
                'SELECT * FROM asistencia WHERE fecha BETWEEN ? AND ? AND asignatura = ? ORDER BY fecha DESC',
                (fecha_inicio, fecha_fin, asignatura)
            )
        else:
            cursor.execute(
                'SELECT * FROM asistencia WHERE fecha BETWEEN ? AND ? ORDER BY fecha DESC',
                (fecha_inicio, fecha_fin)
            )
        
        rows = cursor.fetchall()
        conn.close()
        
        result = []
        for row in rows:
            asig = row['asignatura'] if 'asignatura' in row.keys() else None
            result.append(Asistencia(row['id'], row['estudiante_id'], row['fecha'], row['estado'], asig, row['observaciones']))
        return result
    
    def obtener_asignaturas_asistencia(self):
        """Obtiene lista de asignaturas únicas registradas en asistencia"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT DISTINCT asignatura FROM asistencia WHERE asignatura IS NOT NULL ORDER BY asignatura')
        rows = cursor.fetchall()
        conn.close()
        return [row['asignatura'] for row in rows]
    
    # === NOTAS ===
    
    def registrar_nota(self, estudiante_id, fecha, valor, descripcion, asignatura=None, periodo=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO notas (estudiante_id, fecha, valor, descripcion, asignatura, periodo) VALUES (?, ?, ?, ?, ?, ?)',
            (estudiante_id, fecha, valor, descripcion, asignatura, periodo)
        )
        conn.commit()
        nota_id = cursor.lastrowid
        conn.close()
        return nota_id
    
    def obtener_notas_estudiante(self, estudiante_id, asignatura=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if asignatura:
            cursor.execute(
                'SELECT * FROM notas WHERE estudiante_id = ? AND asignatura = ? ORDER BY fecha DESC',
                (estudiante_id, asignatura)
            )
        else:
            cursor.execute(
                'SELECT * FROM notas WHERE estudiante_id = ? ORDER BY fecha DESC',
                (estudiante_id,)
            )
        
        rows = cursor.fetchall()
        conn.close()
        
        result = []
        for row in rows:
            asig = row['asignatura'] if 'asignatura' in row.keys() else None
            periodo = row['periodo'] if 'periodo' in row.keys() else None
            result.append(Nota(row['id'], row['estudiante_id'], row['fecha'], row['valor'], row['descripcion'], asig, periodo))
        return result
    
    def obtener_todas_notas(self, asignatura=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if asignatura:
            cursor.execute('SELECT * FROM notas WHERE asignatura = ? ORDER BY fecha DESC', (asignatura,))
        else:
            cursor.execute('SELECT * FROM notas ORDER BY fecha DESC')
        
        rows = cursor.fetchall()
        conn.close()
        
        result = []
        for row in rows:
            asig = row['asignatura'] if 'asignatura' in row.keys() else None
            periodo = row['periodo'] if 'periodo' in row.keys() else None
            result.append(Nota(row['id'], row['estudiante_id'], row['fecha'], row['valor'], row['descripcion'], asig, periodo))
        return result
    
    def obtener_asignaturas_notas(self):
        """Obtiene lista de asignaturas únicas registradas en notas"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT DISTINCT asignatura FROM notas WHERE asignatura IS NOT NULL ORDER BY asignatura')
        rows = cursor.fetchall()
        conn.close()
        return [row['asignatura'] for row in rows]
    
    def actualizar_nota(self, nota_id, valor, descripcion, asignatura=None, periodo=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'UPDATE notas SET valor=?, descripcion=?, asignatura=?, periodo=? WHERE id=?',
            (valor, descripcion, asignatura, periodo, nota_id)
        )
        conn.commit()
        conn.close()
    
    def eliminar_nota(self, nota_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM notas WHERE id=?', (nota_id,))
        conn.commit()
        conn.close()
