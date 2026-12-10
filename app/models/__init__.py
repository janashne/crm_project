from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

# Базовый класс для моделей
Base = declarative_base()

# 1. Пользователи (Менеджеры и Исполнители)
class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    role = Column(String(50), nullable=False) # 'manager' или 'executor'
    email = Column(String(100), unique=True, nullable=False)

    # Связи: один пользователь может быть автором многих задач и комментариев
    tasks_assigned = relationship("Task", back_populates="assignee")
    comments = relationship("Comment", back_populates="author")

# 2. Проекты
class Project(Base):
    __tablename__ = 'projects'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)

    # Связь: в проекте много задач
    tasks = relationship("Task", back_populates="project", cascade="all, delete-orphan")

# 3. Задачи
class Task(Base):
    __tablename__ = 'tasks'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    status = Column(String(50), default='todo') # todo, in_progress, done
    created_at = Column(DateTime, default=datetime.utcnow)

    # Внешние ключи
    project_id = Column(Integer, ForeignKey('projects.id'), nullable=False)
    assignee_id = Column(Integer, ForeignKey('users.id'), nullable=True) # Может быть не назначена

    # Связи
    project = relationship("Project", back_populates="tasks")
    assignee = relationship("User", back_populates="tasks_assigned")
    comments = relationship("Comment", back_populates="task", cascade="all, delete-orphan")

# 4. Комментарии
class Comment(Base):
    __tablename__ = 'comments'

    id = Column(Integer, primary_key=True, index=True)
    text = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Внешние ключи
    task_id = Column(Integer, ForeignKey('tasks.id'), nullable=False)
    author_id = Column(Integer, ForeignKey('users.id'), nullable=False)

    # Связи
    task = relationship("Task", back_populates="comments")
    author = relationship("User", back_populates="comments")