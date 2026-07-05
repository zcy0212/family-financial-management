"""家庭管理服务"""

import random
import string

from flask import g
from sqlalchemy.exc import IntegrityError

from app.extensions import db
from app.models.family import Family
from app.models.user import User
from app.utils.errors import (
    ERR_FAMILY_NOT_FOUND,
    ERR_ALREADY_IN_FAMILY,
    ERR_FAMILY_REQUIRED,
)

# 邀请码字符集：数字2-9 + 大写字母A-Z，排除易混淆字符 0/O/1/I
_INVITE_CHARS = ''.join(
    c for c in string.digits + string.ascii_uppercase if c not in '0OI1'
)


def _generate_invite_code(length: int = 6) -> str:
    """生成邀请码"""
    return ''.join(random.choices(_INVITE_CHARS, k=length))


def create_family(name: str) -> dict:
    """创建家庭：创建 family 记录 + 更新创建者 family_id + 返回家庭信息"""
    user = db.session.get(User, g.current_user_id)

    if user.family_id:
        return {'error': ERR_ALREADY_IN_FAMILY}

    # 生成唯一邀请码
    max_retries = 5
    for _ in range(max_retries):
        invite_code = _generate_invite_code()
        if not Family.query.filter_by(invite_code=invite_code).first():
            break
    else:
        invite_code = _generate_invite_code()

    family = Family(
        name=name,
        invite_code=invite_code,
        created_by=user.id,
    )
    db.session.add(family)
    try:
        db.session.flush()
    except IntegrityError:
        db.session.rollback()
        return {'error': ERR_ALREADY_IN_FAMILY, 'detail': '邀请码冲突，请重试'}

    user.family_id = family.id
    db.session.commit()

    return {
        'family': _family_info(family),
        'members': _get_members(family.id),
    }


def join_family(invite_code: str) -> dict:
    """通过邀请码加入家庭"""
    user = db.session.get(User, g.current_user_id)

    if user.family_id:
        return {'error': ERR_ALREADY_IN_FAMILY}

    family = Family.query.filter_by(invite_code=invite_code).first()
    if not family:
        return {'error': ERR_FAMILY_NOT_FOUND}

    user.family_id = family.id
    db.session.commit()

    return {
        'family': _family_info(family),
        'members': _get_members(family.id),
    }


def get_family_info() -> dict:
    """获取当前家庭信息"""
    user = db.session.get(User, g.current_user_id)
    if not user.family_id:
        return {'family': None, 'members': []}

    family = db.session.get(Family, user.family_id)
    return {
        'family': _family_info(family),
        'members': _get_members(family.id),
    }


def leave_family() -> dict:
    """退出家庭"""
    user = db.session.get(User, g.current_user_id)
    if not user.family_id:
        return {'error': ERR_FAMILY_REQUIRED}

    user.family_id = None
    db.session.commit()
    return {}


def _family_info(family: Family) -> dict:
    return {
        'id': family.id,
        'name': family.name,
        'invite_code': family.invite_code,
        'created_by': family.created_by,
        'created_at': family.created_at.isoformat() if family.created_at else None,
    }


def _get_members(family_id: int) -> list:
    """获取家庭成员列表"""
    members = User.query.filter_by(family_id=family_id).all()
    return [
        {'id': m.id, 'nickname': m.nickname, 'avatar_url': m.avatar_url}
        for m in members
    ]
