from flask import jsonify, request

from db import db
from lib.authenticate import authenticate_return_auth, authenticate, authorization, unauthorized
from models.character import Characters, character_schema, characters_schema
from models.character_land_xref import CharactersLandsXref, character_land_schema, characters_lands_schema
from util.reflection import populate_object

@authenticate_return_auth
def character_add(auth_info):
    if not authorization("land-manager", auth_info.user.role):
        return unauthorized()

    post_data = request.form if request.form else request.json

    new_character = Characters.new_character_obj()

    populate_object(new_character, post_data)

    db.session.add(new_character)
    db.session.commit()

    return jsonify({"message": "character created", "result": character_schema.dump(new_character)}), 201

@authenticate_return_auth
def character_take_break(land_id, character_id, auth_info):
    if not authorization("lead", auth_info.user.role):
        return unauthorized()

    character = db.session.query(CharactersLandsXref).filter(CharactersLandsXref.character_id == character_id, CharactersLandsXref.land_id == land_id).first()

    if not character:
        return jsonify({"message": "character either doesn't exist or doesn't belong to this land"}), 404

    character.on_break = not character.on_break

    db.session.commit()

    return jsonify({"message": "character updated", "result": character_land_schema.dump(character)}), 200


@authenticate
def get_all_characters(): 
    characters = db.session.query(Characters).all()

    return jsonify({"message": "characters found", "results": characters_schema.dump(characters)}), 200

@authenticate
def get_character_by_id(character_id):
    character = db.session.query(Characters).filter(Characters.character_id == character_id).first()

    if not character:
        return jsonify({"message": "character does not exist"}), 404

    return jsonify({"message": "character found", "result": character_schema.dump(character)}), 200

@authenticate_return_auth
def update_character_by_id(character_id, auth_info):
    if not authorization("manager", auth_info.user.role):
        return unauthorized()

    character = db.session.query(Characters).filter(Characters.character_id == character_id).first()

    if not character:
        return jsonify({"message": "character does not exist"}), 404

    put_data = request.form if request.form else request.json

    populate_object(character, put_data)

    return jsonify({"message": "character updated", "result": character_schema.dump(character)}), 200

@authenticate_return_auth
def delete_character_by_id(character_id, auth_info):
    if not authorization("land-manager", auth_info.user.role):
        return unauthorized()

    character = db.session.query(Characters).filter(Characters.character_id == character_id).first()

    if not character:
        return jsonify({"message": "character does not exist"}), 404

    try:
        db.session.delete(character)
        db.session.commit()
    except Exception:
        db.session.rollback()
        return jsonify({"message": "unable to delete character"}), 400

    return jsonify({"message": "character deleted"}), 200