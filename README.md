# Min Munify

[![Built with Django](https://img.shields.io/badge/built%20with-Django-ff69b4.svg?logo=django)](https://www.djangoproject.com/)


## 🚀 Getting Started

1. Clone the Repository

```bash
git clone https://github.com/MohamedAliHamza/min-munify.git
cd min-munify
```

2. Environment Configuration
Create a .env file based on the example provided:

```bash
cp .env.example .env
```
Update environment variables as needed.

3. Start the Application
Use Docker Compose to build and run the services:

```bash
docker-compose up --build
```

## 🧩 Running Migration

```bash
docker-compose run --rm django python manage.py makemigrations
docker-compose run --rm django python manage.py migrate
```

## ✅ Running Unit Tests

```bash
docker-compose run --rm django pytest
```

## 📚 API Documentation

```
http://localhost:8000/api/docs
```

## 🧱 Tech Stack

- Python
- Django
- Django REST Framework
- DRF Spectacular – for OpenAPI schema generation
- PostgreSQL
- Docker
- Docker Compose
- Pytest – for testing
- Celery – for background task processing
- Redis – as the Celery broker
- Flower – for monitoring Celery tasks

## 📖 Overview Design for Django -> Celery Flow:

![alt text](image.png)