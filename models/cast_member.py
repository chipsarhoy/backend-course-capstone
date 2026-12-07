import marshmallow as ma
from sqlalchemy.dialects.postgresql import UUID
import uuid

from db import db
from models.cast_member_park_xref import cast_members_parks_association_table

class CastMembers(db.Model):
    __tablename__ = "CastMembers"

    cast_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Users.user_id"), nullable=False)
    cast_name = db.Column(db.String())
    job_title = db.Column(db.String())
    years_of_employment = db.Column(db.Integer())

    user = db.relationship("Users", back_populates="cast_member")
    parks = db.relationship("Parks", secondary=cast_members_parks_association_table, back_populates="cast_members")

    def __init__(self, user_id, cast_name=None, job_title=None, years_of_employment=None):
        self.user_id = user_id
        self.cast_name = cast_name
        self.job_title = job_title
        self.years_of_employment = years_of_employment

    def new_cast_member_obj():
        return CastMembers("", None, None, None)


class CastMembersSchema(ma.Schema):
    class Meta:
        fields = ["cast_id", "cast_name", "job_title", "years_of_employment", "user", "parks"]

    cast_id = ma.fields.UUID()
    cast_name = ma.fields.String(allow_none=True)
    job_title = ma.fields.String(allow_none=True)
    years_of_employment = ma.fields.Integer(allow_none=True)

    user = ma.fields.Nested("UsersSchema", exclude=["cast_member"])
    parks = ma.fields.Nested("ParksSchema", many=True, exclude=["cast_members", "lands"])

class CastMembersMiniSchema(ma.Schema):
    class Meta:
        fields = ["cast_id", "cast_name", "job_title", "years_of_employment", "user"]

    cast_id = ma.fields.UUID()
    cast_name = ma.fields.String(allow_none=True)
    job_title = ma.fields.String(allow_none=True)
    years_of_employment = ma.fields.Integer(allow_none=True)

    user = ma.fields.Nested("UsersSchema", exclude=["cast_member"])

cast_member_schema = CastMembersSchema()
cast_members_schema = CastMembersMiniSchema(many=True)