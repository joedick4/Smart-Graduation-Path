from flask import Flask
from .extensions import db, migrate, login_manager
from .auth import bp as auth_bp
from .students import bp as students_bp
from .recommendation import bp as rec_bp

def create_app(config_class=None):
    app = Flask(__name__, instance_relative_config=True)
    if config_class:
        app.config.from_object(config_class)
    else:
        app.config.from_object('config.Config')

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(students_bp, url_prefix="/students")
    app.register_blueprint(rec_bp, url_prefix="/recommend")

    @app.route('/')
    def index():
        return "Smart Graduation Path Recommendation System - API Root"

    return app
