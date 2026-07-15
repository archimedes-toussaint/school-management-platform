from flask import redirect, url_for
from flask_login import login_required

from app.auth import auth_bp
from app.auth.services.session_service import SessionService


@auth_bp.get("/logout")
@login_required
def logout():

    SessionService.logout()

    return redirect(url_for("auth.login"))