from flask import redirect, url_for
from flask_login import current_user, login_required


@login_required
def redirect_user():

    role_codes = [
        user_role.role.code
        for user_role in current_user.user_roles
        if user_role.active
    ]

    if "SUPER_ADMIN" in role_codes:
        return redirect(url_for("admin.dashboard"))

    if "ADMIN" in role_codes:
        return redirect(url_for("admin.dashboard"))

    if "HEAD_TEACHER" in role_codes:
        return redirect(url_for("teacher.dashboard"))

    if "CLASS_TEACHER" in role_codes:
        return redirect(url_for("teacher.dashboard"))

    if "TEACHER" in role_codes:
        return redirect(url_for("teacher.dashboard"))

    if "STUDENT" in role_codes:
        return redirect(url_for("student.dashboard"))

    if "PARENT" in role_codes:
        return redirect(url_for("parent.dashboard"))

    return redirect(url_for("auth.login"))