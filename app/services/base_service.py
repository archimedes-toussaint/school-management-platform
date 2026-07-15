class BaseService:

    def __init__(self, repository):
        self.repository = repository

    def get_all(self):
        return self.repository.get_all()

    def get(self, id):
        return self.repository.get_by_id(id)

    def create(self, **kwargs):
        return self.repository.create(**kwargs)

    def update(self, obj):
        return self.repository.update(obj)

    def delete(self, obj):
        return self.repository.delete(obj)