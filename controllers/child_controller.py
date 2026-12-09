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


@children_bp.route("/children/<int:child_id>/letter", methods=["GET", "POST"])
def letter(child_id):
    child = workshop.find_child(child_id)
    if child is None:
        abort(404)

    selected_ids = None
    if request.method == "POST":
        raw_ids = request.form.getlist("gift_ids")
        selected_ids = request.form.getlist("gift_ids", type=int)
        try:
            if len(selected_ids) != len(raw_ids):
                raise ValueError("Изберете подаръци от каталога.")
            workshop.write_letter(child_id, selected_ids)
        except ValueError as error:
            flash(str(error), "error")
        except OSError:
            flash("Писмото не беше записано. Опитайте отново.", "error")
        else:
            flash("Писмото е записано.", "success")
            return redirect(url_for("children.detail", child_id=child_id))

    return render_template(
        "children/letter.html",
        child=child,
        choices=workshop.letter_choices(child, selected_ids),
    )
