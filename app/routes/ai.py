from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.repositories.task_repository import TaskRepository
from app.services.ai_assistant import get_ai_advice

ai_api = Blueprint("ai_api", __name__)

@ai_api.route("/ai/advice", methods=["GET"])
@jwt_required()
def ai_advice():
    user_id = int(get_jwt_identity())

    tasks = TaskRepository.get_by_user(user_id)

    active_tasks = [
        {
            "title": task.title,
            "description": task.description or ""
        }
        for task in tasks
        if task.status == "In Progress"
    ]

    advice = get_ai_advice(active_tasks)

    return jsonify({"advice": advice})