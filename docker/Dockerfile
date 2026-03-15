FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

COPY backend/requirements.txt ./backend/
RUN pip install --upgrade pip && pip install -r backend/requirements.txt

COPY frontend/ ./frontend/
COPY backend/ ./backend/

WORKDIR /app/backend
RUN python manage.py collectstatic --noinput

CMD ["gunicorn", "fancy_jewellers.wsgi:application", "--bind", "0.0.0.0:8000"]
