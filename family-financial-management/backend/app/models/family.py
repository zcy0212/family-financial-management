from app.extensions import db
from app.models.base import BaseMixin


class Family(db.Model, BaseMixin):
    __tablename__ = 'families'

    name = db.Column(db.String(50), nullable=False)
    invite_code = db.Column(db.String(8), unique=True, nullable=False)
    created_by = db.Column(db.BigInteger, db.ForeignKey('users.id'), nullable=False)

    # Relationships
    creator = db.relationship('User', foreign_keys=[created_by])
    members = db.relationship('User', back_populates='family', foreign_keys='User.family_id')
