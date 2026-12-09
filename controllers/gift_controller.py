from flask import Blueprint, render_template, request

from models import workshop


gifts_bp = Blueprint("gifts", __name__)


@gifts_bp.get("/gifts")
def list_gifts():
    category = request.args.get("category", "")
    return render_template(
        "gifts/list.html",
        gifts=workshop.gift_catalog(category),
        categories=workshop.gift_categories,
        selected_category=category,
    )
