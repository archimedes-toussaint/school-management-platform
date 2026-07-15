from app.services.base_service import BaseService
from app.repositories.teacher_repository import TeacherRepository


class TeacherService(BaseService):

    def __init__(self):
        super().__init__(TeacherRepository())