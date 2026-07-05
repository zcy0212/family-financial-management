"""资产接口（占位）"""

from flask import Blueprint

from app.middleware.auth import login_required, family_required
from app.utils.response import json_ok

asset_bp = Blueprint('asset', __name__, url_prefix='/api/assets')


@asset_bp.route('', methods=['GET'])
@login_required
@family_required
def list_assets():
    return json_ok(data=[])


@asset_bp.route('/summary', methods=['GET'])
@login_required
@family_required
def summary():
    return json_ok(data={'total': '0.00'})


@asset_bp.route('', methods=['POST'])
@login_required
@family_required
def create_asset():
    return json_ok(data={})


@asset_bp.route('/<int:asset_id>', methods=['PUT'])
@login_required
@family_required
def update_asset(asset_id):
    return json_ok(data={})


@asset_bp.route('/<int:asset_id>', methods=['DELETE'])
@login_required
@family_required
def delete_asset(asset_id):
    return json_ok(data={})
