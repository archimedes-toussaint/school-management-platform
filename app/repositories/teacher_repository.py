from app.models.academic.teacher import Teacher
from .base_repository import BaseRepository


class TeacherRepository(BaseRepository):

    def __init__(self):
        super().__init__(Teacher)

    def get_by_employee_number(self, employee_number):
        return Teacher.query.filter_by(
            employee_number=employee_number
        ).first()