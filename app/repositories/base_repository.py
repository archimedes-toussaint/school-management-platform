from app.extensions import db


class BaseRepository:

    def __init__(self, model):
        self.model = model

    def get_all(self):
        return self.model.query.all()

    def get_by_id(self, id):
        return self.model.query.get(id)

    def first(self, **filters):
        return self.model.query.filter_by(**filters).first()

    def filter(self, **filters):
        return self.model.query.filter_by(**filters).all()

    def create(self, **kwargs):
        obj = self.model(**kwargs)
        db.session.add(obj)
        db.session.commit()
        return obj

    def update(self, obj):
        db.session.add(obj)
        db.session.commit()
        return obj

    def delete(self, obj):
        db.session.delete(obj)
        db.session.commit()

    def exists(self, **filters):
        return self.model.query.filter_by(**filters).first() is not None