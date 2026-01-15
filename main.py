from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def index():
    # Página de inicio con el menú principal
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        # 1. Obtener datos del formulario
        try:
            nota1 = float(request.form['nota1'])
            nota2 = float(request.form['nota2'])
            nota3 = float(request.form['nota3'])
            asistencia = float(request.form['asistencia'])
        except ValueError:
            error = "Debes ingresar solo números en las notas y la asistencia."
            return render_template('ejercicio1.html', error=error)

        # 2. Validar rangos
        if not (10 <= nota1 <= 70 and 10 <= nota2 <= 70 and 10 <= nota3 <= 70):
            error = "Todas las notas deben estar entre 10 y 70."
            return render_template('ejercicio1.html', error=error,
                                   nota1=nota1, nota2=nota2, nota3=nota3,
                                   asistencia=asistencia)

        if not (0 <= asistencia <= 100):
            error = "La asistencia debe estar entre 0 y 100."
            return render_template('ejercicio1.html', error=error,
                                   nota1=nota1, nota2=nota2, nota3=nota3,
                                   asistencia=asistencia)

        # 3. Calcular promedio
        promedio = round((nota1 + nota2 + nota3) / 3, 1)

        # 4. Determinar estado (aprobado / reprobado)
        aprobado = promedio >= 40 and asistencia >= 75
        estado = "APROBADO" if aprobado else "REPROBADO"

        # 5. Enviar datos a la plantilla de resultado
        return render_template(
            'resultado1.html',
            nota1=nota1,
            nota2=nota2,
            nota3=nota3,
            asistencia=asistencia,
            promedio=promedio,
            estado=estado
        )

    # Si es GET, solo se muestra el formulario
    return render_template('ejercicio1.html')


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        # 1. Obtener nombres desde el formulario
        nombre1 = request.form['nombre1'].strip()
        nombre2 = request.form['nombre2'].strip()
        nombre3 = request.form['nombre3'].strip()

        # 2. Validar que no estén vacíos
        if not nombre1 or not nombre2 or not nombre3:
            error = "Debes ingresar los tres nombres."
            return render_template('ejercicio2.html', error=error,
                                   nombre1=nombre1, nombre2=nombre2, nombre3=nombre3)

        # 3. Guardar en una lista (registros en memoria)
        nombres = [nombre1, nombre2, nombre3]

        # 4. Determinar el nombre más largo
        nombre_mas_largo = max(nombres, key=len)
        cantidad_caracteres = len(nombre_mas_largo)

        # 5. Enviar datos a la plantilla de resultado
        return render_template(
            'resultado2.html',
            nombre1=nombre1,
            nombre2=nombre2,
            nombre3=nombre3,
            nombre_mas_largo=nombre_mas_largo,
            cantidad_caracteres=cantidad_caracteres
        )

    # Si es GET
    return render_template('ejercicio2.html')


if __name__ == '__main__':
    # Activar modo depuración como se explica en los materiales (debug=True)
    app.run(debug=True)
