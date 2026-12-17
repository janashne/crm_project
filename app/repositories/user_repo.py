from app.extensions import db
from app.models import User

class UserRepository:
    @staticmethod
    def get_by_email(email: str):
        return User.query.filter_by(email=email).first()

    @staticmethod
    def get_by_id(user_id: int):
        return db.session.get(User, user_id)

    @staticmethod
    def create(email: str, password_hash: str, role: str = 'user'):
        user = User(email=email, password_hash=password_hash, role=role)
        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def all():
        return User.query.all()