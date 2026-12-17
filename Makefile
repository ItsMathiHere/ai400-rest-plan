.PHONY: help install backend frontend test lint

help:
	@grep -E '^[a-z-]+:.*?##' $(MAKEFILE_LIST) | awk -F':.*?## ' '{printf "  %-12s %s\n", $$1, $$2}'

install:  ## Install backend and frontend dependencies
	cd backend && python -m venv .venv && .venv/bin/pip install -r requirements-dev.txt
	cd frontend && npm install

backend:  ## Run the API on :8000
	cd backend && .venv/bin/uvicorn app.main:app --reload --port 8000

frontend:  ## Run the dashboard on :5173
	cd frontend && npm run dev

test:  ## Run backend tests and frontend typecheck
	cd backend && .venv/bin/pytest
	cd frontend && npm run typecheck

lint:  ## Lint both sides
	cd backend && .venv/bin/ruff check .
	cd frontend && npm run lint
