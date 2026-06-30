# NileVoice AI Backend

This backend is a production-oriented FastAPI service for the ThinkTech website. It exposes a REST API for authentication, services, quotes, contacts, and translation workflows, backed by SQLAlchemy and Alembic.

## Project structure

- `app/main.py` – FastAPI app, middleware, and router registration
- `app/core/` – configuration, security, and logging
- `app/api/` – API dependency helpers and versioned routers
- `app/models/` – SQLAlchemy ORM models
- `app/schemas/` – Pydantic request/response models
- `app/crud/` – explicit CRUD wrappers for each entity
- `app/services/` – business logic built on top of CRUD helpers
- `app/db/` – database session and base metadata
- `app/middleware/` – cross-cutting middleware such as audit logging
- `app/utils/` – shared helpers and validators
- `tests/` – pytest coverage for the API

## Local development

1. Copy the example environment file and adjust the values:

```powershell
copy .env.example .env
```

2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

3. Run the app locally:

```powershell
python -m uvicorn app.main:app --reload
```

4. Open the API docs:

```text
http://localhost:8000/api/v1/docs
http://localhost:8000/api/v1/redoc
```

## Deployment

Render is configured via [render.yaml](render.yaml). The service uses Gunicorn with Uvicorn workers and expects environment variables to be provided in the deployment platform.

## Migrations

```powershell
alembic upgrade head
```
