import os
import hmac
import hashlib
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask import (
    Flask,
    render_template,
    request,
    session,
    redirect,
    url_for
)

app = Flask(__name__)
limiter = Limiter(
    get_remote_address,
    app=app,
    storage_uri="memory://"
)
app.secret_key = os.environ["SECRET_KEY"]

app.config.update(
    SESSION_COOKIE_SECURE=True,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax"
)


@app.route("/", methods=["GET", "POST"])
@limiter.limit("5 per minute", methods=["POST"])
def inicio():
    password_actual = os.environ["ACCESS_PASSWORD"]

    version_actual = hashlib.sha256(
        password_actual.encode()
    ).hexdigest()

    if (
        session.get("autorizado")
        and session.get("version_password") == version_actual
    ):
        return render_template("panel.html")

    session.clear()
    error = None

    if request.method == "POST":

        password = request.form.get("password", "")

        if hmac.compare_digest(
            password.encode(),
            password_actual.encode()
        ):
            session.clear()
            session["autorizado"] = True
            session["version_password"] = version_actual

            return redirect(url_for("inicio"))

        error = "Contraseña incorrecta"

    return render_template("login.html", error=error)

@app.route("/documentos")
def documentos():

    password_actual = os.environ["ACCESS_PASSWORD"]

    version_actual = hashlib.sha256(
        password_actual.encode()
    ).hexdigest()

    if (
        not session.get("autorizado")
        or session.get("version_password") != version_actual
    ):
        session.clear()
        return redirect(url_for("inicio"))

    return render_template("documentos.html")
@app.route("/datos")
def datos():

    password_actual = os.environ["ACCESS_PASSWORD"]

    version_actual = hashlib.sha256(
        password_actual.encode()
    ).hexdigest()

    if (
        not session.get("autorizado")
        or session.get("version_password") != version_actual
    ):
        session.clear()
        return redirect(url_for("inicio"))

    return render_template("datos.html")
@app.route("/formularios")
def formularios():

    password_actual = os.environ["ACCESS_PASSWORD"]

    version_actual = hashlib.sha256(
        password_actual.encode()
    ).hexdigest()

    if (
        not session.get("autorizado")
        or session.get("version_password") != version_actual
    ):
        session.clear()
        return redirect(url_for("inicio"))

    return render_template("formularios.html")
@app.route("/administracion")
def administracion():

    password_actual = os.environ["ACCESS_PASSWORD"]

    version_actual = hashlib.sha256(
        password_actual.encode()
    ).hexdigest()

    if (
        not session.get("autorizado")
        or session.get("version_password") != version_actual
    ):
        session.clear()
        return redirect(url_for("inicio"))

    return render_template("administracion.html")
@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run()
