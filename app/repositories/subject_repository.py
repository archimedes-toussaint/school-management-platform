from app.models.academic.subject import Subject
from .base_repository import BaseRepository


class SubjectRepository(BaseRepository):

    def __init__(self):
        super().__init__(Subject)