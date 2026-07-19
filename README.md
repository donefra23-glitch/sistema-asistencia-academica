# Sistema de Gestión y Análisis Académico - DataAdvisor

Sistema web completo para gestión de estudiantes, asistencia y notas con capacidades avanzadas de análisis de datos educativos.

## 🎯 Características Principales

### Gestión de Datos
- ✅ Importación masiva desde Excel
- ✅ Gestión de estudiantes por curso (Sexto, Décimo, Once)
- ✅ Registro de asistencia con 4 estados: Presente, Ausente, Tarde, **Evasión**
- ✅ Registro de notas con fechas y descripciones

### Análisis DataAdvisor
- 📊 **Dashboard con KPIs en tiempo real**
- 📈 **Tendencias y patrones de asistencia**
- 🎯 **Detección automática de estudiantes en riesgo**
- 💡 **Recomendaciones basadas en evidencia**
- 📑 **Reportes ejecutivos por estudiante y curso**
- ⚠️ **Sistema de alertas automáticas**

### Acceso Multiplataforma
- 💻 Acceso desde PC
- 📱 Interfaz responsive para móvil
- 🌐 Funciona en red local WiFi

## 🚀 Instalación

### Requisitos
- Python 3.8 o superior
- Windows, macOS o Linux

### Paso 1: Instalar Python
Si no tienes Python instalado, descárgalo desde: https://www.python.org/downloads/

### Paso 2: Instalar Dependencias

Abre una terminal (CMD o PowerShell en Windows) y ejecuta:

```bash
cd Desktop\sistema-asistencia-academica
pip install -r requirements.txt
```

### Paso 3: Ejecutar la Aplicación

```bash
python app.py
```

Verás un mensaje como:
```
====================================================
Sistema de Gestión y Análisis Académico - DataAdvisor
====================================================

Servidor iniciado. Accede desde:
  - PC: http://localhost:5000
  - Celular (misma red WiFi): http://<IP-de-tu-PC>:5000

Presiona Ctrl+C para detener el servidor
====================================================
```

## 📱 Acceso desde el Celular

### ⭐ OPCIÓN 1: Despliegue en la Nube (RECOMENDADO)

**Para acceso desde cualquier lugar sin depender de WiFi:**

La forma más práctica es desplegar el sistema en **PythonAnywhere** (gratuito):
1. Lee la guía completa: **DESPLIEGUE_NUBE.md**
2. En 15 minutos tendrás tu sistema online
3. Accede desde cualquier celular con internet
4. URL permanente: `https://tu-usuario.pythonanywhere.com`

✅ **Ventajas:** No necesitas que el celular esté en la misma WiFi del PC

### OPCIÓN 2: Red Local WiFi (Solo si están en la misma red)

**Paso 1: Obtener la IP de tu PC**

En Windows:
```bash
ipconfig
```
Busca "Dirección IPv4" (algo como 192.168.1.100)

En macOS/Linux:
```bash
ifconfig | grep inet
```

**Paso 2: Conectar desde el Celular**

1. Asegúrate de que tu celular esté conectado a la misma red WiFi que tu PC
2. Abre el navegador en tu celular
3. Escribe: `http://192.168.1.100:5000` (reemplaza con tu IP)

⚠️ **Limitación:** Solo funciona si ambos dispositivos están en la misma red WiFi

### OPCIÓN 3: Exportar a Google Sheets/Excel Online

**Para acceso rápido a datos sin ejecutar el sistema:**

```bash
python exportar_sheets.py
```

Esto genera archivos Excel que puedes subir a Google Drive o OneDrive y ver desde tu celular.

⚠️ **Limitación:** Solo lectura de datos, sin funciones de análisis automático

## 📥 Importar Estudiantes desde Excel

### Opción 1: Usar la Interfaz Web
1. Ve a la sección "Importar" en el menú
2. Sube tu archivo Excel (.xlsx o .xls)
3. El sistema importará automáticamente los estudiantes

### Opción 2: Usar Script Python
```bash
python import_excel.py tu_archivo.xlsx
```

### Formato del Excel

Tu archivo debe tener estas columnas:

| Nombre | Apellido | Curso | Documento (opcional) |
|--------|----------|-------|---------------------|
| Juan   | Pérez    | Sexto | 1234567890         |
| María  | González | Décimo| 0987654321         |
| Carlos | Rodríguez| Once  | 1122334455         |

**Notas importantes:**
- Los nombres de las columnas pueden variar (el sistema las detecta automáticamente)
- La columna "Documento" es opcional
- Puedes tener varias hojas, el sistema lee la primera por defecto

## 📊 Uso del Sistema

### 1. Dashboard Principal
- Visualiza KPIs generales (total estudiantes, tasa de asistencia, promedio de notas)
- Gráficos de tipos de inasistencia
- Acceso rápido a funciones principales
- Alertas de estudiantes en riesgo

### 2. Registro de Asistencia
- Selecciona la fecha
- Filtra por curso (opcional)
- Marca el estado de cada estudiante:
  - **Presente**: Estudiante asistió a clase
  - **Ausente**: No vino al colegio
  - **Tarde**: Llegó tarde a clase
  - **Evasión**: Está en el colegio pero no asistió a tu clase
- Guarda masivamente

### 3. Registro de Notas
- Selecciona el estudiante
- Ingresa fecha, valor (1.0-5.0) y descripción
- Ejemplos: "Parcial 1", "Taller Matemáticas", "Proyecto Final"

### 4. Análisis DataAdvisor

#### Dashboard Analítico
- Hallazgos clave automáticos
- Recomendaciones basadas en datos
- Identificación de patrones

#### Análisis por Curso
- Comparación entre Sexto, Décimo y Once
- Tasas de asistencia por curso
- Promedios académicos
- Detección de cursos con problemáticas

#### Estudiantes en Riesgo
- Lista de estudiantes con alertas críticas
- Diferencia entre problemas de asistencia y rendimiento
- Recomendaciones específicas por estudiante

#### Perfil de Estudiante
- Historial completo de asistencia y notas
- Métricas individuales
- Alertas personalizadas
- Tendencias de rendimiento

## 🔍 Interpretación de Alertas

### Alertas Críticas (Rojas)
- **Asistencia < 70%**: Requiere intervención inmediata
- **Promedio < 3.0**: Riesgo de perder la materia
- **Acción**: Contactar acudiente, diseñar plan de refuerzo

### Alertas de Advertencia (Amarillas)
- **Asistencia 70-85%**: Monitorear de cerca
- **Promedio 3.0-3.5**: Necesita apoyo adicional
- **Evasión > 15%**: Revisar metodología de clase
- **Acción**: Seguimiento continuo

## 📈 Métricas y KPIs

### Tasa de Asistencia
```
Tasa = (Total Presentes / Total Registros) × 100
```
- **Óptimo**: ≥ 85%
- **Aceptable**: 70-84%
- **Crítico**: < 70%

### Diferencia Ausencia vs Evasión
- **Ausencia**: Estudiante no vino al colegio
- **Evasión**: Estudiante está en el colegio pero evade tu clase

**Insight DataAdvisor**: Si las evasiones superan las ausencias, indica problema específico con tu clase (metodología, contenido, relación estudiante-docente).

## 🛠️ Solución de Problemas

### El servidor no inicia
```bash
# Verifica que todas las dependencias estén instaladas
pip install -r requirements.txt

# Verifica que el puerto 5000 esté libre
# En Windows:
netstat -ano | findstr :5000
```

### No puedo acceder desde el celular
1. Verifica que ambos dispositivos estén en la misma red WiFi
2. Desactiva el firewall temporalmente para probar
3. Usa la IP correcta (no uses localhost desde el celular)

### Error al importar Excel
- Verifica que el archivo tenga las columnas correctas
- Asegúrate de que el archivo no esté abierto en Excel
- Guarda el archivo como .xlsx (no .xls)

## 💾 Backup de Datos

Tu base de datos está en:
```
sistema-asistencia-academica/database.db
```

**Recomendación**: Haz copias de seguridad semanales de este archivo.

```bash
# Ejemplo de backup
copy database.db database_backup_2026-07-17.db
```

## 🌐 Opciones de Acceso

| Opción | Acceso desde Celular | Requiere WiFi | Costo | Dificultad |
|--------|---------------------|---------------|-------|------------|
| **PythonAnywhere** | ✅ Desde cualquier lugar | ❌ No | 💰 Gratis | ⭐ Fácil |
| **Render** | ✅ Desde cualquier lugar | ❌ No | 💰 Gratis | ⭐⭐ Media |
| **Red Local** | ✅ Solo misma WiFi | ✅ Sí | 💰 Gratis | ⭐ Muy fácil |
| **Termux (Android)** | ✅ En el mismo celular | ❌ No | 💰 Gratis | ⭐⭐⭐ Avanzada |
| **Exportar a Sheets** | ✅ Desde cualquier lugar | ❌ No | 💰 Gratis | ⭐ Muy fácil |

**Recomendación:** Si tu celular no puede estar en la misma WiFi del PC, usa **PythonAnywhere**.

## 📞 Soporte

Este sistema fue diseñado siguiendo los principios de **DataAdvisor**:
- Análisis basado en evidencia
- Separación clara entre hechos, inferencias y recomendaciones
- Detección de patrones sin asumir causalidad
- Recomendaciones accionables

---

**Desarrollado con enfoque DataAdvisor** - Convirtiendo datos educativos en información útil 📊
