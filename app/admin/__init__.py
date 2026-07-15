from flask import Blueprint

admin_bp = Blueprint(
    "admin",
    __name__,
    url_prefix="/administrator",
    template_folder="templates"
)

from . import routes