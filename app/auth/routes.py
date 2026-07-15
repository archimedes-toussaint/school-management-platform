from flask import Blueprint, render_template, request, redirect, url_for, flash

from . import auth_bp


@auth_bp.get("/login")
def login():

    return render_template("auth/login.html")


@auth_bp.post("/login")
def login_post():

    return "Authenticate User"


@auth_bp.get("/logout")
def logout():

    return redirect(url_for("auth.login"))


@auth_bp.get("/forgot-password")
def forgot_password():

    return render_template("auth/forgot_password.html")


@auth_bp.post("/forgot-password")
def forgot_password_post():

    return "Reset Password"


@auth_bp.get("/reset-password/<token>")
def reset_password(token):

    return render_template(
        "auth/reset_password.html",
        token=token
    )