"""标签接口（占位）"""

from flask import Blueprint

from app.middleware.auth import login_required, family_required
from app.utils.response import json_ok

category_bp = Blueprint('category', __name__, url_prefix='/api/categories')


@category_bp.route('', methods=['GET'])
@login_required
@family_required
def list_categories():
    return json_ok(data=[])


@category_bp.route('', methods=['POST'])
@login_required
@family_required
def create_category():
    return json_ok(data={})
