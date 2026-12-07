from flask import jsonify, request

from db import db
from lib.authenticate import authenticate, authenticate_return_auth, authorization, unauthorized
from models.cast_member import CastMembers
from models.park import Parks, park_schema, parks_schema
from util.reflection import populate_object

@authenticate_return_auth
def park_add(auth_info):
    post_data = request.form if request.form else request.json

    if not authorization("general-manager", auth_info.user.role):
        return unauthorized()

    new_park = Parks.new_park_obj()

    populate_object(new_park, post_data)

    db.session.add(new_park)
    db.session.commit()

    return jsonify({"message": "park created", "result": park_schema.dump(new_park)}), 201

@authenticate_return_auth
def assign_cast_member_to_park(auth_info):

    if not authorization("land-manager", auth_info.user.role):
        return unauthorized()
    
    post_data = request.form if request.form else request.json
    cast_id = post_data.get("cast_id")
    park_id = post_data.get("park_id")

    cast_member = db.session.query(CastMembers).filter(CastMembers.cast_id == cast_id).first()

    if not cast_member:
        return jsonify({"message": "cast member does not exist"}), 404

    park = db.session.query(Parks).filter(Parks.park_id == park_id).first()

    if not park:
        return jsonify({"message": "park does not exist"}), 404

    park.cast_members.append(cast_member)

    db.session.commit()

    return jsonify({"message": "cast member assigned to park", "result": park_schema.dump(park)}), 201


@authenticate
def get_all_parks():
    parks = db.session.query(Parks).all()

    return jsonify({"message": "parks found", "results": parks_schema.dump(parks)}), 200

@authenticate
def get_park_by_id(park_id):
    park = db.session.query(Parks).filter(Parks.park_id == park_id).first()

    if not park:
        return jsonify({"message": "park does not exist"}), 404

    return jsonify({"message": "park found", "result": park_schema.dump(park)}), 200

@authenticate_return_auth
def update_park_by_id(park_id, auth_info):

    if not authorization("general-manager", auth_info.user.role):
        return unauthorized()

    park = db.session.query(Parks).filter(Parks.park_id == park_id).first()

    if not park:
        return jsonify({"message": "park does not exist"}), 404

    put_data = request.form if request.form else request.json

    populate_object(park, put_data)

    db.session.commit()

    return jsonify({"message": "park updated", "result": park_schema.dump(park)}), 200

@authenticate_return_auth
def delete_park_by_id(park_id, auth_info):

    if not authorization("general-manager", auth_info.user.role):
        return unauthorized()

    park = db.session.query(Parks).filter(Parks.park_id == park_id).first()

    if not park:
        return jsonify({"message": "park does not exist"}), 404

    try:
        db.session.delete(park)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"{e} unable to delete park"}), 400

    return jsonify({"message": "park deleted"}), 200