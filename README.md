# Django Comments Service

Сервис постов и комментариев на Django + DRF.


## Структура проекта

- `backend/` — Django-проект
- `backend/posts/` — приложение
- `storage/` — Docker-файлы

## Установка и запуск без Docker

Перейти в папку `backend`:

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
После применения миграций автоматически загрузятся мок-данные.

Запустить сервер:
```
python manage.py runserver
```
Установка и запуск через Docker

Из корня проекта выполнить:
```
docker compose -f storage/docker-compose.yml up --build
```

## Документация API

Swagger: http://127.0.0.1:8000/swagger/

ReDoc: http://127.0.0.1:8000/redoc/

## Основные маршруты
Users

`GET /api/users/`

`POST /api/users/`

`GET /api/users/<id>/`

`PUT /api/users/<id>/`

`PATCH /api/users/<id>/`

`DELETE /api/users/<id>/`

Posts

`GET /api/posts/`

`POST /api/posts/`

`GET /api/posts/<id>/`

`PUT /api/posts/<id>/`

`PATCH /api/posts/<id>/`

`DELETE /api/posts/<id>/`

Comments

`GET /api/comments/`

`POST /api/comments/`

`GET /api/comments/<id>/`

`PUT /api/comments/<id>/`

`PATCH /api/comments/<id>/`

`DELETE /api/comments/<id>/`

Кастомные методы

`GET /api/posts/light/` — облегчённый список постов

`GET /api/posts/<id>/stats/` — статистика поста

`GET /api/comments/top/` — топ комментариев

`POST /api/comments/<id>/like/` — поставить лайк

Мок-данные

После команды:
```
python manage.py migrate
```
автоматически создаются:

3 пользователя

2 поста

3 комментария