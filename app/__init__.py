# This code is setting up a Flask application with SQLAlchemy and cryptography libraries.
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from cryptography.fernet import Fernet
import os

app = Flask(__name__)
app.config.from_pyfile('config.py')
db = SQLAlchemy(app)

# Validate and initialize cipher suite
secret_key = app.config.get('SECRET_KEY')
if not secret_key:
    raise ValueError("SECRET_KEY is not set in .env file")

try:
    cipher_suite = Fernet(secret_key)
except Exception as e:
    raise ValueError(f"Invalid SECRET_KEY: {str(e)}")

from app import routes
