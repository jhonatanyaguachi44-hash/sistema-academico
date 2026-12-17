import math
import os

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


def leer_numero(datos, campo, etiqueta, maximo):
    """Convierte el dato a número y revisa que esté entre 0 y el máximo."""
    try:
        numero = float(str(datos.get(campo, "")).strip().replace(",", "."))
    except ValueError:
        raise ValueError(f"Ingrese un número válido en {etiqueta}.")
    if not math.isfinite(numero) or numero < 0 or numero > maximo:
        raise ValueError(f"El valor de {etiqueta} debe estar entre 0 y {maximo}.")
    return numero


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/evaluar", methods=["POST"])
def evaluar():
    """Recibe los datos de un estudiante y devuelve su resultado."""
    datos = request.get_json(silent=True)
    if not isinstance(datos, dict):
        return jsonify(error="No se recibieron los datos."), 400

    try:
        nombre = str(datos.get("nombre", "")).strip()
        if nombre == "":
            raise ValueError("Ingrese el nombre y apellido del estudiante.")
        medio = leer_numero(datos, "medio", "medio ciclo", 10)
        fin = leer_numero(datos, "fin", "fin de ciclo", 10)
        asistencia = leer_numero(datos, "asistencia", "asistencia", 100)

        promedio_ciclo = (medio + fin) / 2
        recuperacion = None
        promedio_final = promedio_ciclo

        if asistencia < 75:
            estado, detalle = "reprueba", "Reprueba por faltas"
        elif promedio_ciclo < 4:
            estado, detalle = "reprueba", "Reprueba por notas del ciclo"
        elif promedio_ciclo >= 7:
            estado, detalle = "aprueba", "Aprueba con las notas del ciclo"
        elif datos.get("recuperacion") in (None, ""):
            # Falta la nota de recuperación: la página la pide al usuario
            return jsonify(estado="recuperacion", promedio=promedio_ciclo)
        else:
            recuperacion = leer_numero(datos, "recuperacion", "recuperación", 10)
            promedio_final = (promedio_ciclo + recuperacion) / 2
            if promedio_final >= 7:
                estado, detalle = "aprueba", "Aprueba con recuperación"
            else:
                estado, detalle = "reprueba", "Reprueba con recuperación"
    except ValueError as error:
        return jsonify(error=str(error)), 400

    return jsonify(
        nombre=nombre,
        medio=medio,
        fin=fin,
        asistencia=asistencia,
        recuperacion=recuperacion,
        promedio=promedio_final,
        estado=estado,
        detalle=detalle,
    )


if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=puerto)
