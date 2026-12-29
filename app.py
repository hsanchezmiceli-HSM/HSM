import os
import hmac

from flask import (
    Flask,
    render_template,
    request,
    session,
    redirect,
    url_for
)

app = Flask(__name__)

app.secret_key = os.environ["SECRET_KEY"]

app.config.update(
    SESSION_COOKIE_SECURE=True,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax"
)


@app.route("/", methods=["GET", "POST"])
def inicio():

    if session.get("autorizado"):
        return render_template("panel.html")

    error = None

    if request.method == "POST":

        password = request.form.get("password", "")
        password_correcta = os.environ["ACCESS_PASSWORD"]

        if hmac.compare_digest(
            password.encode(),
            password_correcta.encode()
        ):
            session.clear()
            session["autorizado"] = True

            return redirect(url_for("inicio"))

        error = "Contraseña incorrecta"

    return render_template("login.html", error=error)


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run()
