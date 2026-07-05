"""初始化数据库：建表 + 种子数据 + 示例数据"""

import sys
from datetime import date

from app import create_app
from app.extensions import db
from app.models import User, Family, Category, Transaction, Asset
from app.utils.seed_data import SEED_CATEGORIES


def init():
    app = create_app()
    with app.app_context():
        # ==================== 1. 建表 ====================
        print('创建数据库表...')
        db.create_all()
        print('  所有表创建完成！')

        # ==================== 2. 系统默认标签 ====================
        print('\n写入系统默认标签...')
        for category_type, items in SEED_CATEGORIES.items():
            for sort_idx, (name, icon) in enumerate(items):
                existing = Category.query.filter_by(
                    family_id=0, type=category_type, name=name
                ).first()
                if not existing:
                    db.session.add(Category(
                        family_id=0, type=category_type,
                        name=name, icon=icon, sort_order=sort_idx,
                    ))
                    print(f'  + {category_type}: {name}')
        db.session.commit()
        print('  系统默认标签写入完成！')

        # ==================== 3. 示例数据 ====================
        print('\n写入示例数据...')

        user_a = User(
            open_id='demo_openid_zhangsan',
            nickname='张三',
            avatar_url='https://img.yzcdn.cn/vant/cat.jpeg',
        )
        user_b = User(
            open_id='demo_openid_lisi',
            nickname='李四',
            avatar_url='https://img.yzcdn.cn/vant/cat.jpeg',
        )
        db.session.add_all([user_a, user_b])
        db.session.flush()
        print(f'  创建用户: {user_a.nickname}(id={user_a.id}), {user_b.nickname}(id={user_b.id})')

        family = Family(
            name='张三的家',
            invite_code='A3B9K2',
            created_by=user_a.id,
        )
        db.session.add(family)
        db.session.flush()

        user_a.family_id = family.id
        db.session.flush()
        print(f'  创建家庭: {family.name}(id={family.id}, 邀请码={family.invite_code})')

        user_b.family_id = family.id
        db.session.flush()
        print(f'  {user_b.nickname} 加入家庭')

        custom_cat = Category(
            family_id=family.id, type='daily_expense',
            name='宠物', icon='smile-o', sort_order=100,
        )
        db.session.add(custom_cat)
        db.session.flush()

        category_canyin = Category.query.filter_by(family_id=0, type='daily_expense', name='餐饮').first()
        category_jiaotong = Category.query.filter_by(family_id=0, type='daily_expense', name='交通').first()
        category_gouwu = Category.query.filter_by(family_id=0, type='daily_expense', name='购物').first()
        category_fangzu = Category.query.filter_by(family_id=0, type='fixed_expense', name='房租').first()
        category_xianjin = Category.query.filter_by(family_id=0, type='asset', name='现金').first()
        category_chuxu = Category.query.filter_by(family_id=0, type='asset', name='储蓄卡').first()
        category_licai = Category.query.filter_by(family_id=0, type='asset', name='理财').first()
        category_jijin = Category.query.filter_by(family_id=0, type='asset', name='基金').first()

        transactions = [
            Transaction(family_id=family.id, created_by=user_a.id, category_id=category_canyin.id, transaction_type='daily_expense', amount=35.50, transaction_date=date(2026, 7, 5), note='午餐外卖'),
            Transaction(family_id=family.id, created_by=user_b.id, category_id=category_canyin.id, transaction_type='daily_expense', amount=128.00, transaction_date=date(2026, 7, 4), note='周末聚餐'),
            Transaction(family_id=family.id, created_by=user_a.id, category_id=category_jiaotong.id, transaction_type='daily_expense', amount=6.00, transaction_date=date(2026, 7, 4), note='地铁通勤'),
            Transaction(family_id=family.id, created_by=user_b.id, category_id=category_gouwu.id, transaction_type='daily_expense', amount=299.00, transaction_date=date(2026, 7, 3), note='超市采购'),
            Transaction(family_id=family.id, created_by=user_a.id, category_id=category_gouwu.id, transaction_type='daily_expense', amount=1999.00, transaction_date=date(2026, 7, 1), note='新手机'),
            Transaction(family_id=family.id, created_by=user_a.id, category_id=category_fangzu.id, transaction_type='fixed_expense', amount=3500.00, transaction_date=date(2026, 7, 1), cycle_type='monthly', note='月付房租'),
            Transaction(family_id=family.id, created_by=user_b.id, category_id=category_canyin.id, transaction_type='daily_expense', amount=45.00, transaction_date=date(2026, 7, 5), note='下午茶'),
            Transaction(family_id=family.id, created_by=user_a.id, category_id=category_jiaotong.id, transaction_type='daily_expense', amount=15.00, transaction_date=date(2026, 6, 30), note='打车'),
            Transaction(family_id=family.id, created_by=user_b.id, category_id=category_canyin.id, transaction_type='daily_expense', amount=88.00, transaction_date=date(2026, 6, 28), note='朋友聚会'),
            Transaction(family_id=family.id, created_by=user_a.id, category_id=custom_cat.id, transaction_type='daily_expense', amount=200.00, transaction_date=date(2026, 7, 2), note='猫粮+猫砂'),
        ]
        db.session.add_all(transactions)
        db.session.flush()
        print(f'  插入 {len(transactions)} 条流水记录')

        assets = [
            Asset(family_id=family.id, created_by=user_a.id, category_id=category_xianjin.id, amount=2000.00, name='钱包现金', note='日常零用'),
            Asset(family_id=family.id, created_by=user_a.id, category_id=category_chuxu.id, amount=150000.00, name='工商银行储蓄卡', note='工资卡'),
            Asset(family_id=family.id, created_by=user_b.id, category_id=category_chuxu.id, amount=80000.00, name='建设银行储蓄卡'),
            Asset(family_id=family.id, created_by=user_a.id, category_id=category_licai.id, amount=50000.00, name='余额宝', note='灵活理财'),
            Asset(family_id=family.id, created_by=user_b.id, category_id=category_jijin.id, amount=30000.00, name='沪深300指数基金', note='定投'),
        ]
        db.session.add_all(assets)
        db.session.flush()
        print(f'  插入 {len(assets)} 条资产记录')

        db.session.commit()

        print(f'\n======== 数据验证 ========')
        print(f'  用户数: {User.query.count()}')
        print(f'  家庭数: {Family.query.count()}')
        print(f'  标签数: {Category.query.count()}')
        print(f'  流水数: {Transaction.query.count()}')
        print(f'  资产数: {Asset.query.count()}')
        total_assets = db.session.query(db.func.sum(Asset.amount)).filter_by(family_id=family.id).scalar()
        print(f'  家庭总资产: {total_assets:,.2f} 元')

        print('\n数据库初始化完成！')


if __name__ == '__main__':
    sys.path.insert(0, '.')
    init()
