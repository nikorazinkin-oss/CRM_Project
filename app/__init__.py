from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = "change-this-secret-key"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///crm.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    from app.routes.main import main
    app.register_blueprint(main)

    with app.app_context():
        from app.models.user import User
        from app.models.project import Project
        from app.models.task import Task
        from app.models.comment import Comment

        db.create_all()

    return app