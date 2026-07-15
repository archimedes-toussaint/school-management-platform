from app.services.base_service import BaseService
from app.repositories.assignment_repository import AssignmentRepository


class AssignmentService(BaseService):

    def __init__(self):
        super().__init__(AssignmentRepository())

    def published_assignments(self):
        return self.repository.published()