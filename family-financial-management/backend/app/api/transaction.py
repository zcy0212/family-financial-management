"""流水接口（占位）"""

from flask import Blueprint

from app.middleware.auth import login_required, family_required
from app.utils.response import json_ok

transaction_bp = Blueprint('transaction', __name__, url_prefix='/api/transactions')


@transaction_bp.route('', methods=['GET'])
@login_required
@family_required
def list_transactions():
    return json_ok(data=[])


@transaction_bp.route('', methods=['POST'])
@login_required
@family_required
def create_transaction():
    return json_ok(data={})


@transaction_bp.route('/<int:txn_id>', methods=['GET'])
@login_required
@family_required
def get_transaction(txn_id):
    return json_ok(data={})


@transaction_bp.route('/<int:txn_id>', methods=['PUT'])
@login_required
@family_required
def update_transaction(txn_id):
    return json_ok(data={})


@transaction_bp.route('/<int:txn_id>', methods=['DELETE'])
@login_required
@family_required
def delete_transaction(txn_id):
    return json_ok(data={})
