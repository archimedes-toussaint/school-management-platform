from flask import render_template

from . import teacher_bp

from app.services import teacher_service


@teacher_bp.get("/")
def dashboard():

    return render_template(
        "teacher/dashboard.html"
    )


@teacher_bp.get("/profile/<teacher_id>")
def profile(teacher_id):

    teacher = teacher_service.get(teacher_id)

    return render_template(
        "teacher/profile.html",
        teacher=teacher
    )


@teacher_bp.get("/classes")
def classes():

    return render_template(
        "teacher/classes.html"
    )


@teacher_bp.get("/subjects")
def subjects():

    return render_template(
        "teacher/subjects.html"
    )


@teacher_bp.get("/assignments")
def assignments():

    return render_template(
        "teacher/assignments.html"
    )


@teacher_bp.get("/quizzes")
def quizzes():

    return render_template(
        "teacher/quizzes.html"
    )


@teacher_bp.get("/gradebook")
def gradebook():

    return render_template(
        "teacher/gradebook.html"
    )