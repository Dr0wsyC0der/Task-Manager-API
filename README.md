# Task Manager API

REST API приложение для управления задачами, построенное на **FastAPI** с использованием асинхронной работы с базой данных SQLite.

## 📋 Описание

Это простое, но функциональное приложение для создания и получения списка задач. Каждая задача содержит:
- **ID** — уникальный идентификатор
- **Название** — требуемое поле
- **Описание** — опциональное поле
- **Статус выполнения** — флаг `is_completed` (по умолчанию `False`)

## 🏗️ Архитектура проекта

```
fast api/
├── main.py                 # Точка входа приложения
├── database.py            # Конфигурация БД и сессии
├── repository.py          # Логика работы с данными
├── requirements.txt       # Зависимости проекта
│
├── models/
│   ├── __init__.py
│   └── tasks.py          # ORM модель TasksModel для таблицы tasks
│
├── schemas/
│   ├── __init__.py
│   └── task.py           # Pydantic схемы для валидации данных
│
└── routers/
    ├── __init__.py
    └── task.py           # API маршруты для работы с задачами
```

## 🔧 Технологический стек

- **FastAPI** — современный веб-фреймворк для создания REST API
- **SQLAlchemy** — ORM для работы с базой данных
- **SQLite** — легковесная встроенная база данных
- **Pydantic** — валидация и сериализация данных
- **Uvicorn** — ASGI сервер для запуска приложения

## 📦 Установка

### 1. Клонируйте или загрузите проект

```bash
cd "fast api"
```

### 2. Создайте виртуальное окружение (рекомендуется)

```bash
python -m venv venv
venv\Scripts\activate  # для Windows
# или
source venv/bin/activate  # для macOS/Linux
```

### 3. Установите зависимости

```bash
pip install -r requirements.txt
```

## 🚀 Запуск приложения

```bash
uvicorn main:app --reload
```

Приложение будет доступно по адресу: **http://127.0.0.1:8000**

### Интерактивная документация:
- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

## 📚 API Endpoints

### 1. Получить все задачи

```http
GET /tasks
```

**Ответ (200):**
```json
[
  {
    "id": 1,
    "name": "Купить продукты",
    "description": "Молоко, хлеб, яйца",
    "is_completed": false
  },
  {
    "id": 2,
    "name": "Сделать домашку",
    "description": null,
    "is_completed": true
  }
]
```

### 2. Создать новую задачу

```http
POST /tasks
Content-Type: application/json

{
  "name": "Название задачи",
  "description": "Описание (опционально)"
}
```

**Ответ (200):**
```json
{
  "id": 3,
  "name": "Название задачи",
  "description": "Описание (опционально)",
  "is_completed": false
}
```

## 📁 Структура файлов

### `main.py`
Основной файл приложения. Настраивает:
- Инициализацию FastAPI
- Создание таблиц БД при запуске (lifespan)
- Подключение маршрутов (router)

### `database.py`
Конфигурация:
- **DATABASE_URL**: SQLite база данных (`tasks.db`)
- **engine**: асинхронный движок SQLAlchemy
- **new_session**: фабрика сессий
- **SessionDep**: зависимость для внедрения сессии в эндпоинты

### `models/tasks.py`
**ORM модель** с полями:
- `id` (int, primary key)
- `name` (str, обязательное)
- `description` (str | None, опционально)
- `is_completed` (bool, default=False)

### `schemas/task.py`
**Pydantic схемы** для валидации:
- `STaskBase` — базовая схема (name, description)
- `STaskAdd` — для создания новой задачи
- `STask` — для ответа API (включает id)

### `repository.py`
**Repository паттерн** с методами:
- `add_one()` — создание новой задачи
- `find_all()` — получение всех задач

### `routers/task.py`
**API маршруты**:
- `POST /tasks` — создание задачи
- `GET /tasks` — получение всех задач

## 🔄 Поток работы приложения

```
1. Клиент отправляет запрос (POST/GET)
   ↓
2. FastAPI маршрут (router) получает запрос
   ↓
3. Pydantic схема валидирует данные
   ↓
4. Repository выполняет операцию с БД через SQLAlchemy
   ↓
5. Результат преобразуется в Pydantic модель
   ↓
6. JSON ответ отправляется клиенту
```

## 💾 База данных

База данных автоматически создается при запуске приложения в виде файла `tasks.db` в корневой директории проекта.

**Таблица `tasks`:**
| Столбец | Тип | Ограничения |
|---------|-----|-------------|
| id | INTEGER | PRIMARY KEY |
| name | TEXT | NOT NULL |
| description | TEXT | NULLABLE |
| is_completed | BOOLEAN | DEFAULT 0 |

## 🧪 Примеры использования

### Создать задачу (curl)

```bash
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"name":"Купить продукты","description":"Молоко и хлеб"}'
```

### Получить все задачи (curl)

```bash
curl http://127.0.0.1:8000/tasks
```
