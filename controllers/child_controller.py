from flask import (
    Blueprint, abort, flash, redirect, render_template, request, url_for
)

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


@children_bp.get("/children/<int:child_id>")
def detail(child_id):
    child = workshop.find_child(child_id)
    if child is None:
        abort(404)
    return render_template("children/detail.html", child=child)


@children_bp.post("/children/<int:child_id>/deed")
def deed(child_id):
    try:
        child = workshop.record_deed(child_id, request.form.get("type"))
    except ValueError as error:
        flash(str(error), "error")
    except OSError:
        flash("Делото не беше записано. Опитайте отново.", "error")
    else:
        if child is None:
            abort(404)

    return redirect(url_for("children.detail", child_id=child_id))
