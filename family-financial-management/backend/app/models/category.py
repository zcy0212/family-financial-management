from app.extensions import db
from app.models.base import BaseMixin


class Category(db.Model, BaseMixin):
    __tablename__ = 'categories'

    family_id = db.Column(db.BigInteger, nullable=False, default=0, comment='0=系统全局默认, >0=家庭自定义')
    type = db.Column(db.Enum('daily_expense', 'fixed_expense', 'asset', name='category_type'), nullable=False)
    name = db.Column(db.String(50), nullable=False)
    icon = db.Column(db.String(50), nullable=True)
    sort_order = db.Column(db.Integer, default=0)

    __table_args__ = (
        db.UniqueConstraint('family_id', 'type', 'name', name='uq_family_type_name'),
    )
