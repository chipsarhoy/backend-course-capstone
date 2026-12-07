import marshmallow as ma
from sqlalchemy.dialects.postgresql import UUID
import uuid

from db import db

class Characters(db.Model):
    __tablename__ = "Characters"

    character_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    character_name = db.Column(db.String(), nullable=False, unique=True)
    franchise = db.Column(db.String())

    lands = db.relationship("CharactersLandsXref", back_populates="character", cascade="all, delete-orphan")

    def __init__(self, character_name, franchise=None):
        self.character_name = character_name
        self.franchise = franchise

    def new_character_obj():
        return Characters("", None)


class CharactersMiniSchema(ma.Schema):
    class Meta:
        fields = ["character_id", "character_name", "franchise"]

    character_id = ma.fields.UUID()
    character_name = ma.fields.String(required=True)
    franchise = ma.fields.String(allow_none=True)

class CharactersSchema(ma.Schema):
    class Meta:
        fields = ["character_id", "character_name", "franchise", "lands"]

    character_id = ma.fields.UUID()
    character_name = ma.fields.String(required=True)
    franchise = ma.fields.String(allow_none=True)

    lands = ma.fields.Nested("CharactersLandsXrefSchema", many=True, attribute="lands", only=["on_break", "land"])

character_schema = CharactersSchema()
characters_schema = CharactersMiniSchema(many=True)