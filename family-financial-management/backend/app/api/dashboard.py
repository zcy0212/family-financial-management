"""看板接口（占位）"""

from flask import Blueprint, request

from app.middleware.auth import login_required, family_required
from app.utils.response import json_ok

dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/api/dashboard')


@dashboard_bp.route('/monthly-summary', methods=['GET'])
@login_required
@family_required
def monthly_summary():
    year = request.args.get('year', type=int)
    month = request.args.get('month', type=int)
    return json_ok(data={
        'year': year,
        'month': month,
        'total_expense': '0.00',
        'total_fixed': '0.00',
        'total_assets': '0.00',
    })
