# This code is setting up a Flask application with SQLAlchemy and cryptography libraries.
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from cryptography.fernet import Fernet

app = Flask(__name__)
app.config.from_pyfile('config.py')
db = SQLAlchemy(app)

# Debug: Check if SECRET_KEY is loaded correctly
print('SECRET_KEY:', app.config.get('SECRET_KEY'))
print('SECRET_KEY length:', len(app.config.get('SECRET_KEY', '')))

# Create cipher suite
cipher_suite = Fernet(app.config['SECRET_KEY'])
print('Cipher suite created successfully')

# Import routes
from app import routes
