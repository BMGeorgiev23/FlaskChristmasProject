from flask import Blueprint, flash, redirect, render_template, request, url_for

from models import workshop


children_bp = Blueprint("children", __name__)


@children_bp.get("/children")
def list_children():
    return render_template("children/list.html", children=workshop.children)


@children_bp.route("/children/new", methods=["GET", "POST"])
def new_child():
    form = request.form
    if request.method == "POST":
        try:
            workshop.add_child(
                form.get("name", ""),
                form.get("age", type=int),
                form.get("city", "").strip(),
            )
        except ValueError as error:
            flash(str(error), "error")
        except OSError:
            flash("Детето не беше записано. Опитайте отново.", "error")
        else:
            flash("Детето е добавено.", "success")
            return redirect(url_for("children.list_children"))

    return render_template("children/new.html", form=form)
