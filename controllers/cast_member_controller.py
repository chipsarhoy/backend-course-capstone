from flask import jsonify, request

from db import db
from lib.authenticate import authenticate_return_auth, authorization, unauthorized
from models.cast_member import CastMembers, cast_member_schema, cast_members_schema
from models.park import Parks
from util.reflection import populate_object

@authenticate_return_auth
def cast_member_add(auth_info):
    if not authorization("manager", auth_info.user.role):
        return unauthorized()
    
    post_data = request.form if request.form else request.json

    user_id = post_data.get("user_id")

    check = db.session.query(CastMembers).filter(CastMembers.user_id == user_id).first()

    if check:
        return jsonify({"message": "user is already a registered cast member"}), 400

    new_member = CastMembers.new_cast_member_obj()

    populate_object(new_member, post_data)

    db.session.add(new_member)
    db.session.commit()

    return jsonify({"message": "cast member created", "result": cast_member_schema.dump(new_member)}), 201

@authenticate_return_auth
def get_all_cast_members(auth_info):

    if not authorization("cast-member", auth_info.user.role):
        return unauthorized()
    
    members = db.session.query(CastMembers).all()

    return jsonify({"message": "cast members found", "results": cast_members_schema.dump(members)}), 200

@authenticate_return_auth
def get_cast_members_by_park(park_id, auth_info):

    if not authorization("cast-member", auth_info.user.role):
        return unauthorized()
    
    park = db.session.query(Parks).filter(Parks.park_id == park_id).first()
    if not park:
        return jsonify({"message": "park does not exist"}), 404      

    return jsonify({"message": "cast members found", "results": cast_members_schema.dump(park.cast_members)}), 200

@authenticate_return_auth
def get_cast_member_by_id(cast_id, auth_info):

    if not authorization("cast-member", auth_info.user.role):
        return unauthorized()
    
    cast_member = db.session.query(CastMembers).filter(CastMembers.cast_id == cast_id).first()

    if not cast_member:
        return jsonify({"message": "cast member does not exist"}), 404

    return jsonify({"message": "cast member found", "result": cast_member_schema.dump(cast_member)}), 200

@authenticate_return_auth
def get_cast_members_by_seniority(auth_info):

    if not authorization("cast-member", auth_info):
        return unauthorized()
    
    cast_members = db.session.query(CastMembers).order_by(CastMembers.years_of_employment.desc()).all()

    return jsonify({"message": "cast members found", "results": cast_members_schema.dump(cast_members)}), 200

@authenticate_return_auth
def update_cast_member_by_id(cast_id, auth_info):

    cast_member = db.session.query(CastMembers).filter(CastMembers.cast_id == cast_id).first()
    
    if not cast_member:
        return jsonify({"message": "cast member does not exist"}), 404

    if auth_info.user.user_id != cast_member.user_id and not authorization("manager", auth_info.user.role):
        return unauthorized()

    put_data = request.form if request.form else request.json
    
    populate_object(cast_member, put_data)

    db.session.commit()

    return jsonify({"message": "cast member updated", "result": cast_member_schema.dump(cast_member)}), 200

@authenticate_return_auth
def delete_cast_member_by_id(cast_id, auth_info):

    if not authorization("manager", auth_info.user.role):
        return unauthorized()

    cast_member = db.session.query(CastMembers).filter(CastMembers.cast_id == cast_id).first()

    if not cast_member:
        return jsonify({"message": "cast member does not exist"}), 404

    try:
        db.session.delete(cast_member)
        db.session.commit()
    except Exception:
        db.session.rollback()
        return jsonify({"message": "unable to delete cast member"}), 400

    return jsonify({"message": "cast member deleted"}), 200