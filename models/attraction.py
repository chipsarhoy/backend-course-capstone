import marshmallow as ma
from sqlalchemy.dialects.postgresql import UUID
import uuid

from db import db

class Attractions(db.Model):
    __tablename__ = "Attractions"

    attraction_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    land_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Lands.land_id"), nullable=False)
    attraction_name = db.Column(db.String(), nullable=False, unique=True)
    description = db.Column(db.String())
    wait_time = db.Column(db.Integer())
    intensity_level = db.Column(db.Integer())
    is_active = db.Column(db.Boolean(), default=True)

    land = db.relationship("Lands", back_populates="attractions")

    def __init__(self, land_id, attraction_name, description=None, wait_time=None, intensity_level=None, is_active=True):
        self.land_id = land_id
        self.attraction_name = attraction_name
        self.description = description
        self.wait_time = wait_time
        self.intensity_level = intensity_level
        self.is_active = is_active

    def new_attraction_obj():
        return Attractions("", "", None, None, None, True)


class AttractionsSchema(ma.Schema):
    class Meta:
        fields = ["attraction_id", "attraction_name", "description", "wait_time", "intensity_level", "is_active", "land"]

    attraction_id = ma.fields.UUID()
    attraction_name = ma.fields.String(required=True)
    description = ma.fields.String(allow_none=True)
    wait_time = ma.fields.Integer(allow_none=True)
    intensity_level = ma.fields.Integer(allow_none=True)
    is_active = ma.fields.Boolean(dump_default=True)

    land = ma.fields.Nested("LandsSchema", exclude=["attractions", "characters"])

class AttractionsMiniSchema(ma.Schema):
    class Meta:
        fields = ["attraction_id", "attraction_name", "description", "wait_time", "intensity_level", "is_active", "land"]

    attraction_id = ma.fields.UUID()
    attraction_name = ma.fields.String(required=True)
    description = ma.fields.String(allow_none=True)
    wait_time = ma.fields.Integer(allow_none=True)
    intensity_level = ma.fields.Integer(allow_none=True)
    is_active = ma.fields.Boolean(dump_default=True)

    land = ma.fields.Nested("LandsMiniSchema")

class AttractionsByLandSchema(ma.Schema):
    class Meta:
        fields = ["attraction_id", "attraction_name", "description", "wait_time", "intensity_level", "is_active"]

    attraction_id = ma.fields.UUID()
    attraction_name = ma.fields.String(required=True)
    description = ma.fields.String(allow_none=True)
    wait_time = ma.fields.Integer(allow_none=None)
    intensity_level = ma.fields.Integer(allow_none=True)
    is_active = ma.fields.Boolean(dump_default=True)

attraction_schema = AttractionsSchema()
attractions_schema = AttractionsMiniSchema(many=True)
attractions_by_land_schema = AttractionsByLandSchema(many=True)