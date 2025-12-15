# Library Management System

A simple Django-based Library Management System with REST API and JWT authentication.

## Features

- **User Authentication**: Register and Login using JWT.
- **Book Management**: Browse and Search books. Administrators can manage books.
- **Loan Management**: Borrow and Return books. Track availability.
- **API Documentation**: Swagger UI integrated.

## Prerequisites

- Python 3.11+
- PostgreSQL (optional, defaults to SQLite)
- Docker (optional)

## Installation

### Local Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run migrations:

```bash
python manage.py makemigrations core
python manage.py migrate
```

3. Create superuser:

```bash
python manage.py createsuperuser
```

4. Run server:

```bash
python manage.py runserver
```

### Docker Setup

1. Build and run:

```bash
docker-compose up --build
```

## API Documentation

Access the Swagger UI at `http://localhost:8000/swagger/`.

## Running Tests

```bash
pytest
```

## Deployment

This project is ready for deployment on Heroku.

1. Create Heroku app.
2. Add PostgreSQL addon.
3. Push to Heroku.
