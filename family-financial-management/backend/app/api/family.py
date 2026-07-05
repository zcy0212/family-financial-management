"""家庭管理接口"""

from flask import Blueprint, request

from app.middleware.auth import login_required
from app.services import family_service
from app.utils.response import json_ok, json_error
from app.utils.errors import ERR_BAD_REQUEST

family_bp = Blueprint('family', __name__, url_prefix='/api/family')


@family_bp.route('/create', methods=['POST'])
@login_required
def create():
    data = request.get_json(silent=True)
    if not data or 'name' not in data:
        return json_error(ERR_BAD_REQUEST, '缺少 name 参数')

    result = family_service.create_family(data['name'])
    if 'error' in result:
        return json_error(result['error'])

    return json_ok(data=result)


@family_bp.route('/join', methods=['POST'])
@login_required
def join():
    data = request.get_json(silent=True)
    if not data or 'invite_code' not in data:
        return json_error(ERR_BAD_REQUEST, '缺少 invite_code 参数')

    result = family_service.join_family(data['invite_code'])
    if 'error' in result:
        return json_error(result['error'])

    return json_ok(data=result)


@family_bp.route('/info', methods=['GET'])
@login_required
def info():
    result = family_service.get_family_info()
    if result.get('family') is None:
        return json_ok(data=result, message='尚未加入家庭')
    return json_ok(data=result)


@family_bp.route('/leave', methods=['POST'])
@login_required
def leave():
    result = family_service.leave_family()
    if 'error' in result:
        return json_error(result['error'])
    return json_ok(message='已退出家庭')
