from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.repositories.task_repo import TaskRepository
from app.services.llm import get_advice

ai_bp = Blueprint('ai', __name__)

@ai_bp.post('/api/ai/advice')
@jwt_required()
def advice():
    try:
        uid = int(get_jwt_identity())
        tasks = [t for t in TaskRepository.list_for_user(uid) if t.status == 'in_progress']
        data = [{'title': t.title, 'status': t.status} for t in tasks]
        return jsonify(advice=get_advice(data))
    except Exception as e:
        import traceback
        return jsonify(advice=f"Ошибка: {type(e).__name__}: {e}"), 200