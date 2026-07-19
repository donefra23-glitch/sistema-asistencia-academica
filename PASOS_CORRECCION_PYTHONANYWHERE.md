# Pasos para Corregir el Error en PythonAnywhere

## Error Actual
"Error de configuración de la página. Por favor recarga la página."

Esto significa que hay un problema al cargar la aplicación Flask.

## Pasos para Diagnosticar y Corregir

### 1. Ver el Error Log

1. Ve a tu dashboard de PythonAnywhere
2. Clic en la pestaña **Web**
3. Busca la sección **Log files**
4. Abre el archivo: `donefra.pythonanywhere.com.error.log`
5. Ve al final del archivo para ver el error más reciente
6. **Copia las últimas 20-30 líneas** (especialmente si hay un Traceback)

### 2. Errores Comunes y Soluciones

#### Error: "No module named 'openpyxl'"
**Solución:**
```bash
# En la consola bash de PythonAnywhere:
pip3 install --user openpyxl pandas
```
Luego recarga la app web.

#### Error: "IndentationError" o "SyntaxError"
**Causa:** Error de sintaxis en algún archivo Python
**Solución:** Verifica que todos los archivos Python tengan la sintaxis correcta

#### Error: "ImportError: cannot import name..."
**Causa:** Falta algún módulo o función
**Solución:** Verifica que todos los archivos estén subidos correctamente

#### Error: "No such file or directory"
**Causa:** Falta algún archivo o carpeta
**Solución:** Asegúrate de subir TODOS los archivos necesarios

### 3. Verificar Estructura de Archivos

En PythonAnywhere, tu estructura debe ser:
```
/home/donefra/Sistema de asistencia académica/
├── app.py
├── database.py
├── models.py
├── analytics.py
├── exportar_reportes.py
├── import_excel.py
├── requirements.txt
├── database.db
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── exportar.html
│   └── ... (todos los demás templates)
├── static/
│   ├── css/
│   │   └── styles.css
│   └── js/
│       └── main.js
├── uploads/ (carpeta)
└── reportes/ (carpeta)
```

### 4. Verificar WSGI Configuration

1. En PythonAnywhere, ve a la pestaña **Web**
2. Busca la sección **Code**
3. Clic en el enlace del archivo WSGI (generalmente algo como `/var/www/donefra_pythonanywhere_com_wsgi.py`)
4. El contenido debe ser similar a:

```python
import sys
import os

# Agregar el directorio de tu aplicación al path
path = '/home/donefra/Sistema de asistencia académica'
if path not in sys.path:
    sys.path.insert(0, path)

# Cambiar al directorio de la aplicación
os.chdir(path)

# Importar la aplicación Flask
from app import app as application
```

### 5. Crear las Carpetas Necesarias

En la consola bash de PythonAnywhere:
```bash
cd ~/Sistema\ de\ asistencia\ académica
mkdir -p uploads
mkdir -p reportes
chmod 755 uploads
chmod 755 reportes
```

### 6. Verificar que BASE_DIR funciona correctamente

Prueba en la consola bash:
```bash
cd ~/Sistema\ de\ asistencia\ académica
python3 -c "
import os
from app import app
print('BASE_DIR:', app.config.get('BASE_DIR', 'No definido'))
print('REPORTES_FOLDER:', app.config['REPORTES_FOLDER'])
print('Existe carpeta reportes:', os.path.exists(app.config['REPORTES_FOLDER']))
"
```

### 7. Recargar la Aplicación

Después de cualquier cambio:
1. Ve a la pestaña **Web**
2. Presiona el botón verde **"Reload"**
3. Espera que el estado cambie a "Running"
4. Intenta acceder nuevamente a tu sitio

### 8. Probar en Modo Debug Local

Si nada funciona, descarga los archivos de PythonAnywhere y prueba localmente:
```bash
python app.py
```

Esto te mostrará errores más detallados.

## Archivos que DEBES tener actualizados en PythonAnywhere

1. ✅ `app.py` - Con rutas absolutas (BASE_DIR)
2. ✅ `exportar_reportes.py` - Con parámetro carpeta_destino
3. ✅ `templates/exportar.html` - Con nuevo JavaScript
4. ✅ Carpetas `uploads/` y `reportes/` creadas

## ¿Qué información necesito?

Si sigues teniendo problemas, envíame:
1. **Las últimas 30 líneas del error log**
2. **El contenido del archivo WSGI**
3. **Resultado del comando de verificación de BASE_DIR**

Con esa información podré identificar exactamente qué está fallando.
