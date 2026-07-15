from app.extensions import db


class BaseSeeder:

    def add(self, obj):
        db.session.add(obj)

    def commit(self):
        db.session.commit()

    def rollback(self):
        db.session.rollback()