from flask import Blueprint

import controllers

users = Blueprint("users", __name__)

@users.route("/user", methods=["POST"])
def add_user():
    return controllers.user_add()

@users.route("/users", methods=["GET"])
def get_all_users():
    return controllers.get_all_users()

@users.route("/user/<user_id>", methods=["GET"])
def get_user_by_id(user_id):
    return controllers.get_user_by_id(user_id)

@users.route("/user/<user_id>", methods=["PUT"])
def update_user_by_id(user_id):
    return controllers.update_user_by_id(user_id)

@users.route("/user/delete/<user_id>", methods=["DELETE"])
def delete_user_by_id(user_id):
    return controllers.delete_user_by_id(user_id)