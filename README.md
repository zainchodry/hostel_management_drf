# Hostel Management (Django + DRF)

Lightweight hostel management API built with Django and Django REST Framework. Provides user accounts, room allocations, payments, complaints, and admin interfaces for managing hostels and rooms.

## Features

- User registration, authentication and profile management
- Room and hostel models with allocation workflows
- Payments and receipts endpoints
- Complaint reporting and management
- Admin interface and serializers for API usage

## Tech stack

- Python 3.8+
- Django
- Django REST Framework
- SQLite (default for development)

## Quickstart (development)

1. Clone the repo

   git clone <repo-url>
   cd hostel_management_drf

2. Create and activate a virtual environment

   python -m venv .venv
   source .venv/bin/activate

3. Install dependencies

   pip install -r requirements.txt

4. Copy or create environment variables

   cp .env.example .env

   # Edit .env to set SECRET_KEY, DEBUG, DATABASE_URL (if using), etc.

5. Apply migrations

   python manage.py migrate

6. (Optional) Create a superuser

   python manage.py createsuperuser

7. Run the development server

   python manage.py runserver

The API will be available at http://127.0.0.1:8000/ by default.

## Environment variables

Common variables used by the project (set in `.env` or your environment):

- `SECRET_KEY` — Django secret key
- `DEBUG` — `True` or `False` (development: True)
- `ALLOWED_HOSTS` — comma-separated hosts
- `DATABASE_URL` — optional, if using a non-default DB

## Running tests

Run the test suite with:

```
python manage.py test
```

## Linting & formatting

Use your preferred tools (black, flake8, isort). Example:

```
pip install black flake8
black .
flake8
```

## Static & media files

By default static files are collected by Django. For production, configure `STATIC_ROOT` and run:

```
python manage.py collectstatic
```

Media files are stored under `media/` by default — ensure this path is served by your web server in production.

## Deployment notes

- Configure a proper production database (Postgres recommended).
- Set `DEBUG=False` and provide a strong `SECRET_KEY`.
- Use Gunicorn/Uvicorn behind a reverse proxy (NGINX).
- Configure HTTPS and allowed hosts.

## Contributing

Contributions welcome. Please open issues or PRs. Keep changes focused and include tests where appropriate.

## License

This project does not include a license file. Add a `LICENSE` if you want to specify terms.
