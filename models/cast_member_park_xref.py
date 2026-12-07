from db import db

cast_members_parks_association_table = db.Table(
    "CastMembersParksAssociation",
    db.Model.metadata,
    db.Column("cast_id", db.ForeignKey("CastMembers.cast_id", ondelete="CASCADE"), primary_key=True),
    db.Column("park_id", db.ForeignKey("Parks.park_id", ondelete="CASCADE"), primary_key=True)
)