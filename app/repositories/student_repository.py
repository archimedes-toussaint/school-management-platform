from app.models.academic.students import Student
from .base_repository import BaseRepository


class StudentRepository(BaseRepository):

    def __init__(self):
        super().__init__(Student)

    def get_by_admission_number(self, admission_number):
        return Student.query.filter_by(
            admission_number=admission_number
        ).first()

    def get_by_class(self, classroom_id):
        return Student.query.filter_by(
            classroom_id=classroom_id
        ).all()