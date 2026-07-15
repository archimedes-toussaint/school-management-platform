from flask import render_template

from . import parent_bp


@parent_bp.get("/")
def dashboard():

    return render_template(
        "parent/dashboard.html"
    )


@parent_bp.get("/children")
def children():

    return render_template(
        "parent/children.html"
    )


@parent_bp.get("/reports")
def reports():

    return render_template(
        "parent/reports.html"
    )


@parent_bp.get("/attendance")
def attendance():

    return render_template(
        "parent/attendance.html"
    )


@parent_bp.get("/fees")
def fees():

    return render_template(
        "parent/fees.html"
    )