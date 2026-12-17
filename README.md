# CRM Kanban

## Установка
pip install -r requirements.txt

## Запуск
python main.py

## Сборка в .exe
pyinstaller --onefile --add-data "app/templates;app/templates" --add-data "app/static;app/static" main.py

## Архитектура
controllers/ → services/ → repositories/ → models.py → SQLite