# Demo-PulseWorksOne — Phase 0.5 Backend

**Demo-PulseWorksOne** is a fully runnable **FastAPI + Postgres** backend designed for local development and demonstration.  
It showcases clean architecture, modern Python 3.12 tooling, and reproducible developer workflows using **Poetry**, **Make**, and **Docker Compose**.

---

## Overview

This project provides a thin, end-to-end backend slice that demonstrates:

* JWT bearer authentication with short-lived access tokens (roles: `admin`, `user`)
* Core entities: **Event**, **Shift**, **Assignment**
* REST endpoints for health, login, who-am-I, events, shifts, and assignments
* Containerized local environment (API + Postgres)
* Automated linting, type-checking, testing, and coverage

---

## Prerequisites

Make sure you have the following installed:

| Tool | Purpose | Version |
|------|----------|---------|
| **Python 3.12+** | Runtime | `>=3.12,<3.13` |
| **Poetry** | Dependency & virtualenv management | Latest stable |
| **Docker Desktop** | Container runtime | 4.x or higher |
| **Make** | Task runner | Available on Linux/macOS; Windows users install via Git Bash or WSL |

---

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/propjk007/demo-pulseworksone.git
cd demo-pulseworksone
````

### 2. Create and configure environment

```bash
cp .env.example .env
```

Edit `.env` with your preferred values (database credentials, secret key, etc.).

### 3. Install dependencies

```bash
poetry install
```

This will create a virtual environment and install all required packages.

### 4. Run checks (optional but recommended)

```bash
poetry run make fmt lint type test
```

---

## Running the Application

### Local API + Database via Docker Compose

```bash
make up
```

Then open:

* **API:** [http://localhost:8000](http://localhost:8000)
* **Docs:** [http://localhost:8000/docs](http://localhost:8000/docs)
* **Database:** localhost:5432 (user `app`, password `app`)

To stop the stack:

```bash
make down
```

To view logs:

```bash
make logs
```

### Run the API directly (without Docker)

Useful for debugging.

```bash
poetry run uvicorn app.main:app --reload
```

---

## API Documentation

The backend includes a full interactive OpenAPI (Swagger UI) interface powered by FastAPI.

<img width="1528" height="877" alt="api-docs" src="https://github.com/user-attachments/assets/d38b4399-3e4c-4d09-9ec6-67234f7eb347" />

> Navigate to **http://localhost:8000/docs** after running `make up` to explore the endpoints interactively.

---

## Testing

Run all unit and integration tests:

```bash
make test
```

or directly:

```bash
poetry run pytest -q
```

Coverage report:

```bash
make cov
```

---

## Quality & Security

| Target         | Command      | Description                                        |
| -------------- | ------------ | -------------------------------------------------- |
| **Format**     | `make fmt`   | Auto-format code with Black                        |
| **Lint**       | `make lint`  | Run Ruff static analysis                           |
| **Type Check** | `make type`  | Strict MyPy checks                                 |
| **Audit**      | `make audit` | Dependency + security scan (`pip-audit`, `bandit`) |

All checks are included in the default CI workflow.

---

## Quick Start Summary

```bash
# One-time setup
poetry install
cp .env.example .env

# Local run (API + DB)
make up

# Verify health
curl http://localhost:8000/healthz

# Stop services
make down
```

---

## Project Structure

```
src/
  app/
    main.py            # FastAPI entrypoint
    auth/              # JWT helpers and security layer
    routers/           # API endpoints (health, auth, events, shifts, me)
    models/            # Pydantic schemas
    middleware/        # Request-ID middleware
    utils/             # Shared utilities (problem details, etc.)
tests/
  api/                 # Smoke & integration tests
docs/
```

---

## Next Steps

* Extend Event/Shift/Assignment models with a real database layer.
* Add Alembic migrations and seed data.
* Expand test coverage and CI artifacts.

---
