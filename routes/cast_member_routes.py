from flask import Blueprint

import controllers

cast_member = Blueprint("cast_member", __name__)

@cast_member.route("/cast-member", methods=["POST"])
def cast_member_add():
    return controllers.cast_member_add()

@cast_member.route("/cast-members", methods=["GET"])
def get_all_cast_members():
    return controllers.get_all_cast_members()

@cast_member.route("/cast-members/<park_id>", methods=["GET"])
def get_cast_members_by_park(park_id):
    return controllers.get_cast_members_by_park(park_id)

@cast_member.route("/cast-member/<cast_id>", methods=["GET"])
def get_cast_member_by_id(cast_id):
    return controllers.get_cast_member_by_id(cast_id)

@cast_member.route('/cast-members/seniority', methods=["GET"])
def get_cast_members_by_seniority():
    return controllers.get_cast_members_by_seniority()

@cast_member.route('/cast-member/<cast_id>', methods=["PUT"])
def update_cast_member_by_id(cast_id):
    return controllers.update_cast_member_by_id(cast_id)

@cast_member.route("/cast-member/delete/<cast_id>", methods=["DELETE"])
def delete_cast_member_by_id(cast_id):
    return controllers.delete_cast_member_by_id(cast_id)