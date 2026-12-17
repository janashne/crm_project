import os
import sys

def get_base_dir() -> str:
    if getattr(sys, 'frozen', False):
        # запущено как .exe
        return os.path.dirname(sys.executable)
    # запущено как обычный python-скрипт
    return os.path.abspath(os.path.dirname(__file__))

class Config:
    BASE_DIR = get_base_dir()
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(BASE_DIR, 'crm.db')}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "dev-secret-change-me")
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-change-me")