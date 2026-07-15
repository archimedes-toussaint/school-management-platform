from flask_login import login_user, logout_user


class SessionService:

    @staticmethod
    def login(user, remember=False):

        login_user(
            user,
            remember=remember
        )

    @staticmethod
    def logout():

        logout_user()