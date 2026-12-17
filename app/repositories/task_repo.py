from app.extensions import db
from app.models import Task

class TaskRepository:
    @staticmethod
    def list_for_user(user_id: int):
        return Task.query.filter_by(assignee_id=user_id).all()

    @staticmethod
    def get(task_id: int):
        return db.session.get(Task, task_id)

    @staticmethod
    def create(title: str, status: str, assignee_id: int, project_id: int):
        t = Task(title=title, status=status, assignee_id=assignee_id, project_id=project_id)
        db.session.add(t)
        db.session.commit()
        return t

    @staticmethod
    def update_status(task_id: int, status: str):
        t = db.session.get(Task, task_id)
        if not t:
            return None
        t.status = status
        db.session.commit()
        return t

    @staticmethod
    def all():
        return Task.query.all()