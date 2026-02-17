FROM python:3.11

WORKDIR /app
COPY ../backend/ /app

RUN pip install --upgrade pip
RUN pip install -r requirements.txt

CMD ["gunicorn", "backend.wsgi:application", "--bind", "0.0.0.0:8000"]
