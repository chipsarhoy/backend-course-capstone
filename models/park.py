import marshmallow as ma
from sqlalchemy.dialects.postgresql import UUID
import uuid

from db import db
from models.cast_member_park_xref import cast_members_parks_association_table

class Parks(db.Model):
    __tablename__ = "Parks"

    park_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    park_name = db.Column(db.String(), nullable=False, unique=True)
    year_founded = db.Column(db.Integer())
    city = db.Column(db.String())
    state = db.Column(db.String())
    country = db.Column(db.String())

    cast_members = db.relationship("CastMembers", secondary=cast_members_parks_association_table, back_populates="parks")
    lands = db.relationship("Lands", back_populates="park", cascade="all, delete-orphan")

    def __init__(self, park_name, year_founded=None, city=None, state=None, country=None):
        self.park_name = park_name
        self.year_founded = year_founded
        self.city = city
        self.state = state
        self.country = country

    def new_park_obj():
        return Parks("", None, None, None, None)


class ParksSchema(ma.Schema):
    class Meta:
        fields = ["park_id", "park_name", "year_founded", "city", "state", "country", "lands", "cast_members"]

    park_id = ma.fields.UUID()
    park_name = ma.fields.String(required=True)
    year_founded = ma.fields.Integer(allow_none=True)
    city = ma.fields.String(allow_none=True)
    state = ma.fields.String(allow_none=True)
    country = ma.fields.String(allow_none=True)

    cast_members = ma.fields.Nested("CastMembersSchema", many=True, exclude=["parks"])
    lands = ma.fields.Nested("LandsSchema", many=True, exclude=["park", "attractions", "characters"])

class ParksMiniSchema(ma.Schema):
    class Meta:
        fields = ["park_id", "park_name", "year_founded", "city", "state", "country", "lands"]

    park_id = ma.fields.UUID()
    park_name = ma.fields.String(required=True)
    year_founded = ma.fields.Integer(allow_none=True)
    city = ma.fields.String(allow_none=True)
    state = ma.fields.String(allow_none=True)
    country=ma.fields.String(allow_none=True)

    lands = ma.fields.Nested("LandsSchema", many=True, exclude=["park", "attractions", "characters"])

park_schema = ParksSchema()
parks_schema = ParksMiniSchema(many=True)