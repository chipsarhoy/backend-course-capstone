import marshmallow as ma
from sqlalchemy.dialects.postgresql import UUID
import uuid

from db import db

class Lands(db.Model):
    __tablename__ = "Lands"

    land_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    park_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Parks.park_id"), nullable=False)
    land_name = db.Column(db.String(), nullable=False, unique=True)
    description = db.Column(db.String())
    is_renovating = db.Column(db.Boolean, default=False)

    attractions = db.relationship("Attractions", back_populates="land", cascade="all, delete-orphan")
    characters = db.relationship("CharactersLandsXref", back_populates="land", cascade="all, delete-orphan")
    park = db.relationship("Parks", back_populates="lands")


    def __init__(self, park_id, land_name, description=None, is_renovating=False):
        self.park_id = park_id
        self.land_name = land_name
        self.description = description
        self.is_renovating = is_renovating

    def new_land_obj():
        return Lands("", "", None, False)


class LandsSchema(ma.Schema):
    class Meta:
        fields = ["land_id", "land_name", "description", "is_renovating", "park", "attractions", "characters"]

    land_id = ma.fields.UUID()
    land_name = ma.fields.String(required=True)
    description = ma.fields.String(allow_none=True)
    is_renovating = ma.fields.Boolean(dump_default=False)

    park = ma.fields.Nested("ParksSchema", exclude=["lands", "cast_members"])
    attractions = ma.fields.Nested("AttractionsSchema", many=True, exclude=["land"])
    characters = ma.fields.Nested("CharactersLandsXrefSchema", many=True, attribute="characters", only=["on_break", "character"])

class LandsMiniSchema(ma.Schema):
    class Meta:
            fields = ["land_id", "land_name", "description", "is_renovating"]
    
    land_id = ma.fields.UUID()
    land_name = ma.fields.String(required=True)
    description = ma.fields.String(allow_none=True)
    is_renovating = ma.fields.Boolean(dump_default=False)

land_schema = LandsSchema()
lands_schema = LandsMiniSchema(many=True)