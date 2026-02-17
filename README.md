Healthcare API – Django REST Framework
Features:

JWT Authentication

User Registration & Login

CRUD for Doctors

CRUD for Patients

Doctor–Patient Mapping

User-based data filtering

Tech Stack:

Python

Django

Django REST Framework

SimpleJWT

PostgreSQL



Setup Instructions:

Clone repository

Create virtual environment

Install requirements
    pip install -r requirements.txt


Configure environment variables:
    SECRET_KEY=
    DB_NAME=
    DB_USER=
    DB_PASSWORD=
    DB_HOST=
    DB_PORT=

Run migrations
    python manage.py makemigrations
    python manage.py migrate


Run server
    python manage.py runserver
