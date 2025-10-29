from flask import render_template, Blueprint

bp = Blueprint("auth", __name__, url_prefix="/auth", template_folder="../templates")


@bp.route("/login", methods=["GET"])
def login():
    return render_template("auth/login.html")


@bp.route("/login", methods=["POST"])
def loginpost():
    pass
