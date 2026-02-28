install:
    pip install -r backend/requirements.txt

migrate:
    python backend/manage.py makemigrations
    python backend/manage.py migrate

run:
    python backend/manage.py runserver
