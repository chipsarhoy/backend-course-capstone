from flask import Blueprint

import controllers

park = Blueprint("park", __name__)

@park.route('/park', methods=["POST"])
def park_add():
    return controllers.park_add()

@park.route("/park/cast-member", methods=["POST"])
def assign_cast_member_to_park():
    return controllers.assign_cast_member_to_park()

@park.route("/parks", methods=["GET"])
def get_all_parks():
    return controllers.get_all_parks()

@park.route("/park/<park_id>", methods=["GET"])
def get_park_by_id(park_id):
    return controllers.get_park_by_id(park_id)

@park.route("/park/<park_id>", methods=["PUT"])
def update_park_by_id(park_id):
    return controllers.update_park_by_id(park_id)

@park.route("/park/delete/<park_id>", methods=["DELETE"])
def delete_park_by_id(park_id):
    return controllers.delete_park_by_id(park_id)