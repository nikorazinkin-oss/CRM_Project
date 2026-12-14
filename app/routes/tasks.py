from flask import Blueprint, request, jsonify
from app import db
from app.models.task import Task
from flask_jwt_extended import jwt_required, get_jwt_identity

tasks_api = Blueprint("tasks_api", __name__)

@tasks_api.route("/tasks", methods=["GET"])
@jwt_required()
def get_tasks():
    user_id = int(get_jwt_identity())

    tasks = Task.query.filter_by(assignee_id=user_id).all()

    return jsonify([
        {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "status": task.status
        }
        for task in tasks
    ])


@tasks_api.route("/tasks/<int:task_id>", methods=["PUT"])
@jwt_required()
def update_task(task_id):
    user_id = int(get_jwt_identity())

    task = Task.query.filter_by(
        id=task_id,
        assignee_id=user_id
    ).first_or_404()

    data = request.get_json() or {}
    status = data.get("status")

    allowed = ["Todo", "In Progress", "Done"]

    if status not in allowed:
        return jsonify({"error": "Некорректный статус"}), 400

    task.status = status
    db.session.commit()

    return jsonify({"message": "Статус обновлен"})