import marshmallow as ma
from sqlalchemy.dialects.postgresql import UUID
import uuid

from db import db

class Users(db.Model):
    __tablename__ = "Users"

    user_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = db.Column(db.String(), nullable=False, unique=True)
    password = db.Column(db.String(), nullable=False)
    role = db.Column(db.String())

    auth_token = db.relationship("AuthTokens", back_populates="user", cascade="all, delete-orphan")
    cast_member = db.relationship("CastMembers", back_populates="user", cascade="all, delete-orphan")

    def __init__(self, email, password, role=None):
        self.email = email
        self.password = password
        self.role = role

    def new_user_obj():
        return Users("", "", None)

class UsersSchema(ma.Schema):
    class Meta:
        fields = ["user_id", "email", "role", "cast_member"]

    user_id = ma.fields.UUID()
    email = ma.fields.String(required=True)
    role = ma.fields.String(allow_none=True)

    cast_member = ma.fields.Nested("CastMembersSchema", exclude=["user"])

user_schema = UsersSchema()
users_schema = UsersSchema(many=True)