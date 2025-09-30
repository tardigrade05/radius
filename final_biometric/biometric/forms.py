from flask_wtf import FlaskForm
from wtforms import StringField,PasswordField, SelectField,SubmitField
from wtforms.validators import EqualTo,Length,DataRequired,ValidationError
from biometric.models import User
from sqlalchemy import select
from biometric import db

class Register(FlaskForm):
    def validate_first_name(self, firstname):
        stmt = select(User).where(User.firstname == firstname.data)
        user = db.session.scalars(stmt).first()
        print("========")
        print(type(user))
        print("========")
        if user:
            raise ValidationError("Firstname already exist")
        
    def validate_last_name(self,lastname):
        stmt = select(User).where(User.lastname == lastname.data)
        user = db.session.scalars(stmt).first()
        if user:
            raise ValidationError("Lastname already exist")

    def validate_username(self,username):
        stmt = select(User).where(User.username == username.data)
        user = db.session.scalars(stmt).first()
        if user:
            raise ValidationError("Username already exist")
        
    def validate_password(self,password):
        stmt = select(User).where(User.password == password.data)
        user = db.session.scalars(stmt).first()
        if user:
            raise ValidationError("Password already exist")

    first_name = StringField(label="Firstname",validators=[Length(min=4,max=15),DataRequired()],)
    last_name = StringField(label="Lastname",validators=[Length(min=4,max=15),DataRequired()])
    gender = SelectField(label="Gender",choices=["male","female"],validators=[DataRequired()])
    username = StringField(label="Username",validators=[Length(min=4,max=10),DataRequired()])
    password = PasswordField(label="Enter Password",validators=[Length(min=5),DataRequired()])
    confirm_password = PasswordField(label="Confirm Password",validators=[EqualTo('password')])
    register_submit = SubmitField(label="Register")

class Login(FlaskForm):
    username = StringField(label="Username",validators=[Length(min=4,max=10),DataRequired()])
    password = PasswordField(label="Password",validators=[DataRequired()])
    login_submit = SubmitField(label="Login")

class TimeInOut(FlaskForm):
    timeIn = SubmitField(label="Time-in",id="in")
    timeOut = SubmitField(label="Time-out",id="out")

