"""鉴权中间件：JWT 认证 + 家庭归属检查"""

from functools import wraps

import jwt
from flask import g, request, current_app

from app.utils.errors import (
    ERR_AUTH_TOKEN_MISSING,
    ERR_AUTH_TOKEN_INVALID,
    ERR_AUTH_TOKEN_EXPIRED,
    ERR_FAMILY_REQUIRED,
)
from app.utils.response import json_error


def login_required(f):
    """
    第一层鉴权：验证 JWT，注入 g.current_user_id

    从 Authorization Header（Bearer <token>）提取并验证 JWT
    """

    @wraps(f)
    def decorated(*args, **kwargs):
        token = _extract_token()
        if not token:
            return json_error(ERR_AUTH_TOKEN_MISSING)

        try:
            payload = jwt.decode(
                token,
                current_app.config['JWT_SECRET_KEY'],
                algorithms=['HS256'],
            )
            g.current_user_id = payload['sub']
            g.current_open_id = payload['open_id']
        except jwt.ExpiredSignatureError:
            return json_error(ERR_AUTH_TOKEN_EXPIRED)
        except jwt.InvalidTokenError:
            return json_error(ERR_AUTH_TOKEN_INVALID)

        return f(*args, **kwargs)

    return decorated


def family_required(f):
    """
    第二层鉴权：检查用户是否已加入家庭，注入 g.current_family_id

    必须在 @login_required 之后使用
    """

    @wraps(f)
    def decorated(*args, **kwargs):
        from app.models.user import User

        user = User.query.get(g.current_user_id)
        if not user or not user.family_id:
            return json_error(ERR_FAMILY_REQUIRED)

        g.current_family_id = user.family_id
        return f(*args, **kwargs)

    return decorated


def _extract_token():
    """从 Authorization Header 提取 Bearer token"""
    auth_header = request.headers.get('Authorization', '')
    if auth_header.startswith('Bearer '):
        return auth_header[7:]
    return None
