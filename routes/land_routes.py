from flask import Blueprint

import controllers

land = Blueprint("land", __name__)

@land.route("/land", methods=["POST"])
def land_add():
    return controllers.land_add()

@land.route("/land/character", methods=["POST"])
def add_character_to_land():
    return controllers.add_character_to_land()

@land.route("/lands/<park_id>", methods=["GET"])
def get_lands_by_park(park_id):
    return controllers.get_lands_by_park(park_id)

@land.route("/land/<land_id>", methods=["GET"])
def get_land_by_id(land_id):
    return controllers.get_land_by_id(land_id)

@land.route("/land/<land_id>", methods=["PUT"])
def update_land_by_id(land_id):
    return controllers.update_land_by_id(land_id)

@land.route("/land/delete/<land_id>", methods=["DELETE"])
def delete_land_by_id(land_id):
    return controllers.delete_land_by_id(land_id)