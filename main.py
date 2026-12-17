import logging
import os
import sys
import threading
import webbrowser

from dotenv import load_dotenv
load_dotenv()
from flask import Flask
from app.extensions import db, jwt
from app.config import Config
from app.controllers.auth import auth_bp
from app.controllers.tasks import tasks_bp
from app.controllers.admin import admin_bp
from app.controllers.ai import ai_bp

def resource_path(rel: str) -> str:
    base = getattr(sys, '_MEIPASS', os.path.abspath(os.path.dirname(__file__)))
    return os.path.join(base, rel)

logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(message)s',
)

def create_app():
    app = Flask(
        __name__,
        template_folder=resource_path('app/templates'),
        static_folder=resource_path('app/static'),
    )
    app.config.from_object(Config)
    db.init_app(app)        # ← ОБЯЗАТЕЛЬНО
    jwt.init_app(app)

    app.register_blueprint(auth_bp)
    app.register_blueprint(tasks_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(ai_bp)

    with app.app_context():
        db.create_all()
    return app

app = create_app()

def open_browser():
    webbrowser.open('http://127.0.0.1:5000')

if __name__ == '__main__':
    threading.Timer(1.5, open_browser).start()
    app.run(debug=False, port=5000)