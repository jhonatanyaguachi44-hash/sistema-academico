from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.secret_key = "cambia-esta-clave-antes-de-publicar-en-produccion"

students = []


def parse_score(field, label, required=True):
    raw_value = request.form.get(field, "").strip()
    if not raw_value and not required:
        return None
    try:
        value = float(raw_value)
    except ValueError as exc:
        raise ValueError(f"{label} debe ser un número.") from exc
    if not 0 <= value <= 10:
        raise ValueError(f"{label} debe estar entre 0 y 10.")
    return value


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if not name:
            flash("Escribe el nombre del estudiante.", "error")
            return redirect(url_for("index"))

        try:
            grades = [
                parse_score("grade1", "La nota 1"),
                parse_score("grade2", "La nota 2"),
                parse_score("grade3", "La nota 3"),
            ]
            attendance = float(request.form.get("attendance", "").strip())
            if not 0 <= attendance <= 100:
                raise ValueError("La asistencia debe estar entre 0 y 100%.")
            recovery = parse_score("recovery", "La nota de recuperación", required=False)
        except ValueError as exc:
            flash(str(exc), "error")
            return redirect(url_for("index"))

        average = sum(grades) / len(grades)
        final_average = average
        recovery_used = False
        if average < 7 and recovery is not None:
            final_average = (average + recovery) / 2
            recovery_used = True

        attendance_ok = attendance >= 75
        passed = final_average >= 7 and attendance_ok
        if passed:
            status = "Aprobado"
        elif not attendance_ok:
            status = "Reprobado por asistencia"
        elif recovery_used:
            status = "Requiere apoyo académico"
        else:
            status = "Pendiente de recuperación"

        students.append({
            "name": name,
            "average": average,
            "attendance": attendance,
            "recovery": recovery,
            "final_average": final_average,
            "status": status,
        })
        flash(f"Se registraron los resultados de {name}.", "success")
        return redirect(url_for("index"))

    return render_template("index.html", students=students)


if __name__ == "__main__":
    app.run(debug=True)
