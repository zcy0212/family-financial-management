from flask import jsonify
from app.utils.errors import ERROR_MESSAGES


def json_ok(data=None, message='ok'):
    """统一成功响应"""
    return jsonify({
        'code': 0,
        'message': message,
        'data': data,
    })


def json_error(code, detail=None):
    """统一错误响应"""
    return jsonify({
        'code': code,
        'message': ERROR_MESSAGES.get(code, '未知错误'),
        'detail': detail,
    }), _http_status(code)


def _http_status(code):
    """根据错误码返回对应的 HTTP 状态码"""
    if 40000 <= code < 40100:
        return 400
    elif 40100 <= code < 40200:
        return 401
    elif 40300 <= code < 40400:
        return 403
    elif 40400 <= code < 40500:
        return 404
    elif 40900 <= code < 41000:
        return 409
    else:
        return 500
