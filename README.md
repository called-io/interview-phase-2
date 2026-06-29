# Ministry Care Tracker

This is a small full-stack interview project for a junior Associate Full Stack Product Engineer candidate.

The goal is not to finish a large feature. The goal is to see how you read existing code, make a small product change, use AI tooling thoughtfully, test your work, and explain your decisions.

## Tech Stack

- Backend: Django, Django Ninja, SQLite by default
- Frontend: React, TypeScript, React Query, CSS Modules, Vite
- Tests: pytest, Vitest

AI tools are allowed. Be ready to explain the code you accept, what you changed, and how you verified it.

## Prerequisites

- Python 3.12+
- Node.js 20+
- npm

## Backend Setup

```shell
cd backend
python -m venv .venv
# Windows:           .venv\Scripts\activate
# macOS / Linux:     source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_data
python manage.py runserver
```

The API will run at `http://127.0.0.1:8000/api/`.

## Frontend Setup

In a second terminal:

```shell
cd frontend
npm install
npm run dev
```

The app will run at `http://127.0.0.1:8001/`.

The Vite dev server proxies `/api` requests to the Django backend.

## Main Code Locations

- Backend models: `backend/members/models.py`
- Backend API: `backend/members/api.py`
- Backend activities endpoint (task): `backend/members/activities.py`
- Backend seed data: `backend/members/management/commands/seed_data.py`
- Frontend API client and hooks: `frontend/src/api/caretracker.ts`
- Main React UI: `frontend/src/App.tsx`
- Component styles: `frontend/src/App.module.css`


## Useful Commands

Backend tests:

```shell
cd backend
pytest
```

Frontend tests:

```shell
cd frontend
npm test
```

Frontend type check:

```shell
cd frontend
npm run typecheck
```
