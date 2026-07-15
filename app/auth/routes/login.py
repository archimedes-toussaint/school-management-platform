from flask import flash, redirect, render_template, request, url_for
from flask_login import current_user
from user_agents import parse

from app.auth import auth_bp
from app.auth.forms.login_form import LoginForm
from app.auth.services import auth_service


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("admin.dashboard"))

    form = LoginForm()

    if form.validate_on_submit():

        user_agent = parse(request.headers.get("User-Agent"))

        ip_address = request.remote_addr

        browser = (
            f"{user_agent.browser.family} "
            f"{user_agent.browser.version_string}"
        )

        operating_system = (
            f"{user_agent.os.family} "
            f"{user_agent.os.version_string}"
        )

        user, error = auth_service.authenticate(
            email=form.email.data,
            password=form.password.data,
            remember=form.remember_me.data,
            ip_address=ip_address,
            browser=browser,
            operating_system=operating_system
        )

        if user:
            return redirect(url_for("auth.redirect_user"))

        if error:
            flash(error, "danger")

    return render_template("auth/login.html", form=form)