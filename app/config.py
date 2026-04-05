import os
from dotenv import load_dotenv

# 获取项目根目录
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)

# 加载 .env 文件
env_path = os.path.join(project_root, '.env')
try:
    load_dotenv(env_path)
except Exception as e:
    print(f"Error loading .env file: {e}")

# Access the variables
SECRET_KEY = os.getenv("SECRET_KEY")
SQLALCHEMY_DATABASE_URI = os.getenv("SQLALCHEMY_DATABASE_URI")

# Now you can use SECRET_KEY and SQLALCHEMY_DATABASE_URI in your application

# 配置 Flask
class Config:
    SECRET_KEY = SECRET_KEY
    SQLALCHEMY_DATABASE_URI = SQLALCHEMY_DATABASE_URI
    SQLALCHEMY_TRACK_MODIFICATIONS = False
