from flask import Blueprint, flash, redirect, render_template, request, url_for

from models import workshop


gifts_bp = Blueprint("gifts", __name__)

GIFT_DETAIL_FIELDS = {
    "Играчка": ("min_age", int),
    "Книга": ("pages", int),
    "Сладкиш": ("weight_g", float),
}


@gifts_bp.get("/gifts")
def list_gifts():
    category = request.args.get("category", "")
    return render_template(
        "gifts/list.html",
        gifts=workshop.gift_catalog(category),
        categories=workshop.gift_categories,
        selected_category=category,
    )


@gifts_bp.route("/gifts/new", methods=["GET", "POST"])
def new_gift():
    form = request.form
    if request.method == "POST":
        category = form.get("category", "")
        details = {}
        if category in GIFT_DETAIL_FIELDS:
            field_name, field_type = GIFT_DETAIL_FIELDS[category]
            details[field_name] = form.get(field_name, type=field_type)

        try:
            workshop.add_gift(
                category,
                form.get("name", ""),
                form.get("price", type=float),
                **details,
            )
        except ValueError as error:
            flash(str(error), "error")
        except OSError:
            flash("Подаръкът не беше записан. Опитайте отново.", "error")
        else:
            flash("Подаръкът е добавен.", "success")
            return redirect(url_for("gifts.list_gifts"))

    return render_template(
        "gifts/new.html", form=form, categories=workshop.gift_categories
    )
