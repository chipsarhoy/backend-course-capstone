from flask import Blueprint

import controllers

attraction = Blueprint("attraction", __name__)

@attraction.route("/attraction", methods=["POST"])
def attraction_add():
    return controllers.attraction_add()

@attraction.route("/attractions/<land_id>", methods=["GET"])
def get_attractions_by_land(land_id):
    return controllers.get_attractions_by_land(land_id)

@attraction.route("/attractions/shortest-wait", methods=["GET"])
def get_attractions_by_shortest_wait():
    return controllers.get_attractions_by_shortest_wait()

@attraction.route("/attraction/<attraction_id>", methods=["PUT"])
def update_attraction_by_id(attraction_id):
    return controllers.update_attraction_by_id(attraction_id)

@attraction.route("/attraction/delete/<attraction_id>", methods=["DELETE"])
def delete_attraction_by_id(attraction_id):
    return controllers.delete_attraction_by_id(attraction_id)