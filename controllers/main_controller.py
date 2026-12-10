from flask import Blueprint, render_template

from models import workshop


main_bp = Blueprint("main", __name__)


@main_bp.get("/")
def index():
    return render_template(
        "index.html",
        days_until_christmas=workshop.days_until_christmas(),
        overview=workshop.overview(),
    )


@main_bp.get("/report")
def report():
    return render_template("report.html", report=workshop.report())
