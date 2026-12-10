from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, User, Project, Task, Comment

# Создаем подключение к SQLite (файл базы появится в папке проекта)
engine = create_engine('sqlite:///crm_database.db', echo=False)
SessionLocal = sessionmaker(bind=engine)

def init_db():
    # Создаем все таблицы
    Base.metadata.create_all(bind=engine)
    session = SessionLocal()

    # Проверяем, есть ли уже данные, чтобы не дублировать
    if session.query(User).first():
        print("База данных уже содержит данные.")
        session.close()
        return

    print("Заполняем базу тестовыми данными...")

    # 1. Создаем пользователей
    manager = User(full_name="Иван Иванов", role="manager", email="ivan@example.com")
    executor1 = User(full_name="Петр Петров", role="executor", email="petr@example.com")
    executor2 = User(full_name="Анна Смирнова", role="executor", email="anna@example.com")

    # 2. Создаем проект
    project = Project(name="Разработка CRM", description="Внутренний проект по созданию системы")

    # 3. Создаем задачи
    task1 = Task(title="Спроектировать БД", description="Нарисовать ER-диаграмму", project=project, assignee=executor1)
    task2 = Task(title="Написать API", description="Создать эндпоинты для задач", project=project, assignee=executor2)
    task3 = Task(title="Сделать фронтенд", description="Сверстать страницы", project=project, assignee=executor1)

    # 4. Создаем комментарии
    comment1 = Comment(text="Начинаю работу над схемой", task=task1, author=manager)
    comment2 = Comment(text="Жду доступа к серверу", task=task2, author=executor2)

    # Добавляем всё в сессию и сохраняем
    session.add_all([manager, executor1, executor2, project, task1, task2, task3, comment1, comment2])
    session.commit()
    print("Тестовые данные успешно добавлены!")
    session.close()

if __name__ == "__main__":
    init_db()