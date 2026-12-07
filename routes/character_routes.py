from flask import Blueprint

import controllers

character = Blueprint("character", __name__)

@character.route("/character", methods=["POST"])
def character_add():
    return controllers.character_add()

@character.route("/characters", methods=["GET"])
def get_all_characters():
    return controllers.get_all_characters()

@character.route("/character/<character_id>", methods=["GET"])
def get_character_by_id(character_id):
    return controllers.get_character_by_id(character_id)

@character.route("/character/<land_id>/<character_id>/break", methods=['PATCH'])
def character_take_break(land_id, character_id):
    return controllers.character_take_break(land_id, character_id)

@character.route("/character/<character_id>", methods=["PUT"])
def update_character_by_id(character_id):
    return controllers.update_character_by_id(character_id)

@character.route("/character/delete/<character_id>", methods=["DELETE"])
def delete_character_by_id(character_id):
    return controllers.delete_character_by_id(character_id)