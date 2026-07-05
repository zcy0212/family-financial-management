"""微信登录服务"""

from datetime import datetime, timedelta, timezone

import jwt
from flask import current_app

from app.extensions import db
from app.models.user import User
from app.utils.wechat import code2session
from app.utils.errors import ERR_AUTH_WECHAT_FAILED


def login_with_wechat(code: str) -> dict:
    """
    微信登录或注册：
    1. 用 code 换取 open_id
    2. 用户不存在则创建
    3. 返回 JWT + 用户信息
    """
    wx_data = code2session(code)

    if 'errcode' in wx_data and wx_data['errcode'] != 0:
        return {'error': ERR_AUTH_WECHAT_FAILED, 'detail': wx_data.get('errmsg', '')}

    open_id = wx_data['openid']

    user = User.query.filter_by(open_id=open_id).first()
    if not user:
        user = User(open_id=open_id)
        db.session.add(user)
        db.session.commit()
    # 已存在用户：MVP 阶段暂不更新昵称/头像

    token = _generate_jwt(user)
    return {
        'token': token,
        'user': _user_info(user),
    }


def _generate_jwt(user: User) -> str:
    """签发 JWT"""
    exp_hours = current_app.config['JWT_EXPIRATION_HOURS']
    payload = {
        'sub': user.id,
        'open_id': user.open_id,
        'iat': datetime.now(timezone.utc),
        'exp': datetime.now(timezone.utc) + timedelta(hours=exp_hours),
    }
    return jwt.encode(payload, current_app.config['JWT_SECRET_KEY'], algorithm='HS256')


def _user_info(user: User) -> dict:
    """组装用户信息"""
    return {
        'id': user.id,
        'nickname': user.nickname,
        'avatar_url': user.avatar_url,
        'family_id': user.family_id,
    }
