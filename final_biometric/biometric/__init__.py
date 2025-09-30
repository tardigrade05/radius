from flask import Flask
from flask_sqlalchemy_lite import SQLAlchemy
from flask_login import LoginManager

app  = Flask(__name__)
app.config["SQLALCHEMY_ENGINES"] = {"default" :"sqlite:///data.db"}
app.config["SECRET_KEY"] = "KEY"


db = SQLAlchemy()
db.init_app(app)

login_manager = LoginManager(app)
login_manager.login_view = "login"

from biometric.views import app