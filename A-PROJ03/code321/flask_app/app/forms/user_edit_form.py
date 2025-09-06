from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SelectField, BooleanField
from wtforms.validators import DataRequired, Email, Optional, Length
from app.models.role import Role

class UserEditForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=64)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    first_name = StringField('First Name', validators=[Optional(), Length(max=100)])
    last_name = StringField('Last Name', validators=[Optional(), Length(max=100)])
    roleid = SelectField('Role', coerce=int, validators=[DataRequired()])
    is_active = SelectField('Status', choices=[(True, 'Active'), (False, 'Inactive')], coerce=bool)
    password = PasswordField('Password', validators=[Optional(), Length(min=6)])
    
    def __init__(self, *args, **kwargs):
        super(UserEditForm, self).__init__(*args, **kwargs)
        self.roleid.choices = [(role.role_id, role.role_name) for role in Role.query.all()]