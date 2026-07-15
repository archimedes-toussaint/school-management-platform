from flask import render_template

from . import admin_bp

from app.services import (
    student_service,
    teacher_service,
    assignment_service
)


@admin_bp.get("/")
def dashboard():

    return render_template(
        "admin/dashboard.html"
    )


@admin_bp.get("/students")
def students():

    students = student_service.get_all()

    return render_template(
        "admin/students.html",
        students=students
    )


@admin_bp.get("/teachers")
def teachers():

    teachers = teacher_service.get_all()

    return render_template(
        "admin/teachers.html",
        teachers=teachers
    )


@admin_bp.get("/assignments")
def assignments():

    assignments = assignment_service.get_all()

    return render_template(
        "admin/assignments.html",
        assignments=assignments
    )


@admin_bp.get("/settings")
def settings():

    return render_template(
        "admin/settings.html"
    )