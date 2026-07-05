from datetime import datetime, timezone
from app.extensions import db
from app.models.base import BaseMixin


class User(db.Model, BaseMixin):
    __tablename__ = 'users'

    open_id = db.Column(db.String(64), unique=True, nullable=False)
    family_id = db.Column(db.BigInteger, db.ForeignKey('families.id'), nullable=True)
    nickname = db.Column(db.String(100), nullable=True)
    avatar_url = db.Column(db.String(500), nullable=True)
    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    # Relationships
    family = db.relationship('Family', back_populates='members', foreign_keys=[family_id])
