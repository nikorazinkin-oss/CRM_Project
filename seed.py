from app import create_app, db
from app.models.user import User
from app.models.project import Project
from app.models.task import Task

app = create_app()

with app.app_context():
    db.create_all()

    if not User.query.first():
        admin = User(
            username="admin",
            email="admin@example.com",
            role="admin"
        )
        admin.set_password("Admin123!")

        manager = User(
            username="manager",
            email="manager@example.com",
            role="manager"
        )
        manager.set_password("Manager123!")

        worker = User(
            username="worker",
            email="worker@example.com",
            role="worker"
        )
        worker.set_password("Worker123!")

        db.session.add_all([admin, manager, worker])
        db.session.commit()

        project = Project(
            name="CRM Development",
            description="Разработка CRM-системы",
            manager_id=manager.id
        )

        db.session.add(project)
        db.session.commit()

        task = Task(
            title="Создать главную страницу",
            description="Разработать интерфейс CRM",
            status="Todo",
            project_id=project.id,
            assignee_id=worker.id
        )

        db.session.add(task)
        db.session.commit()

    print("Тестовые данные успешно добавлены!")