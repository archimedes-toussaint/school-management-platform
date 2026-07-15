from app.services.base_service import BaseService
from app.repositories.student_repository import StudentRepository


class StudentService(BaseService):

    def __init__(self):
        super().__init__(StudentRepository())

    def admission_exists(self, admission_number):
        return self.repository.exists(
            admission_number=admission_number
        )

    def class_students(self, classroom_id):
        return self.repository.get_by_class(
            classroom_id
        )