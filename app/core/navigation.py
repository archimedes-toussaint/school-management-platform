from flask_login import current_user

from app.services.system.menu_service import MenuService

menu_service = MenuService()


def inject_sidebar():

    if current_user.is_authenticated:

        return dict(
            sidebar=menu_service.get_sidebar(
                current_user.role_id
            )
        )

    return dict(sidebar=[])