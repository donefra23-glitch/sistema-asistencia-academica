# Sistema de Gestión y Análisis Académico - DataAdvisor

Sistema web para gestión académica con análisis de asistencia, notas y generación de reportes en Excel.

## Características

- 📊 Dashboard analítico con KPIs
- 👥 Gestión de estudiantes
- ✅ Registro de asistencia
- 📝 Registro de notas
- 📈 Análisis y visualizaciones
- 📥 Exportación a Excel
- 📤 Importación desde Excel

## Tecnologías

- **Backend:** Flask (Python)
- **Frontend:** Bootstrap 5
- **Base de datos:** SQLite (local) / PostgreSQL (producción)
- **Visualizaciones:** Chart.js, Plotly
- **Exportación:** Pandas, OpenPyXL

## Despliegue en Vercel

Este proyecto está configurado para desplegarse en Vercel.

### Variables de entorno necesarias (si usas BD externa)

```
DATABASE_URL=tu_url_de_postgresql
```

## Instalación local

```bash
pip install -r requirements.txt
python app.py
```

Accede a `http://localhost:5000`

## Autor

DataAdvisor © 2026
