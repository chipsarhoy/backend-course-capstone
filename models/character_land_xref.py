import marshmallow as ma
from sqlalchemy.dialects.postgresql import UUID

from db import db

class CharactersLandsXref(db.Model):
    __tablename__ = "CharactersLandsAssociation"

    character_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Characters.character_id", ondelete="CASCADE"), primary_key=True)
    land_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Lands.land_id", ondelete="CASCADE"), primary_key=True)
    on_break = db.Column(db.Boolean, default=False)

    character = db.relationship("Characters", back_populates="lands")
    land = db.relationship("Lands", back_populates="characters")

    def __init__(self, character_id, land_id, on_break=False):
        self.character_id = character_id
        self.land_id = land_id
        self.on_break = on_break

    def new_character_land_obj():
        return CharactersLandsXref("", "", False)


class CharactersLandsXrefSchema(ma.Schema):
    class Meta:
        fields = ["on_break", "character", "land"]

    on_break = ma.fields.Boolean(dump_default=False)

    character = ma.fields.Nested("CharactersMiniSchema")
    land = ma.fields.Nested("LandsMiniSchema")

character_land_schema = CharactersLandsXrefSchema()
characters_lands_schema = CharactersLandsXrefSchema(many=True)