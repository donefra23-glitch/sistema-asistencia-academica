"""
Script para importar estudiantes desde archivo Excel
"""
import pandas as pd
from database import Database

def importar_estudiantes_desde_excel(archivo_excel, hoja=None):
    """
    Importa estudiantes desde un archivo Excel
    
    El archivo debe tener columnas:
    - Nombre (o nombre)
    - Apellido (o apellido) 
    - Curso (o curso, grado, etc.)
    - Documento (opcional)
    
    Args:
        archivo_excel: Ruta al archivo Excel
        hoja: Nombre de la hoja a leer (opcional, lee la primera por defecto)
    
    Returns:
        dict con estadísticas de importación
    """
    db = Database()
    
    try:
        # Leer archivo Excel
        if hoja:
            df = pd.read_excel(archivo_excel, sheet_name=hoja)
        else:
            df = pd.read_excel(archivo_excel)
        
        # Normalizar nombres de columnas
        df.columns = df.columns.str.lower().str.strip()
        
        # Mapeo de posibles nombres de columnas
        columnas_nombre = ['nombre', 'nombres', 'primer nombre', 'name']
        columnas_apellido = ['apellido', 'apellidos', 'surname', 'last name']
        columnas_curso = ['curso', 'grado', 'grade', 'nivel', 'class']
        columnas_documento = ['documento', 'doc', 'id', 'cedula', 'identificacion']
        
        # Encontrar columnas correctas
        col_nombre = None
        col_apellido = None
        col_curso = None
        col_documento = None
        
        for col in df.columns:
            if col in columnas_nombre and col_nombre is None:
                col_nombre = col
            elif col in columnas_apellido and col_apellido is None:
                col_apellido = col
            elif col in columnas_curso and col_curso is None:
                col_curso = col
            elif col in columnas_documento and col_documento is None:
                col_documento = col
        
        # Validar columnas requeridas
        if not col_nombre or not col_apellido or not col_curso:
            return {
                'exito': False,
                'error': f'No se encontraron las columnas requeridas. Columnas disponibles: {", ".join(df.columns)}',
                'total_importados': 0
            }
        
        # Importar estudiantes
        total_importados = 0
        errores = []
        
        for idx, row in df.iterrows():
            try:
                nombre = str(row[col_nombre]).strip()
                apellido = str(row[col_apellido]).strip()
                curso = str(row[col_curso]).strip()
                documento = str(row[col_documento]).strip() if col_documento and pd.notna(row[col_documento]) else None
                
                # Validar datos no vacíos
                if nombre and apellido and curso and nombre != 'nan' and apellido != 'nan' and curso != 'nan':
                    db.crear_estudiante(nombre, apellido, curso, documento)
                    total_importados += 1
                else:
                    errores.append(f"Fila {idx + 2}: Datos incompletos")
            
            except Exception as e:
                errores.append(f"Fila {idx + 2}: {str(e)}")
        
        return {
            'exito': True,
            'total_importados': total_importados,
            'total_filas': len(df),
            'errores': errores if len(errores) > 0 else None
        }
    
    except Exception as e:
        return {
            'exito': False,
            'error': str(e),
            'total_importados': 0
        }


def generar_plantilla_excel(nombre_archivo='plantilla_estudiantes.xlsx'):
    """
    Genera un archivo Excel de plantilla para importar estudiantes
    """
    data = {
        'Nombre': ['Juan', 'María', 'Carlos'],
        'Apellido': ['Pérez', 'González', 'Rodríguez'],
        'Curso': ['Sexto', 'Décimo', 'Once'],
        'Documento': ['1234567890', '0987654321', '1122334455']
    }
    
    df = pd.DataFrame(data)
    df.to_excel(nombre_archivo, index=False)
    
    print(f"Plantilla generada: {nombre_archivo}")
    print("Complete el archivo con los datos de sus estudiantes y luego use la función importar_estudiantes_desde_excel()")


if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1:
        archivo = sys.argv[1]
        hoja = sys.argv[2] if len(sys.argv) > 2 else None
        
        print(f"Importando desde: {archivo}")
        resultado = importar_estudiantes_desde_excel(archivo, hoja)
        
        if resultado['exito']:
            print(f"✓ Importación exitosa: {resultado['total_importados']} estudiantes importados de {resultado['total_filas']} filas")
            if resultado['errores']:
                print(f"\nErrores encontrados:")
                for error in resultado['errores'][:10]:  # Mostrar máximo 10 errores
                    print(f"  - {error}")
        else:
            print(f"✗ Error en importación: {resultado['error']}")
    else:
        print("Uso: python import_excel.py <archivo.xlsx> [nombre_hoja]")
        print("\nO genera una plantilla con:")
        print(">>> from import_excel import generar_plantilla_excel")
        print(">>> generar_plantilla_excel()")
