from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from cryptography.fernet import Fernet

app = Flask(__name__)
app.config.from_pyfile('config.py')
db = SQLAlchemy(app)

secret_key = app.config.get('SECRET_KEY')
if secret_key:
    cipher_suite = Fernet(secret_key)
else:
    raise ValueError("SECRET_KEY is not configured properly")

from app import routes
