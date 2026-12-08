from flask import jsonify, request

from db import db
from lib.authenticate import authenticate, authenticate_return_auth, authorization, unauthorized
from models.attraction import Attractions, attraction_schema, attractions_schema, attractions_by_land_schema
from util.reflection import populate_object

@authenticate_return_auth
def attraction_add(auth_info):
    if not authorization("land-manager", auth_info.user.role):
        return unauthorized()

    post_data = request.form if request.form else request.json

    new_attraction = Attractions.new_attraction_obj()

    populate_object(new_attraction, post_data)

    db.session.add(new_attraction)
    db.session.commit()

    return jsonify({"message": "attraction created", "result": attraction_schema.dump(new_attraction)}), 201

@authenticate
def get_attractions_by_land(land_id):
    attractions = db.session.query(Attractions).filter(Attractions.land_id == land_id).all()

    if not attractions:
        return jsonify({"message": "land does not exist"}), 404

    return jsonify({"message": "attractions found", "results": attractions_by_land_schema.dump(attractions)}), 200

@authenticate
def get_attractions_by_shortest_wait():
    attractions = db.session.query(Attractions).order_by(Attractions.wait_time).all()

    return jsonify({"message": "attractions found", "results": attractions_schema.dump(attractions)}), 200

@authenticate_return_auth
def update_attraction_by_id(attraction_id, auth_info):

    if not authorization("lead", auth_info.user.role):
        return unauthorized()

    attraction = db.session.query(Attractions).filter(Attractions.attraction_id == attraction_id).first()

    if not attraction:
        return jsonify({"message": "attraction does not exist"}), 404

    put_data = request.form if request.form else request.json

    populate_object(attraction, put_data)

    db.session.commit()

    return jsonify({"message": "attraction updated", "result": attraction_schema.dump(attraction)}), 200

@authenticate_return_auth
def delete_attraction_by_id(attraction_id, auth_info):
    if not authorization("land-manager", auth_info.user.role):
        return unauthorized()

    attraction = db.session.query(Attractions).filter(Attractions.attraction_id == attraction_id).first()

    if not attraction:
        return jsonify({"message": "attraction does not exist"}), 404

    try:
        db.session.delete(attraction)
        db.session.commit()
    except Exception:
        db.session.rollback()
        return jsonify({"message": "unable to delete attraction"}), 400

    return jsonify({"message": "attraction deleted"}), 200