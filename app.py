from flask import Flask, render_template, request

app = Flask(__name__)

def calcular_promedio(notas):
    return sum(notas) / len(notas)

def obtener_estado(promedio):
    if promedio >= 6:
        return "Aprobado"
    elif promedio >= 4:
        return "En recuperatorio"
    else:
        return "Desaprobado"

@app.route("/", methods=["GET", "POST"])
def index():
    promedio = None
    estado = None
    mensaje = ""

    if request.method == "POST":
        notas = request.form.get("notas")
        notas = [float(n.strip()) for n in notas.split(",")]

        promedio = calcular_promedio(notas)
        estado = obtener_estado(promedio)

        if promedio == 10:
            mensaje = "¡Nota perfecta!"

    return render_template(
        "index.html",
        promedio=promedio,
        estado=estado,
        mensaje=mensaje
    )

if __name__ == "__main__":
    app.run(debug=True)
