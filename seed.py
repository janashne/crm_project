from main import create_app
from app.extensions import db
from app.models import User, Project, Task, Comment

def init_db():
    app = create_app()
    with app.app_context():
        # Создаем все таблицы (модели уже импортированы выше)
        db.create_all()

        if db.session.query(User).first():
            print("База данных уже содержит данные.")
            return

        print("Заполняем базу тестовыми данными...")

        manager = User(full_name="Иван Иванов", role="manager", email="ivan@example.com")
        manager.set_password("admin123")
        
        executor1 = User(full_name="Петр Петров", role="executor", email="petr@example.com")
        executor1.set_password("12345")
        
        executor2 = User(full_name="Анна Смирнова", role="executor", email="anna@example.com")
        executor2.set_password("12345")

        project = Project(name="Разработка CRM", description="Внутренний проект по созданию системы")

        task1 = Task(title="Спроектировать БД", description="Нарисовать ER-диаграмму", project=project, assignee=executor1)
        task2 = Task(title="Написать API", description="Создать эндпоинты для задач", project=project, assignee=executor2)
        task3 = Task(title="Сделать фронтенд", description="Сверстать страницы", project=project, assignee=executor1)

        comment1 = Comment(text="Начинаю работу над схемой", task=task1, author=manager)
        comment2 = Comment(text="Жду доступа к серверу", task=task2, author=executor2)

        db.session.add_all([manager, executor1, executor2, project, task1, task2, task3, comment1, comment2])
        db.session.commit()
        print("Тестовые данные успешно добавлены!")

if __name__ == "__main__":
    init_db()