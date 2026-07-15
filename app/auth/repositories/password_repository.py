from app.models.authentication.password_reset import PasswordReset


class PasswordRepository:

    @staticmethod
    def find_by_token(token):

        return PasswordReset.query.filter_by(
            token=token,
            used=False
        ).first()

    @staticmethod
    def save(reset):

        from app.extensions import db

        db.session.add(reset)

        db.session.commit()

    @staticmethod
    def update(reset):

        from app.extensions import db

        db.session.add(reset)

        db.session.commit() 