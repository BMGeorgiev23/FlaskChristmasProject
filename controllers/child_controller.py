from flask import Blueprint, render_template

from models import workshop


children_bp = Blueprint("children", __name__)


@children_bp.get("/children")
def list_children():
    return render_template("children/list.html", children=workshop.children)
