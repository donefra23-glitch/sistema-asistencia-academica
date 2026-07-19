# 📚 Actualización: Soporte para Múltiples Asignaturas

## 🎯 Cambios Realizados

Se agregó el campo **"Asignatura"** al sistema para permitir registrar asistencia y notas de diferentes materias independientemente.

---

## ✅ Archivos Ya Actualizados

### 1. `models.py` ✅
- Clase `Asistencia`: Ahora incluye parámetro `asignatura`
- Clase `Nota`: Ahora incluye parámetro `asignatura`

### 2. `database.py` ✅
- Tablas actualizadas con columna `asignatura`
- Migración automática para bases de datos existentes
- Nuevos métodos:
  - `obtener_asignaturas_asistencia()` - Lista asignaturas registradas
  - `obtener_asignaturas_notas()` - Lista asignaturas en notas
  - Todos los métodos ahora aceptan filtro por `asignatura`

### 3. `templates/asistencia.html` ✅
- Campo de texto con autocompletado para asignatura
- Validación obligatoria antes de guardar
- Envía asignatura en el registro masivo

### 4. `templates/notas.html` ✅
- Campo de asignatura con autocompletado
- Campo obligatorio en el formulario

---

## 🔧 Cambios Pendientes en `app.py`

Necesitas hacer estos cambios en tu archivo `app.py`:

### Cambio 1: Ruta `/asistencia`

Busca la función que renderiza `asistencia.html` y agrega:

```python
@app.route('/asistencia')
def asistencia():
    # ... código existente ...
    
    # AGREGAR ESTA LÍNEA:
    asignaturas = db.obtener_asignaturas_asistencia()
    
    return render_template('asistencia.html',
                         estudiantes=estudiantes,
                         fecha=fecha,
                         cursos=cursos,
                         curso_actual=curso,
                         asistencia_actual=asistencia_dict,
                         asignaturas=asignaturas)  # AGREGAR ESTE PARÁMETRO
```

### Cambio 2: Ruta `/asistencia/masiva` (POST)

Busca donde procesas el registro masivo:

```python
@app.route('/asistencia/masiva', methods=['POST'])
def registrar_asistencia_masiva():
    data = request.json
    fecha = data['fecha']
    asignatura = data.get('asignatura')  # AGREGAR ESTA LÍNEA
    registros = data['registros']
    
    for reg in registros:
        db.registrar_asistencia(
            reg['estudiante_id'],
            fecha,
            reg['estado'],
            asignatura,  # AGREGAR ESTE PARÁMETRO
            None
        )
    
    return jsonify({'exito': True})
```

### Cambio 3: Ruta `/notas`

Busca la función que renderiza `notas.html`:

```python
@app.route('/notas')
def notas():
    # ... código existente ...
    
    # AGREGAR ESTA LÍNEA:
    asignaturas = db.obtener_asignaturas_notas()
    
    return render_template('notas.html',
                         estudiantes=estudiantes,
                         asignaturas=asignaturas)  # AGREGAR ESTE PARÁMETRO
```

### Cambio 4: Ruta `/notas/registrar` (POST)

Busca donde guardas las notas:

```python
@app.route('/notas/registrar', methods=['POST'])
def registrar_nota():
    data = request.json
    
    nota_id = db.registrar_nota(
        data['estudiante_id'],
        data['fecha'],
        data['valor'],
        data['descripcion'],
        data.get('asignatura'),  # AGREGAR ESTE PARÁMETRO
        data.get('periodo')
    )
    
    return jsonify({'exito': True, 'id': nota_id})
```

---

## 📤 Subir Cambios a PythonAnywhere

### Paso 1: Subir archivos actualizados

Ve a la pestaña **"Files"** en PythonAnywhere y reemplaza estos archivos:

1. `models.py` ✅
2. `database.py` ✅
3. `templates/asistencia.html` ✅
4. `templates/notas.html` ✅
5. `app.py` (después de hacer los cambios arriba)

### Paso 2: La base de datos se actualiza automáticamente

El archivo `database.py` tiene código para agregar las columnas automáticamente:

```python
try:
    cursor.execute('ALTER TABLE asistencia ADD COLUMN asignatura TEXT')
except sqlite3.OperationalError:
    pass  # La columna ya existe
```

Esto significa que cuando inicies la app, se actualizará la base de datos existente sin perder datos.

### Paso 3: Reload

1. Ve a **"Web"** en PythonAnywhere
2. Haz clic en **"Reload donefra.pythonanywhere.com"**

---

## 🎓 Cómo Usar el Nuevo Sistema

### Registrar Asistencia con Asignatura:

1. Ve a **"Asistencia"**
2. Selecciona la **fecha**
3. **Escribe la asignatura** (ej: "Matemáticas", "Física")
   - El sistema recordará las asignaturas usadas para autocompletado
4. Selecciona curso (opcional)
5. Marca asistencia para cada estudiante
6. Haz clic en **"Guardar"**

### Registrar Notas con Asignatura:

1. Ve a **"Notas"**
2. Selecciona el **estudiante**
3. **Escribe la asignatura**
4. Ingresa fecha, nota y descripción
5. Haz clic en **"Guardar"**

---

## 💡 Beneficios

✅ **Separación clara**: Cada materia tiene sus propios registros  
✅ **Análisis independiente**: Puedes ver estadísticas por asignatura  
✅ **Flexibilidad**: Agrega cuantas asignaturas necesites  
✅ **Autocompletado**: El sistema recuerda tus asignaturas  
✅ **Compatibilidad**: Los datos antiguos siguen funcionando (asignatura NULL)

---

## ❓ Preguntas Frecuentes

**P: ¿Qué pasa con los datos que ya tenía?**  
R: Se mantienen intactos, solo tienen asignatura NULL. Puedes empezar a usar asignaturas desde ahora.

**P: ¿Puedo ver todos los registros sin importar la asignatura?**  
R: Sí, el sistema sigue mostrando todo si no filtras por asignatura.

**P: ¿Es obligatorio poner la asignatura?**  
R: Sí, ahora es obligatorio para nuevos registros (desde la interfaz). Esto garantiza que sepas qué estás registrando.

**P: ¿Puedo cambiar el nombre de una asignatura?**  
R: Tendrías que actualizar manualmente en la base de datos. Es mejor mantener nombres consistentes.

---

## 🚀 Estado de la Actualización

- [x] Modelos actualizados
- [x] Base de datos actualizada
- [x] Interface de asistencia actualizada
- [x] Interface de notas actualizada
- [ ] Cambios en app.py (pendiente - manual)
- [ ] Subir a PythonAnywhere

**Próximo paso:** Hacer los cambios en `app.py` según las instrucciones arriba.
