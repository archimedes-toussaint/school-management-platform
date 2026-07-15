from functools import wraps

from flask import abort
from flask_login import current_user


def permission_required(permission_code):

    def decorator(function):

        @wraps(function)
        def wrapper(*args, **kwargs):

            if current_user.has_permission(permission_code):

                return function(*args, **kwargs)

            abort(403)

        return wrapper

    return decorator