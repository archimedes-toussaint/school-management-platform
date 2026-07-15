from app.repositories.system.menu_repository import MenuRepository


class MenuService:

    def __init__(self):

        self.repository = MenuRepository()

    def get_sidebar(self, role_id):

        return self.repository.sidebar(role_id)