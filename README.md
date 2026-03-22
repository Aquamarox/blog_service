# Django Comments Service

Сервис постов и комментариев на Django + DRF.

---

## Структура проекта

- `backend/` — Django-проект
- `backend/posts/` — приложение
- `storage/` — Docker (Dockerfile + docker-compose)

---

## Установка и запуск без Docker

Перейти в папку backend:

```
cd backend
```

Установить зависимости:
```
pip install -r requirements.txt
```

Применить миграции:
```
python manage.py migrate
```

Запустить сервер:
```
python manage.py runserver
```

---

## Установка и запуск через Docker

Из корня проекта:
```
docker compose -f storage/docker-compose.yml up --build
```

---

## Запуск тестов

Без Docker:
```
cd backend
python manage.py test
```

В Docker:
```
docker compose -f storage/docker-compose.yml exec web python manage.py test
```

---

## Документация API

- Swagger: http://127.0.0.1:8000/swagger/
- ReDoc: http://127.0.0.1:8000/redoc/

---

## Авторизация

Используется JWT.

Получить токены:
```
POST /api/auth/token/
```

Пример:
```
{
  "username": "alice",
  "password": "alice12345"
}
```

Ответ:
```
{
  "access": "...",
  "refresh": "..."
}
```
Обновить access токен:
```
POST /api/auth/token/refresh/
```
Для защищённых запросов:
```
Authorization: Bearer <access_token>
```
---
## Основные маршруты
### Users
- `GET /api/users/` — список (требует авторизацию)
- `POST /api/users/` — регистрация
- `GET /api/users/<id>/` — требуется авторизация
- `PUT /api/users/<id>/` — требуется авторизация
- `PATCH /api/users/<id>/` — требуется авторизация
- `DELETE /api/users/<id>/` — требуется авторизация

### Posts
- `GET /api/posts/` — публично
- `POST /api/posts/` — требуется авторизация
- `GET /api/posts/<id>/` — публично
- `PUT /api/posts/<id>/` — только автор или админ
- `PATCH /api/posts/<id>/` — только автор или админ
- `DELETE /api/posts/<id>/` — только автор или админ

### Comments
- `GET /api/comments/` — публично
- `POST /api/comments/` — требуется авторизация
- `GET /api/comments/<id>/` — публично
- `PUT /api/comments/<id>/` — только автор или админ
- `PATCH /api/comments/<id>/` — только автор или админ
- `DELETE /api/comments/<id>/` — только автор или админ

### Кастомные методы
- `GET /api/posts/light/` — облегчённый список постов
- `GET /api/posts/<id>/stats/` — статистика поста
- `GET /api/comments/top/` — топ комментариев
- `POST /api/comments/<id>/like/` — поставить лайк (требует авторизацию)
---

## Мок-данные

После команды:
```
python manage.py migrate
```

создаются:

#### 3 пользователя
#### 2 поста
#### 3 комментария

### Тестовые пользователи
#### alice / alice12345
#### bob / bob12345
#### charlie / charlie12345