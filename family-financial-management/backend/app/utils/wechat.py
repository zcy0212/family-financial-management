"""微信小程序 code2session 接口"""

import requests
from flask import current_app

WECHAT_API_URL = 'https://api.weixin.qq.com/sns/jscode2session'


def code2session(code: str) -> dict:
    """
    用小程序 code 换取 open_id 和 session_key

    Returns:
        {'openid': str, 'session_key': str} 或含 errcode 的错误
    """
    app_id = current_app.config['WECHAT_APP_ID']
    app_secret = current_app.config['WECHAT_APP_SECRET']

    params = {
        'appid': app_id,
        'secret': app_secret,
        'js_code': code,
        'grant_type': 'authorization_code',
    }

    try:
        resp = requests.get(WECHAT_API_URL, params=params, timeout=10)
        resp.raise_for_status()
        return resp.json()
    except requests.exceptions.RequestException as e:
        return {'errcode': -1, 'errmsg': f'微信服务不可达: {e}'}
