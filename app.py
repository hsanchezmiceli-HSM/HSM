from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/api/saludo", methods=["POST"])
def saludo():
    datos = request.get_json(silent=True) or {}
    nombre = datos.get("nombre", "Usuario")

    return jsonify({
        "mensaje": f"Hola {nombre}, bienvenido a mi aplicación web"
    })

if __name__ == "__main__":
    app.run(debug=True)
