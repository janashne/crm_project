from flask import Blueprint, jsonify, render_template
from flask_jwt_extended import jwt_required, get_jwt
from app.repositories.user_repo import UserRepository

admin_bp = Blueprint('admin', __name__)


@admin_bp.get('/admin')
def panel():
    return render_template('admin.html')


@admin_bp.get('/api/admin/users')
@jwt_required()
def list_users():
    claims = get_jwt()
    if claims.get('role') != 'admin':
        return jsonify(msg='Forbidden'), 403
    users = UserRepository.all()
    return jsonify([{'id': u.id, 'email': u.email, 'role': u.role} for u in users])