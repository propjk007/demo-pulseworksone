SHELL := /usr/bin/env bash

help:
	@echo "Targets: setup, venv, deps, locks, lint, lint-fix, type, fmt, fmt-check, test, cov, audit, build, up, down, logs, ps"

setup: venv deps

venv:
	@if [ ! -d ".venv" ]; then poetry config virtualenvs.in-project true && poetry env use 3.12; fi

deps:
	poetry install
	pre-commit install

locks:
	poetry lock

lint:
	poetry run ruff check .
	poetry run mypy --strict src/app

lint-fix:
	poetry run ruff check --fix .

type:
	poetry run mypy src/app

fmt:
	poetry run black .
	poetry run ruff format .

fmt-check:
	poetry run black --check .

test:
	poetry run pytest -q

cov:
	poetry run pytest --cov=src --cov-report=term-missing

audit:
	-poetry run pip-audit
	-poetry run bandit -q -r src

audit-strict:
	poetry run pip-audit
	poetry run bandit -q -r src

check-docker:
	@cmd /C "docker info >NUL 2>&1 & IF ERRORLEVEL 1 (echo. & echo [!] Docker Desktop is not running. & echo Start Docker Desktop in Linux containers mode, then re-run: make build & exit /B 1) ELSE (echo Docker daemon detected.)"

build: check-docker
	docker build -t demo-pulseworksone:dev .

up: check-docker
	docker compose up -d

down: check-docker
	docker compose down -v

logs: check-docker
	docker compose logs -f api

ps: check-docker
	docker compose ps

.PHONY: help \
		setup \
		venv \
		deps \
		locks \
		lint \
		lint-fix \
		type \
		fmt \
		fmt-check \
		test \
		cov \
		audit \
		build \
		up \
		down \
		logs \
		ps


