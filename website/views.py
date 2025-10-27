from flask import Blueprint, jsonify, request

from .models import User
from . import db

views = Blueprint('views', __name__)


@views.route('/users', methods=['GET'])
def users():
    users = User.query.all()
    users_list = [u.to_dict() for u in users]
    return jsonify(users_list)


@views.route('/users/<int:user_id>', methods=['GET'])
def get_user_by_id(user_id: int):
    """Get a single user by ID with their followers and following."""
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "user not found"}), 404
    return jsonify(user.to_dict()), 200


@views.route('/users/<int:user_id>/follow/<int:target_id>', methods=['POST'])
def follow(user_id: int, target_id: int):

    user = User.query.get(user_id)
    target = User.query.get(target_id)
    if not user or not target:
        return jsonify({"error": "user not found"}), 404

    if target in user.followed.all():
        return jsonify({"message": "already following", "user": user.to_dict()}), 200

    user.followed.append(target)
    db.session.commit()
    return jsonify({"message": "followed", "user": user.to_dict()}), 200


@views.route('/users/<int:user_id>/unfollow/<int:target_id>', methods=['POST'])
def unfollow(user_id: int, target_id: int):
 
    user = User.query.get(user_id)
    target = User.query.get(target_id)
    if not user or not target:
        return jsonify({"error": "user not found"}), 404

    if target not in user.followed.all():
        return jsonify({"message": "not following", "user": user.to_dict()}), 200

    user.followed.remove(target)
    db.session.commit()
    return jsonify({"message": "unfollowed", "user": user.to_dict()}), 200

