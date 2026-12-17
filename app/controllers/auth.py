import logging
logger = logging.getLogger(__name__)

from flask import Blueprint, request, jsonify, render_template
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token
from app.repositories.user_repo import UserRepository

auth_bp = Blueprint('auth', __name__)

@auth_bp.get('/login')
def login_page():
    return render_template('login.html')

@auth_bp.post('/api/auth/login')
def api_login():
    data = request.get_json()
    user = UserRepository.get_by_email(data.get('email', ''))
    if not user or not check_password_hash(user.password_hash, data.get('password', '')):
        return jsonify(msg='Invalid credentials'), 401
    token = create_access_token(
        identity=str(user.id),
        additional_claims={'role': user.role}
    )
    return jsonify(access_token=token), 200

@auth_bp.post('/api/auth/register')
def api_register():
    data = request.get_json()
    if UserRepository.get_by_email(data['email']):
        return jsonify(msg='Email exists'), 400
    user = UserRepository.create(
        data['email'],
        generate_password_hash(data['password']),
        role=data.get('role', 'user')
    )
    return jsonify(id=user.id, email=user.email), 201

@auth_bp.get('/register')
def register_page():
    return render_template('register.html')