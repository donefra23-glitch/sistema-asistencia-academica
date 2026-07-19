"""
Modelos de datos para el sistema de gestión académica
"""
from datetime import datetime

class Estudiante:
    def __init__(self, id, nombre, apellido, curso, documento=None):
        self.id = id
        self.nombre = nombre
        self.apellido = apellido
        self.curso = curso
        self.documento = documento
    
    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"
    
    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'apellido': self.apellido,
            'curso': self.curso,
            'documento': self.documento,
            'nombre_completo': self.nombre_completo()
        }


class Asistencia:
    ESTADOS = ['Presente', 'Ausente', 'Tarde', 'Evasión']
    
    def __init__(self, id, estudiante_id, fecha, estado, asignatura=None, observaciones=None):
        self.id = id
        self.estudiante_id = estudiante_id
        self.fecha = fecha if isinstance(fecha, datetime) else datetime.strptime(fecha, '%Y-%m-%d')
        self.estado = estado
        self.asignatura = asignatura
        self.observaciones = observaciones
    
    def to_dict(self):
        return {
            'id': self.id,
            'estudiante_id': self.estudiante_id,
            'fecha': self.fecha.strftime('%Y-%m-%d'),
            'estado': self.estado,
            'asignatura': self.asignatura,
            'observaciones': self.observaciones
        }


class Nota:
    def __init__(self, id, estudiante_id, fecha, valor, descripcion, asignatura=None, periodo=None):
        self.id = id
        self.estudiante_id = estudiante_id
        self.fecha = fecha if isinstance(fecha, datetime) else datetime.strptime(fecha, '%Y-%m-%d')
        self.valor = float(valor)
        self.descripcion = descripcion
        self.asignatura = asignatura
        self.periodo = periodo
    
    def to_dict(self):
        return {
            'id': self.id,
            'estudiante_id': self.estudiante_id,
            'fecha': self.fecha.strftime('%Y-%m-%d'),
            'valor': self.valor,
            'descripcion': self.descripcion,
            'asignatura': self.asignatura,
            'periodo': self.periodo
        }
