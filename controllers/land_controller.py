from flask import jsonify, request

from db import db
from lib.authenticate import authenticate, authenticate_return_auth, authorization, unauthorized
from models.character import Characters
from models.character_land_xref import CharactersLandsXref, character_land_schema
from models.land import Lands, land_schema, lands_schema
from util.reflection import populate_object

@authenticate_return_auth
def land_add(auth_info):

    if not authorization("land-manager", auth_info.user.role):
        return unauthorized()

    post_data = request.form if request.form else request.json

    new_land = Lands.new_land_obj()

    populate_object(new_land, post_data)

    db.session.add(new_land)
    db.session.commit()

    return jsonify({"message": "land created", "result": land_schema.dump(new_land)}), 201


@authenticate_return_auth
def add_character_to_land(auth_info):
    if not authorization("land-manager", auth_info.user.role):
        return unauthorized()

    post_data = request.form if request.form else request.json
    land_id = post_data.get("land_id")
    character_id = post_data.get("character_id")

    land = db.session.query(Lands).filter(Lands.land_id == land_id).first()

    if not land:
        return jsonify({"message": "land does not exist"}), 404

    character = db.session.query(Characters).filter(Characters.character_id == character_id).first()

    if not character:
        return jsonify({"message": "character does not exist"}), 404

    new_xref = CharactersLandsXref.new_character_land_obj()

    populate_object(new_xref, post_data)

    db.session.add(new_xref)
    db.session.commit()

    return jsonify({"message": "character added to land", "result": character_land_schema.dump(new_xref)}), 201

@authenticate
def get_lands_by_park(park_id):

    lands = db.session.query(Lands).filter(Lands.park_id == park_id).all()

    if not lands:
        return jsonify({"message": "park does not exist"}), 404

    return jsonify({"message": "lands found", "results": lands_schema.dump(lands)}), 200

@authenticate
def get_land_by_id(land_id):
    land = db.session.query(Lands).filter(Lands.land_id == land_id).first()

    if not land:
        return jsonify({"message": "land does not exist"}), 404

    return jsonify({"message": "land found", "result": land_schema.dump(land)}), 200

@authenticate_return_auth
def update_land_by_id(land_id, auth_info):

    if not authorization("land-manager", auth_info.user.role):
        return unauthorized()

    land = db.session.query(Lands).filter(Lands.land_id == land_id).first()

    if not land:
        return jsonify({"message": "land does not exist"}), 404

    put_data = request.form if request.form else request.json

    populate_object(land, put_data)

    db.session.commit()

    return jsonify({"message": "land updated", "result": land_schema.dump(land)}), 200

@authenticate_return_auth
def delete_land_by_id(land_id, auth_info):

    if not authorization("general-manager", auth_info.user.role):
        return unauthorized()

    land = db.session.query(Lands).filter(Lands.land_id == land_id).first()

    if not land:
        return jsonify({"message": "land does not exist"}), 404

    try:
        db.session.delete(land)
        db.session.commit()
    except Exception:
        db.session.rollback()
        return jsonify({"message": "unable to delete land"}), 400

    return jsonify({"message": "land deleted"}), 200