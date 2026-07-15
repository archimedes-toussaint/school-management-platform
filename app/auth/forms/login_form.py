from flask_wtf import FlaskForm
from wtforms import BooleanField, PasswordField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, Length


class LoginForm(FlaskForm):

    email = StringField(
        "Email Address",
        validators=[
            DataRequired(),
            Email(),
            Length(max=255)
        ],
        render_kw={
            "placeholder": "Enter your email address",
            "autocomplete": "email"
        }
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(min=8, max=255)
        ],
        render_kw={
            "placeholder": "Enter your password",
            "autocomplete": "current-password"
        }
    )

    remember_me = BooleanField("Remember Me")

    submit = SubmitField("Sign In")