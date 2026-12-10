from app import create_app, db
from app.models import Material

def generate_text_with_llm(topic):
    """
    Заглушка для нейросети. 
    В реальности здесь был бы запрос к OpenAI или YandexGPT.
    """
    return f"【Сгенерировано ИИ】 Это автоматически созданная статья на тему: '{topic}'. Искусственный интеллект проанализировал базу знаний и сгенерировал этот текст для непрерывности обучения пользователей."

def run_generator():
    app = create_app()
    with app.app_context():
        # 1. Создаем таблицы (на случай если materials еще нет)
        db.create_all()

        print("Агент запущен. Генерация нового контента...")
        
        # 2. Берем тему (можно брать из БД проектов, но для простоты зададим строкой)
        topic = "Внедрение CRM-систем"
        
        # 3. Генерируем текст
        generated_text = generate_text_with_llm(topic)
        
        # 4. Сохраняем в БД с пометкой is_ai=True
        new_material = Material(
            title=f"Статья про {topic}",
            content=generated_text,
            is_ai=True
        )
        
        db.session.add(new_material)
        db.session.commit()
        
        print(f"✅ Материал '{new_material.title}' успешно сгенерирован и сохранен в БД!")
        print(f"Текст: {generated_text}")

if __name__ == "__main__":
    run_generator()