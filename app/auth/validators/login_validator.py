from app.auth.forms.login_form import LoginForm


class LoginValidator:

    @staticmethod
    def validate():

        form = LoginForm()

        if form.validate_on_submit():

            return True, form

        return False, form