from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager # Import the login manager
import os

db = SQLAlchemy()
login_manager = LoginManager() # Create the login manager
login_manager.login_view = 'auth.login' # Tell Flask where to send people if they try to access a protected page without logging in

def create_app():
    app = Flask(__name__)
    
    app.config['SECRET_KEY'] = 'super-secret-key-change-this-later'
    
    basedir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'cybermirror.db')
    
    # Initialize the database and login manager with the app
    db.init_app(app)
    login_manager.init_app(app)

    from app.models import User

    from app.routes.auth import auth
    app.register_blueprint(auth)

    return app
