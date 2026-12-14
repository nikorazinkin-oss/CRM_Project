from flask import Blueprint, request, jsonify
from app import db
from app.models.task import Task
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.repositories.task_repository import TaskRepository
from app.services.notifications import notify_in_background

tasks_api = Blueprint("tasks_api", __name__)

@tasks_api.route("/tasks", methods=["GET"])
@jwt_required()
def get_tasks():
    user_id = int(get_jwt_identity())

    tasks = TaskRepository.get_by_user(user_id)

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

    task = TaskRepository.get_by_id(task_id)

    if task.assignee_id != user_id:
        return jsonify({"error": "Доступ запрещен"}), 403

    data = request.get_json() or {}
    status = data.get("status")

    allowed = ["Todo", "In Progress", "Done"]

    if status not in allowed:
        return jsonify({"error": "Некорректный статус"}), 400

    TaskRepository.update_status(task, status)

    notify_in_background(
    f"Задача {task.title} получила статус {status}"
)

    return jsonify({"message": "Статус обновлен"})