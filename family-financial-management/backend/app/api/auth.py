"""认证接口"""

from flask import Blueprint, request

from app.services.auth_service import login_with_wechat
from app.utils.response import json_ok, json_error
from app.utils.errors import ERR_BAD_REQUEST

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')


@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json(silent=True)
    if not data or 'code' not in data:
        return json_error(ERR_BAD_REQUEST, '缺少 code 参数')

    result = login_with_wechat(data['code'])

    if 'error' in result:
        return json_error(result['error'], result.get('detail'))

    return json_ok(data=result)
