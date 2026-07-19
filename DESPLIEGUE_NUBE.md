# 🌐 Despliegue en la Nube - Acceso desde Cualquier Lugar

Esta guía te muestra cómo desplegar el sistema en servicios gratuitos para acceder desde tu celular sin necesidad de estar en la misma red WiFi.

## ⭐ OPCIÓN 1: PythonAnywhere (Recomendada - Más Fácil)

### ✅ Ventajas:
- 100% GRATUITO
- No requiere tarjeta de crédito
- Muy fácil de configurar
- Permanece activo 24/7
- Base de datos incluida

### 📋 Pasos:

#### 1. Crear Cuenta
1. Ve a: https://www.pythonanywhere.com
2. Haz clic en "Start running Python online for free"
3. Crea una cuenta gratuita (Free plan)

#### 2. Subir los Archivos
1. En el Dashboard, ve a **"Files"**
2. Crea una carpeta: `sistema-asistencia`
3. Sube todos los archivos del proyecto:
   - app.py
   - database.py
   - models.py
   - analytics.py
   - import_excel.py
   - requirements.txt
   - Carpetas: templates/ y static/

#### 3. Instalar Dependencias
1. Ve a la pestaña **"Consoles"**
2. Inicia una "Bash console"
3. Ejecuta:
```bash
cd sistema-asistencia
pip3 install --user -r requirements.txt
```

#### 4. Configurar Web App
1. Ve a la pestaña **"Web"**
2. Haz clic en "Add a new web app"
3. Selecciona "Flask" y Python 3.10
4. En "Source code", pon: `/home/TU_USUARIO/sistema-asistencia`
5. En "WSGI configuration file", edita y cambia:
```python
from app import app as application
```

#### 5. Configurar Archivos Estáticos
En la sección "Static files":
- URL: `/static/`
- Directory: `/home/TU_USUARIO/sistema-asistencia/static`

#### 6. Recargar y Acceder
1. Haz clic en el botón verde "Reload"
2. Tu app estará en: `https://TU_USUARIO.pythonanywhere.com`
3. ¡Accede desde cualquier celular con internet!

---

## ⭐ OPCIÓN 2: Render (Alternativa Moderna)

### ✅ Ventajas:
- Gratuito
- Deploy automático desde Git
- Moderno y rápido

### 📋 Pasos:

#### 1. Preparar Archivos Adicionales
Primero necesitas crear 2 archivos nuevos en tu proyecto:

**Archivo: `runtime.txt`**
```
python-3.11.0
```

**Archivo: `render.yaml`**
```yaml
services:
  - type: web
    name: sistema-asistencia
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: gunicorn app:app
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
```

También agrega `gunicorn` a `requirements.txt`:
```
Flask==3.0.0
pandas==2.1.4
openpyxl==3.1.2
plotly==5.18.0
Werkzeug==3.0.1
gunicorn==21.2.0
```

#### 2. Subir a GitHub (Si no tienes cuenta, créala gratis)
1. Ve a https://github.com y crea una cuenta
2. Crea un nuevo repositorio llamado "sistema-asistencia-academica"
3. Sube todos los archivos

#### 3. Desplegar en Render
1. Ve a: https://render.com
2. Regístrate con tu cuenta de GitHub
3. Haz clic en "New +" → "Web Service"
4. Conecta tu repositorio de GitHub
5. Configuración:
   - Name: sistema-asistencia
   - Environment: Python
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app --bind 0.0.0.0:$PORT`
6. Haz clic en "Create Web Service"

Tu app estará en: `https://sistema-asistencia-XXXXX.onrender.com`

---

## ⭐ OPCIÓN 3: Google Drive/OneDrive (Solo para ver datos, no ejecutar)

### ⚠️ Limitación:
Google Drive y OneDrive NO pueden ejecutar aplicaciones Python. Son solo para almacenar archivos.

### Alternativa Práctica:
Si necesitas acceso móvil rápido a los datos sin instalar nada:

#### Exportar a Google Sheets:
Agrega este script al proyecto: `exportar_sheets.py`

```python
import pandas as pd
from database import Database

db = Database()

# Exportar estudiantes
estudiantes = db.obtener_todos_estudiantes()
df_est = pd.DataFrame([e.to_dict() for e in estudiantes])
df_est.to_excel('estudiantes_export.xlsx', index=False)

# Exportar asistencia
conn = db.get_connection()
df_asist = pd.read_sql_query('SELECT * FROM asistencia', conn)
df_asist.to_excel('asistencia_export.xlsx', index=False)

# Exportar notas
df_notas = pd.read_sql_query('SELECT * FROM notas', conn)
df_notas.to_excel('notas_export.xlsx', index=False)
conn.close()

print("✓ Archivos exportados. Súbelos a Google Drive y ábrelos con Google Sheets")
```

Luego:
1. Ejecuta: `python exportar_sheets.py`
2. Sube los archivos .xlsx a Google Drive
3. Ábrelos con Google Sheets desde tu celular
4. **Limitación**: Solo lectura de datos, no hay análisis automático

---

## 🎯 RECOMENDACIÓN FINAL

### Para tu caso específico:

**Mejor opción: PythonAnywhere**
- ✅ Es la más fácil de configurar
- ✅ 100% gratuita sin limitaciones importantes
- ✅ Acceso desde cualquier celular con internet
- ✅ Tu base de datos persiste
- ✅ No necesitas conocimientos de Git

**Pasos rápidos:**
1. Crea cuenta en PythonAnywhere (5 min)
2. Sube los archivos (5 min)
3. Instala dependencias (2 min)
4. Configura Web App (3 min)
5. ¡Listo! Accede desde tu celular

---

## 📱 ACCESO MÓVIL OPTIMIZADO

Una vez desplegado en la nube, puedes:

### Crear Acceso Directo en el Celular:
1. Abre tu navegador móvil
2. Ve a la URL de tu app
3. En el menú del navegador, selecciona "Agregar a pantalla de inicio"
4. ¡Ahora tienes un ícono como si fuera una app!

### Funciona Offline (Próximamente):
Si necesitas que funcione sin internet, podría crear una versión PWA (Progressive Web App).

---

## 🆘 AYUDA ADICIONAL

Si prefieres no complicarte con despliegue:

### Opción Simple:
1. Instala Python en tu celular con **Termux** (Android)
2. Ejecuta el sistema directamente en el celular
3. Accede vía localhost en el navegador móvil

**Guía para Termux:**
```bash
# En Termux (Android)
pkg install python
pip install flask pandas openpyxl
cd storage/downloads/sistema-asistencia-academica
python app.py
# Abre navegador: http://localhost:5000
```

---

**¿Necesitas ayuda con alguna opción específica? Puedo crear guías más detalladas.**
