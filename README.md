# Sistema académico

Estudiante: Jonathan Yaguachi

Aplicación web en Python con Flask que registra las notas de varios estudiantes e indica si cada uno aprueba o reprueba.

## Reglas

- Asistencia menor a 75: reprueba por faltas.
- Promedio del ciclo menor a 4: reprueba por notas.
- Promedio del ciclo de 7 o más: aprueba.
- Promedio desde 4 y menor a 7: da la prueba de recuperación. Aprueba si el promedio entre la nota del ciclo y la de recuperación es 7 o más.

## Cómo ejecutarlo

```
pip install -r requirements.txt
gunicorn app:app
```
