from flask import Blueprint, request, jsonify, render_template
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.repositories.task_repo import TaskRepository
from app.services.notifications import notify_task_status

tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.get('/')
def dashboard():
    return render_template('dashboard.html')

@tasks_bp.get('/api/tasks')
@jwt_required()
def list_tasks():
    uid = int(get_jwt_identity())
    tasks = TaskRepository.list_for_user(uid)
    return jsonify([{'id': t.id, 'title': t.title, 'status': t.status} for t in tasks])

@tasks_bp.post('/api/tasks')
@jwt_required()
def create_task():
    uid = int(get_jwt_identity())
    d = request.get_json()
    t = TaskRepository.create(d['title'], d.get('status', 'todo'), uid, d['project_id'])
    return jsonify(id=t.id, title=t.title, status=t.status), 201

@tasks_bp.put('/api/tasks/<int:task_id>/status')
@jwt_required()
def update_status(task_id):
    d = request.get_json()
    t = TaskRepository.update_status(task_id, d['status'])
    if not t:
        return jsonify(msg='Not found'), 404
    notify_task_status(t.id, t.status)   # фон, не блокирует
    return jsonify(id=t.id, status=t.status)