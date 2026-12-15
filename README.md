# Sistema académico

**Estudiante:** [Completar con el nombre del estudiante]

Sistema académico desarrollado en Python con Flask para registrar estudiantes, calcular promedios, evaluar la asistencia y la recuperación, y consultar los resultados en una tabla.

## Archivos

- `app.py`: aplicación Flask y lógica de evaluación.
- `requirements.txt`: dependencias (`Flask` y `gunicorn`).
- `templates/index.html`: formulario y tabla de resultados.

## Ejecutar localmente

```bash
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Abre <http://127.0.0.1:5000> en el navegador.

## Criterios de evaluación

Las tres notas se promedian en una escala de 0 a 10. Si el promedio es menor que 7 y se ingresa una nota de recuperación, la nota final es el promedio entre el promedio original y la recuperación. Se aprueba con nota final de al menos 7 y asistencia de al menos 75%.

Los registros se mantienen en memoria mientras la aplicación está ejecutándose; se eliminan al reiniciarla. Esta versión es adecuada para una demostración académica.
