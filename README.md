# Hospital Management System API

A backend project scaffold for a Hospital Management System built with FastAPI and PostgreSQL.

## Current implementation

- FastAPI application entry point
- Root API endpoint (`GET /`)
- Database connectivity check (`GET /health/db`)
- SQLAlchemy database configuration
- SQLAlchemy model modules for patients, doctors, appointments, admissions, medical records, prescriptions, billing, medicines, rooms, departments, and lab tests
- Alembic migration configuration

**Project status:** This repository currently contains the API foundation and data-model layer. The uploaded source has empty `routers/` and `schemas/` packages and does not yet implement complete CRUD workflows, authentication endpoints, or a full hospital-management user interface. Do not describe those features as completed until they are implemented and tested.

## Tech stack

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Alembic
- Pydantic Settings
- Uvicorn

## Project structure

```text
hospital_management_system/
├── alembic/
│   ├── env.py
│   └── versions/
├── app/
│   ├── core/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── config.py
│   ├── database.py
│   └── main.py
├── .env.example
├── .gitignore
├── alembic.ini
├── create_tables.py
├── drop_tables.py
├── requirements.txt
└── README.md
```

## Setup

1. Create and activate a Python virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and set your PostgreSQL connection string and a strong secret key.
4. Start the API from the project root:

```bash
uvicorn app.main:app --reload
```

5. Open the interactive API documentation at `/docs`.

## Environment variables

See `.env.example`. Never commit your real `.env` file or credentials.

## API endpoints currently present

- `GET /` — confirms that the API is running.
- `GET /health/db` — checks the database connection.

## Notes

- Database migrations are configured with Alembic.
- Review and test migrations against a disposable development database before applying them to important data.
- `drop_tables.py` is destructive; do not run it against a database containing data you need.
