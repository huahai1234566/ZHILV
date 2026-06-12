import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    VOLC_API_KEY = os.getenv('VOLC_API_KEY', '')
    VOLC_API_SECRET = os.getenv('VOLC_API_SECRET', '')
    QWEN_API_KEY = os.getenv('QWEN_API_KEY', '')
    FLASK_ENV = os.getenv('FLASK_ENV', 'production')
    FLASK_DEBUG = os.getenv('FLASK_DEBUG', 'False') == 'True'
    SECRET_KEY = os.getenv('SECRET_KEY', 'feiyi-heritage-secret-key-2024')
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///feiyi.db')
