from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, login_required

from . import db
from .models import User

auth = Blueprint('auth', __name__)


@auth.route('/login', methods=['POST'])
def login():
    data = request.get_json() or request.form
    email = data.get('email')
    password = data.get('password')
    if not email or not password:
        return jsonify({'error': 'email and password are required'}), 400

    user = User.query.filter_by(email=email).first()
    if not user or not user.password:
        return jsonify({'error': 'invalid credentials'}), 401

    if not check_password_hash(user.password, password):
        return jsonify({'error': 'invalid credentials'}), 401

    login_user(user)
    return jsonify({'message': 'logged in', 'user': user.to_dict()}), 200


@auth.route('/logout', methods=['GET'])
@login_required
def logout():
    logout_user()
    return jsonify({'message': 'logged out'}), 200


@auth.route('/signup', methods=['POST'])
def sign_up():
    data = request.get_json() or request.form
    email = data.get('email')
    password = data.get('password')
    username = data.get('username')
    if not email or not password:
        return jsonify({'error': 'email and password are required'}), 400

    if User.query.filter_by(email=email).first():
        return jsonify({'error': 'email already registered'}), 400

    hashed = generate_password_hash(password, method='pbkdf2:sha256')
    user = User(email=email, username=username, password=hashed)
    db.session.add(user)
    db.session.commit()

    login_user(user)
    return jsonify({'message': 'user created', 'user': user.to_dict()}), 201


