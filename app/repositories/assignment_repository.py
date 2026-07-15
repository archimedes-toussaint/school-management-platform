from app.models.assessment.assignment import Assignment
from .base_repository import BaseRepository


class AssignmentRepository(BaseRepository):

    def __init__(self):
        super().__init__(Assignment)

    def published(self):
        return Assignment.query.filter_by(
            published=True
        ).all()