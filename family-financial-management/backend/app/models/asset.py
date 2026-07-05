from datetime import datetime, timezone
from app.extensions import db
from app.models.base import BaseMixin


class Asset(db.Model, BaseMixin):
    __tablename__ = 'assets'

    family_id = db.Column(db.BigInteger, db.ForeignKey('families.id'), nullable=False, index=True)
    created_by = db.Column(db.BigInteger, db.ForeignKey('users.id'), nullable=False)
    category_id = db.Column(db.BigInteger, db.ForeignKey('categories.id'), nullable=False)
    amount = db.Column(db.Numeric(12, 2), nullable=False)
    name = db.Column(db.String(100), nullable=True)
    note = db.Column(db.String(200), nullable=True)
    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    # Relationships
    category = db.relationship('Category')
    creator = db.relationship('User', foreign_keys=[created_by])
