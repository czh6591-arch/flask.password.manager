import os
from dotenv import load_dotenv

# Get the absolute path to the project root directory
base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

# Load the .env file from the project root directory
try:
    load_dotenv(os.path.join(base_dir, '.env'))
except Exception as e:
    print(f"Error loading .env file: {e}")

# Access the variables
SECRET_KEY = os.getenv("SECRET_KEY")
SQLALCHEMY_DATABASE_URI = os.getenv("SQLALCHEMY_DATABASE_URI")

# Now you can use SECRET_KEY and SQLALCHEMY_DATABASE_URI in your application
