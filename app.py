import os
from database import crear_tablas
from flask import (
    Flask,
    render_template,
    request,
    jsonify,
    session,
    redirect,
    url_for
)

app = Flask(__name__)

# Clave secreta configurada en Render
app.secret_key = os.environ["SECRET_KEY"]
crear_tablas()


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


@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/registro")
def registro():
    return render_template("registro.html")


@app.route("/panel")
def panel():
    if "usuario_id" not in session:
        return redirect(url_for("login"))

    return render_template("panel.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
