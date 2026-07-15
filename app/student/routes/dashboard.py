from flask import render_template
from flask_login import login_required

from app.teacher import teacher_bp


@teacher_bp.get("/")
@login_required
def dashboard():

    return render_template(
        "teacher/dashboard.html"
    )