import re
from flask_wtf import FlaskForm
from wtforms import PasswordField, SubmitField
from wtforms.validators import DataRequired, EqualTo, Length, ValidationError

def validate_password_strength(form, field):
    """Custom validator to enforce strong password rules."""
    value = field.data
    
    if not re.search(r"[A-Z]", value):
        raise ValidationError("Password must contain at least one uppercase letter.")
        
    if not re.search(r"[a-z]", value):
        raise ValidationError("Password must contain at least one lowercase letter.")
        
    if not re.search(r"\d", value):
        raise ValidationError("Password must contain at least one number.")

class ResetPasswordForm(FlaskForm):
    password = PasswordField(
        "New Password", 
        validators=[
            DataRequired(), 
            Length(min=8, message="Password must be at least 8 characters."), 
            validate_password_strength
        ]
    )
    
    confirm_password = PasswordField(
        "Confirm Password", 
        validators=[
            DataRequired(), 
            EqualTo("password", message="Passwords must match.")
        ]
    )
    
    submit = SubmitField("Reset Password")
