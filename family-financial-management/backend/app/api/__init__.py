"""注册所有蓝图"""


def register_blueprints(app):
    from app.api.auth import auth_bp
    from app.api.family import family_bp
    from app.api.category import category_bp
    from app.api.transaction import transaction_bp
    from app.api.asset import asset_bp
    from app.api.dashboard import dashboard_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(family_bp)
    app.register_blueprint(category_bp)
    app.register_blueprint(transaction_bp)
    app.register_blueprint(asset_bp)
    app.register_blueprint(dashboard_bp)
