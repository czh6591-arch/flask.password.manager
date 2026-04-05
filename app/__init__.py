# This code is setting up a Flask application with SQLAlchemy and cryptography libraries.
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from cryptography.fernet import Fernet
from app.config import Config

app = Flask(__name__)
app.config.from_object(Config)
db = SQLAlchemy(app)
cipher_suite = Fernet(app.config['SECRET_KEY'].encode('utf-8'))

from app import routes
