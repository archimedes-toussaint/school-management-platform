from flask import render_template
from flask_login import login_required

from app.parent import parent_bp


@parent_bp.get("/")
@login_required
def dashboard():

    return render_template(
        "parent/dashboard.html"
    )