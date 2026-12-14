from app import db
from app.models.task import Task

class TaskRepository:

    @staticmethod
    def get_by_user(user_id):
        return Task.query.filter_by(assignee_id=user_id).all()

    @staticmethod
    def get_by_id(task_id):
        return Task.query.get(task_id)

    @staticmethod
    def update_status(task, status):
        task.status = status
        db.session.commit()
        return task

    @staticmethod
    def create(task):
        db.session.add(task)
        db.session.commit()
        return task