"""Flask 应用工厂"""

import os

from flask import Flask

from app.config import config_map, DevelopmentConfig
from app.extensions import db, cors


def create_app(config_name=None) -> Flask:
    """创建 Flask 应用实例"""
    if config_name is None:
        config_name = os.getenv('FLASK_ENV', 'development')

    app = Flask(__name__)
    app.config.from_object(config_map.get(config_name, DevelopmentConfig))

    # 初始化扩展
    db.init_app(app)
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})

    # 注册蓝图
    from app.api import register_blueprints
    register_blueprints(app)

    return app
