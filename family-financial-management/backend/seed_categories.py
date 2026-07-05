"""种子数据脚本 —— 插入系统默认标签（family_id=0）"""

from app import create_app
from app.extensions import db
from app.models.category import Category
from app.utils.seed_data import SEED_CATEGORIES


def seed():
    app = create_app()
    with app.app_context():
        for category_type, items in SEED_CATEGORIES.items():
            for sort_idx, (name, icon) in enumerate(items):
                existing = Category.query.filter_by(
                    family_id=0,
                    type=category_type,
                    name=name,
                ).first()
                if not existing:
                    cat = Category(
                        family_id=0,
                        type=category_type,
                        name=name,
                        icon=icon,
                        sort_order=sort_idx,
                    )
                    db.session.add(cat)
                    print(f'  + {category_type}: {name} ({icon})')
                else:
                    print(f'  ~ {category_type}: {name} (已存在，跳过)')

        db.session.commit()
        print('\n种子数据写入完成！')


if __name__ == '__main__':
    seed()
