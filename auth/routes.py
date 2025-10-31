from flask import render_template, url_for, redirect, Blueprint, request
from mvc.extensions import session
from mvc.models.user import User


bp = Blueprint("auth", __name__, url_prefix="/auth",
               template_folder="../templates")


@bp.route("/login", methods=["GET"])
def login():
    return render_template("auth/login.html")


@bp.route("/login", methods=["POST"])
def loginpost():
    nome = request.form.get("nome")
    email = request.form.get("email")
    senha = request.form.get("senha")

    user_data = session.execute(
        session.select(User).filter_by(email=email)
    ).scalar_one_or_none

    if user_data:
        return redirect(url_for("index"))
