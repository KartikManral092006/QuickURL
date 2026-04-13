# URL Shortener (FastAPI + React)

Production-oriented URL shortener with an async FastAPI backend and React frontend.

## Stack
- Backend: FastAPI, SQLAlchemy async, Alembic
- Frontend: React + Vite
- Data: PostgreSQL
- Cache/rate limit state: Redis
- Container runtime: Docker Compose

## Features
- JWT token issuance via client key/secret
- URL shorten endpoint with optional custom slug
- Redirect endpoint with Redis cache-aside lookup
- Click analytics tracking
- Rate-limiting middleware
- Full-stack Docker startup with one command

## One-Command Docker Startup

1. Create environment file:
   - `cp .env.example .env`
2. Start all services:
   - `docker compose up --build`

This starts:
- `frontend` on `http://localhost:5173`
- `app` on `http://localhost:8000`
- `postgres` on host port `5433`
- `redis` on host port `6379`

Backend docs are available at:
- `http://localhost:8000/docs`

## Docker Notes
- The backend container runs `alembic upgrade head` automatically on startup.
- Compose injects container-safe DB/Redis host values (`postgres`, `redis`) for Docker runtime.
- Your `.env` can still keep localhost values for non-Docker local development.

## Stop the Stack
- `docker compose down`
- To remove DB volume too: `docker compose down -v`

## Local Development (Without Full Docker Stack)

Backend only:
1. `pip install -r requirements.txt`
2. `docker compose up -d postgres redis`
3. `alembic upgrade head`
4. `uvicorn app.main:app --reload`

Frontend only:
1. `cd frontend && npm install`
2. `npm run dev`

## API Quick Flow
1. `POST /api/v1/auth/token`
2. `POST /api/v1/urls/shorten` (Bearer token required)
3. `GET /{code}`
4. `GET /stats/{code}` (Bearer token required)

## Project Structure
- `app/` backend source
- `alembic/` database migrations
- `frontend/` React application
- `docker-compose.yml` full local stack definition
