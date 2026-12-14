from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os
from flask_jwt_extended import JWTManager
import logging
from logging.handlers import RotatingFileHandler
import sys

def resource_path(relative_path):
    if getattr(sys, "frozen", False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..")
        )

    return os.path.join(base_path, relative_path)

def get_database_path():
    if getattr(sys, "frozen", False):
        base_dir = os.path.dirname(sys.executable)
    else:
        base_dir = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..")
        )

    instance_dir = os.path.join(base_dir, "instance")
    os.makedirs(instance_dir, exist_ok=True)

    return os.path.join(instance_dir, "crm.db")

db = SQLAlchemy()
jwt = JWTManager()

def create_app():
    app = Flask(
        __name__,
        template_folder=resource_path("app/templates"),
        static_folder=resource_path("app/static")
    )

    app.config["SECRET_KEY"] = "change-this-secret-key"
    app.config["SQLALCHEMY_DATABASE_URI"] = (
    "sqlite:///" + get_database_path().replace("\\", "/")
)
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    app.config["JWT_SECRET_KEY"] = "change-this-jwt-secret-key-to-a-very-long-string-for-security"
    jwt.init_app(app)

    handler = RotatingFileHandler(
      "app.log",
      maxBytes=1024 * 1024,
      backupCount=3,
      encoding="utf-8"
)

    handler.setLevel(logging.INFO)
    app.logger.addHandler(handler)
    app.logger.info("CRM application started")

    from app.routes.main import main
    app.register_blueprint(main)
    
    from app.routes.auth import auth
    app.register_blueprint(auth, url_prefix="/api/auth")

    from app.routes.pages import pages
    app.register_blueprint(pages)
    
    from app.routes.tasks import tasks_api
    app.register_blueprint(tasks_api, url_prefix="/api")

    from app.routes.ai import ai_api
    app.register_blueprint(ai_api, url_prefix="/api")

    with app.app_context():
        from app.models.user import User
        from app.models.project import Project
        from app.models.task import Task
        from app.models.comment import Comment

        db.create_all()

    return app