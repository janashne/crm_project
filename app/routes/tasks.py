from flask import Blueprint
from app.routes.auth import login_required, admin_required

tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.route('/profile')
@login_required
def profile():
    return "Ваш личный кабинет"

@tasks_bp.route('/admin')
@admin_required
def admin_panel():
    return "Панель администратора"