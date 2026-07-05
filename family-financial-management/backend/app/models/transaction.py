from datetime import datetime, timezone
from app.extensions import db
from app.models.base import BaseMixin


class Transaction(db.Model, BaseMixin):
    __tablename__ = 'transactions'

    family_id = db.Column(db.BigInteger, db.ForeignKey('families.id'), nullable=False, index=True)
    created_by = db.Column(db.BigInteger, db.ForeignKey('users.id'), nullable=False)
    category_id = db.Column(db.BigInteger, db.ForeignKey('categories.id'), nullable=False)
    transaction_type = db.Column(
        db.Enum('daily_expense', 'fixed_expense', name='transaction_type'), nullable=False
    )
    amount = db.Column(db.Numeric(12, 2), nullable=False)
    transaction_date = db.Column(db.Date, nullable=False)
    note = db.Column(db.String(200), nullable=True)
    cycle_type = db.Column(db.Enum('weekly', 'monthly', 'yearly', name='cycle_type'), nullable=True)
    cycle_count = db.Column(db.Integer, nullable=True, comment='NULL=无限循环, N=指定次数')
    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    # Relationships
    category = db.relationship('Category')
    creator = db.relationship('User', foreign_keys=[created_by])

    __table_args__ = (
        db.Index('idx_family_txn_date', 'family_id', 'transaction_date'),
        db.Index('idx_family_created_at', 'family_id', 'created_at'),
        db.Index('idx_family_txn_type', 'family_id', 'transaction_type'),
    )
