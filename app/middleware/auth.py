from functools import wraps

from flask import redirect, url_for
from flask_login import current_user


def authenticated(view):

    @wraps(view)
    def wrapper(*args, **kwargs):

        if not current_user.is_authenticated:

            return redirect(
                url_for("auth.login")
            )

        return view(*args, **kwargs)

    return wrapper