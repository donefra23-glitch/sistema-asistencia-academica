# Diagnóstico de Problemas con Descarga de Reportes Excel

## Problema
El botón de descarga de reportes en Excel no funciona en PythonAnywhere.

## Pasos para diagnosticar

### 1. Verificar logs de error en PythonAnywhere

En tu dashboard de PythonAnywhere:
- Ve a la pestaña **Web**
- Busca la sección **Log files**
- Abre el **Error log** (donefra.pythonanywhere.com.error.log)
- Intenta descargar un reporte
- Revisa los últimos mensajes de error

### 2. Verificar la consola del navegador

1. Abre tu sitio web
2. Presiona **F12** para abrir las herramientas de desarrollador
3. Ve a la pestaña **Console**
4. Presiona el botón "Generar y Descargar Excel"
5. Observa si aparecen errores en rojo

### 3. Verificar la pestaña Network

1. Con las herramientas de desarrollador abiertas (F12)
2. Ve a la pestaña **Network**
3. Presiona el botón "Generar y Descargar Excel"
4. Busca la petición a `/exportar/reporte`
5. Haz clic en ella y revisa:
   - **Status**: ¿Es 200, 404, 500?
   - **Response**: ¿Qué mensaje devuelve?
   - **Headers**: ¿Qué Content-Type tiene?

### 4. Probar manualmente la generación de archivos

Desde la consola bash de PythonAnywhere:

```bash
cd ~/Sistema\ de\ asistencia\ académica
python3 << EOF
from exportar_reportes import exportar_reporte_completo
import os

# Crear carpeta
os.makedirs('reportes', exist_ok=True)

# Generar archivo
archivo = exportar_reporte_completo(None, None, 'reportes')
print(f"Archivo generado: {archivo}")

# Verificar que existe
ruta = os.path.join('reportes', archivo)
print(f"¿Existe? {os.path.exists(ruta)}")
print(f"Tamaño: {os.path.getsize(ruta)} bytes")
EOF
```

### 5. Verificar permisos de la carpeta

```bash
cd ~/Sistema\ de\ asistencia\ académica
ls -la reportes/
```

## Errores comunes y soluciones

### Error: "Archivo no encontrado"
**Causa**: La carpeta `reportes/` no se creó o no tiene permisos de escritura.
**Solución**: 
```bash
cd ~/Sistema\ de\ asistencia\ académica
mkdir -p reportes
chmod 755 reportes
```

### Error: "No module named 'openpyxl'"
**Causa**: Falta la librería openpyxl.
**Solución**:
```bash
pip3 install --user openpyxl
```
Luego recarga la aplicación web.

### Error: Response type es JSON con error
**Causa**: El servidor está devolviendo un error en JSON.
**Solución**: Revisa el mensaje de error en la respuesta JSON y corrige según el mensaje.

### Error: "Database is locked"
**Causa**: SQLite está bloqueado por otro proceso.
**Solución**: Espera unos segundos y vuelve a intentar.

### Error en JavaScript: "Failed to fetch"
**Causa**: Problema de red o CORS.
**Solución**: Verifica que la URL sea correcta y que el servidor esté respondiendo.

## Información para reportar el problema

Si después de todo esto sigue sin funcionar, proporciona:

1. **Status code** de la petición HTTP
2. **Mensaje de error** completo del navegador
3. **Últimas líneas** del error log de PythonAnywhere
4. **Resultado** de la prueba manual de generación de archivos
5. **Permisos** de la carpeta reportes

## Contacto

Comparte esta información para ayudarte mejor a resolver el problema.
