from flask import jsonify, request
from flask_bcrypt import generate_password_hash

from db import db
from lib.authenticate import authenticate_return_auth, authorization, unauthorized
from models.user import Users, user_schema, users_schema
from util.reflection import populate_object

def user_add():
    post_data = request.form if request.form else request.json

    check = db.session.query(Users).filter(Users.email == post_data.get("email")).first()

    if check:
        return jsonify({"message": "user with this email already exists"}), 400

    new_user = Users.new_user_obj()

    populate_object(new_user, post_data)

    new_user.password = generate_password_hash(new_user.password).decode("utf8")

    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "user created", "result": user_schema.dump(new_user)}), 201

@authenticate_return_auth
def get_all_users(auth_info):
    if not authorization("lead", auth_info.user.role):
        return unauthorized()
    
    users = db.session.query(Users).all()

    return jsonify({"message": "users found", "results": users_schema.dump(users)}), 200

@authenticate_return_auth
def get_user_by_id(user_id, auth_info):
    user = db.session.query(Users).filter(Users.user_id == user_id).first()

    if not user:
        return jsonify({"message": "user does not exist"}), 404

    if not authorization("lead", auth_info.user.role):
        return unauthorized()

    return jsonify({"message": "user found", "result": user_schema.dump(user)}), 200

@authenticate_return_auth
def update_user_by_id(user_id, auth_info):
    user = db.session.query(Users).filter(Users.user_id == user_id).first()

    if not user:
        return jsonify({"message": "user does not exist"}), 404

    if not authorization("manager", auth_info.user.role) and user.user_id != auth_info.user.user_id:    
        return unauthorized()       
    
    put_data = request.form if request.form else request.json

    populate_object(user, put_data)

    db.session.commit()

    return jsonify({"message": "user updated", "result": user_schema.dump(user)}), 200

@authenticate_return_auth
def delete_user_by_id(user_id, auth_info):
    if not authorization("manager", auth_info.user.role):
        return unauthorized()

    user = db.session.query(Users).filter(Users.user_id == user_id).first()

    if not user:
        return jsonify({"message": "user does not exist"}), 404

    try:
        db.session.delete(user)
        db.session.commit()
    except Exception:
        db.session.rollback()
        return jsonify({"message": "unable to delete user"}), 400

    return jsonify({"message": "user deleted"}), 200